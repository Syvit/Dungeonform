"""Direction and socket helpers."""

from __future__ import annotations

from typing import Iterable

DIRS = ("N", "E", "S", "W", "Up", "Down")
HORIZONTAL = ("N", "E", "S", "W")
OPPOSITE = {
    "N": "S",
    "S": "N",
    "E": "W",
    "W": "E",
    "Up": "Down",
    "Down": "Up",
}

# yaw degrees → how many 90° CW steps looking down (N→E→S→W)
YAW_STEPS = {0: 0, 90: 1, 180: 2, 270: 3}
HORIZONTAL_CW = ["N", "E", "S", "W"]


def rotate_dir(direction: str, yaw: int) -> str:
    if direction in ("Up", "Down"):
        return direction
    steps = YAW_STEPS[yaw % 360]
    idx = HORIZONTAL_CW.index(direction)
    return HORIZONTAL_CW[(idx + steps) % 4]


def delta_for_dir(direction: str) -> tuple[int, int, int]:
    return {
        "N": (0, -1, 0),
        "S": (0, 1, 0),
        "E": (1, 0, 0),
        "W": (-1, 0, 0),
        "Up": (0, 0, 1),
        "Down": (0, 0, -1),
    }[direction]


def sockets_compatible(a_tags: Iterable[str], b_tags: Iterable[str], a_size: str, b_size: str) -> bool:
    if a_size != b_size:
        return False
    a = set(a_tags or ())
    b = set(b_tags or ())
    if not a and not b:
        return True
    if not a or not b:
        # one side generic — allow
        return True
    return bool(a & b)
