"""Seeded graph-growth dungeon layout generator."""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .hashutil import layout_hash
from .pack import filter_tiles
from .sockets import OPPOSITE, rotate_dir, sockets_compatible


class GenerationError(Exception):
    """Raised when a layout cannot be produced under the given constraints."""


@dataclass
class FrontierSocket:
    placement_index: int
    local_dir: str
    world_dir: str
    tags: list[str]
    size_class: str
    required: bool
    parent_tile: dict[str, Any]
    parent_yaw: int
    wx: int
    wy: int
    wz: int


@dataclass
class Placement:
    tile_id: str
    tile_type: str
    x: int
    y: int
    z: int
    yaw: int
    tags: list[str] = field(default_factory=list)
    tile: dict[str, Any] = field(default_factory=dict, repr=False)


def _size_wh(tile: dict[str, Any], yaw: int) -> tuple[int, int, int]:
    sx = int(tile["size"]["x"])
    sy = int(tile["size"]["y"])
    sz = int(tile["size"].get("z") or 1)
    if yaw % 180 == 0:
        return sx, sy, sz
    return sy, sx, sz


def _footprint_cells(tile: dict[str, Any], x: int, y: int, z: int, yaw: int) -> set[tuple[int, int, int]]:
    w, d, h = _size_wh(tile, yaw)
    return {(x + dx, y + dy, z + dz) for dx in range(w) for dy in range(d) for dz in range(h)}


def _exit_outside_cell(tile: dict[str, Any], x: int, y: int, z: int, yaw: int, local_dir: str) -> tuple[int, int, int]:
    """Cell immediately outside a given local exit after yaw."""
    w, d, h = _size_wh(tile, yaw)
    world = rotate_dir(local_dir, yaw)
    # Face centers on AABB
    if world == "N":
        return (x + w // 2, y - 1, z)
    if world == "S":
        return (x + w // 2, y + d, z)
    if world == "W":
        return (x - 1, y + d // 2, z)
    if world == "E":
        return (x + w, y + d // 2, z)
    if world == "Up":
        return (x + w // 2, y + d // 2, z + h)
    return (x + w // 2, y + d // 2, z - 1)


def _origin_for_incoming(
    tile: dict[str, Any],
    yaw: int,
    local_dir: str,
    outside_cell: tuple[int, int, int],
) -> tuple[int, int, int]:
    """
    Compute tile origin so the cell outside `local_dir` equals `outside_cell`.
    outside_cell is the seam cell from the parent (just outside parent).
    Child should occupy the cell on the opposite side of that seam for its matching exit —
    i.e. child's outside cell for matching exit should be the parent's face cell...

    Simpler: place child so its matching-exit outside cell == parent's outside cell
    (shared seam cell). Then child footprint is inward from that exit.
    """
    # For child, outside cell for local_dir at origin (ox,oy,oz) equals outside_cell.
    # Solve by placing at 0,0,0 measuring outside, then translating.
    ox0, oy0, oz0 = 0, 0, 0
    out0 = _exit_outside_cell(tile, ox0, oy0, oz0, yaw, local_dir)
    ox = outside_cell[0] - out0[0]
    oy = outside_cell[1] - out0[1]
    oz = outside_cell[2] - out0[2]
    return ox, oy, oz


def generate_layout(
    request: dict[str, Any],
    tiles: list[dict[str, Any]],
    *,
    max_attempts: int = 48,
) -> dict[str, Any]:
    seed = int(request["seed"])
    size = request.get("size") or {}
    target = int(size.get("targetTiles") or 8)
    min_tiles = int(size.get("minTiles") or max(3, min(target, 4)))
    max_tiles = int(size.get("maxTiles") or max(target, min_tiles))
    bounds = size.get("maxBounds") or {}
    max_x = int(bounds.get("x") or 32)
    max_y = int(bounds.get("y") or 32)
    max_z = int(bounds.get("z") or 2)

    constraints = request.get("constraints") or {}
    allow_vertical = bool(constraints.get("allowVertical", False))
    banned = list(constraints.get("bannedTags") or [])
    theme = request.get("theme")

    pool = filter_tiles(tiles, theme=theme, banned_tags=banned, allow_vertical=allow_vertical)
    if not pool:
        raise GenerationError("No tiles left after theme/banned/vertical filters")

    entrances = [t for t in pool if t["type"] == "entrance"]
    exits = [t for t in pool if t["type"] == "exit"]
    caps = [t for t in pool if t["type"] == "cap"]
    growers = [t for t in pool if t["type"] not in ("entrance", "cap")]

    if not entrances:
        raise GenerationError("Pack needs at least one entrance tile")
    if not growers:
        raise GenerationError("Pack needs corridor/chamber/exit tiles to grow")

    last_error = "unknown"
    for attempt in range(max_attempts):
        rng = random.Random(seed + attempt * 10007)
        try:
            layout = _try_generate(
                rng,
                entrances=entrances,
                exits=exits,
                caps=caps,
                growers=growers,
                target=target,
                min_tiles=min_tiles,
                max_tiles=max_tiles,
                max_x=max_x,
                max_y=max_y,
                max_z=max_z,
                require_connectivity=bool(constraints.get("requireConnectivity", True)),
            )
            layout["seed"] = seed
            layout["attempt"] = attempt
            layout["requestTheme"] = theme
            layout["hash"] = layout_hash(layout)
            return layout
        except GenerationError as exc:
            last_error = str(exc)
            continue

    raise GenerationError(f"Failed after {max_attempts} attempts: {last_error}")


def _try_generate(
    rng: random.Random,
    *,
    entrances: list[dict[str, Any]],
    exits: list[dict[str, Any]],
    caps: list[dict[str, Any]],
    growers: list[dict[str, Any]],
    target: int,
    min_tiles: int,
    max_tiles: int,
    max_x: int,
    max_y: int,
    max_z: int,
    require_connectivity: bool,
) -> dict[str, Any]:
    placements: list[Placement] = []
    occupied: set[tuple[int, int, int]] = set()
    frontier: list[FrontierSocket] = []
    reject_count = 0
    edges: list[tuple[int, int]] = []  # placement connectivity

    entrance = rng.choice(entrances)
    yaw0 = rng.choice([0, 90, 180, 270])
    _place(entrance, 0, 0, 0, yaw0, placements, occupied, frontier, connected_from=None, edges=edges)
    placed_exit = False

    safety = 0
    while len(placements) < max_tiles and frontier and safety < 600:
        safety += 1
        sock = frontier[0]
        near_done = len(placements) >= max(min_tiles, target - 2)
        want_exit = near_done and (not placed_exit) and bool(exits)
        want_cap = len(placements) >= target

        tile_pool: list[dict[str, Any]] = []
        if want_exit:
            tile_pool.extend(exits)
        if want_cap:
            tile_pool.extend(caps)
        tile_pool.extend(growers)

        candidates = _candidate_bindings(sock, tiles=tile_pool, occupied=occupied, max_x=max_x, max_y=max_y, max_z=max_z)
        if not candidates and caps:
            candidates = _candidate_bindings(sock, tiles=caps, occupied=occupied, max_x=max_x, max_y=max_y, max_z=max_z)

        if not candidates:
            frontier.pop(0)
            reject_count += 1
            if sock.required and reject_count > 100:
                raise GenerationError("Required frontier could not be satisfied")
            continue

        tile, yaw, nx, ny, nz, child_local = rng.choice(candidates)
        frontier.pop(0)
        parent_idx = sock.placement_index
        _place(
            tile,
            nx,
            ny,
            nz,
            yaw,
            placements,
            occupied,
            frontier,
            connected_from=parent_idx,
            edges=edges,
            skip_local_dir=child_local,
        )
        if tile["type"] == "exit":
            placed_exit = True
        if len(placements) >= target and placed_exit and len([s for s in frontier if s.required]) == 0:
            break

    # Cap leftovers (prefer required; stay near max_tiles)
    leftovers = list(frontier)
    frontier.clear()
    for sock in leftovers:
        if len(placements) >= max_tiles + len(caps):
            break
        if not caps:
            if sock.required:
                raise GenerationError("Uncapped required socket and no cap tiles")
            continue
        if not sock.required and len(placements) >= max_tiles:
            continue
        candidates = _candidate_bindings(sock, tiles=caps, occupied=occupied, max_x=max_x, max_y=max_y, max_z=max_z)
        if not candidates:
            if sock.required:
                raise GenerationError("Could not cap required socket")
            continue
        tile, yaw, nx, ny, nz, child_local = rng.choice(candidates)
        _place(
            tile,
            nx,
            ny,
            nz,
            yaw,
            placements,
            occupied,
            frontier,
            connected_from=sock.placement_index,
            edges=edges,
            skip_local_dir=child_local,
        )

    if len(placements) < min_tiles:
        raise GenerationError(f"Only placed {len(placements)} < minTiles {min_tiles}")

    if exits and not any(p.tile_type == "exit" for p in placements):
        raise GenerationError("No exit tile placed")

    graph_ok = _reachability_ok(placements, edges)
    if require_connectivity and not graph_ok:
        raise GenerationError("Entrance not connected to exit")

    return {
        "placements": [
            {
                "tileId": p.tile_id,
                "type": p.tile_type,
                "x": p.x,
                "y": p.y,
                "z": p.z,
                "yaw": p.yaw,
                "tags": p.tags,
            }
            for p in placements
        ],
        "stats": {
            "tileCount": len(placements),
            "occupiedCells": len(occupied),
            "rejectCount": reject_count,
            "hasExit": any(p.tile_type == "exit" for p in placements),
            "reachability": graph_ok,
            "edgeCount": len(edges),
        },
    }


def _place(
    tile: dict[str, Any],
    x: int,
    y: int,
    z: int,
    yaw: int,
    placements: list[Placement],
    occupied: set[tuple[int, int, int]],
    frontier: list[FrontierSocket],
    *,
    connected_from: int | None,
    edges: list[tuple[int, int]],
    skip_local_dir: str | None = None,
) -> None:
    cells = _footprint_cells(tile, x, y, z, yaw)
    if cells & occupied:
        raise GenerationError("Internal overlap on place")
    occupied |= cells
    idx = len(placements)
    placements.append(
        Placement(
            tile_id=tile["id"],
            tile_type=tile["type"],
            x=x,
            y=y,
            z=z,
            yaw=yaw,
            tags=list(tile.get("tags") or []),
            tile=tile,
        )
    )
    if connected_from is not None:
        edges.append((connected_from, idx))

    for ex in tile.get("exits") or []:
        local = ex["dir"]
        if skip_local_dir is not None and local == skip_local_dir:
            continue
        world = rotate_dir(local, yaw)
        frontier.append(
            FrontierSocket(
                placement_index=idx,
                local_dir=local,
                world_dir=world,
                tags=list(ex.get("tags") or []),
                size_class=ex.get("sizeClass") or "M",
                required=bool(ex.get("required")),
                parent_tile=tile,
                parent_yaw=yaw,
                wx=x,
                wy=y,
                wz=z,
            )
        )


def _candidate_bindings(
    sock: FrontierSocket,
    *,
    tiles: list[dict[str, Any]],
    occupied: set[tuple[int, int, int]],
    max_x: int,
    max_y: int,
    max_z: int,
) -> list[tuple[dict[str, Any], int, int, int, str]]:
    outside = _exit_outside_cell(sock.parent_tile, sock.wx, sock.wy, sock.wz, sock.parent_yaw, sock.local_dir)
    need_dir = OPPOSITE[sock.world_dir]
    results: list[tuple[dict[str, Any], int, int, int, str]] = []

    for tile in tiles:
        for yaw in (0, 90, 180, 270):
            for ex in tile.get("exits") or []:
                local = ex["dir"]
                if rotate_dir(local, yaw) != need_dir:
                    continue
                if not sockets_compatible(
                    sock.tags,
                    ex.get("tags") or [],
                    sock.size_class,
                    ex.get("sizeClass") or "M",
                ):
                    continue
                nx, ny, nz = _origin_for_incoming(tile, yaw, local, outside)
                cells = _footprint_cells(tile, nx, ny, nz, yaw)
                if any(
                    abs(c[0]) > max_x or abs(c[1]) > max_y or c[2] < 0 or c[2] > max_z for c in cells
                ):
                    continue
                if cells & occupied:
                    continue
                results.append((tile, yaw, nx, ny, nz, local))
    return results


def _reachability_ok(placements: list[Placement], edges: list[tuple[int, int]]) -> bool:
    n = len(placements)
    if n == 0:
        return False
    adj: list[list[int]] = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)

    entrances = [i for i, p in enumerate(placements) if p.tile_type == "entrance"]
    exit_idxs = [i for i, p in enumerate(placements) if p.tile_type == "exit"]
    if not entrances:
        return False

    start = entrances[0]
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)

    if not exit_idxs:
        return len(seen) == n
    return any(e in seen for e in exit_idxs)
