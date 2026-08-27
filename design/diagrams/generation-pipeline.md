# Generation pipeline (seed → ESP)

Conceptual flow from a seeded request to a Skyrim plugin. Stages after **Emit layout** are tooling targets, not implemented in the scaffold.

```mermaid
flowchart TD
  A[Seed + dungeon request] --> B[Load tile pack JSON]
  B --> C[Validate tiles / sockets]
  C --> D[Initialize PRNG from seed]
  D --> E[Place entrance / start tile]
  E --> F[Open socket frontier]
  F --> G{Frontier empty and requirements met?}
  G -->|no| H[Select open socket]
  H --> I[Filter candidates by socket match + constraints]
  I --> J{Any candidate?}
  J -->|yes| K[Weighted pick + place tile]
  K --> F
  J -->|no| L[Backtrack or fail]
  L -->|budget left| F
  L -->|exhausted| M[Report failure diagnostics]
  G -->|yes| N[Emit layout graph + instance transforms]
  N --> O[Resolve logical refs to form IDs]
  O --> P[Assemble navmesh / portal links]
  P --> Q[SSEEdit / ESP export]
  Q --> R[In-game test]
```

## Stage notes

| Stage | Design doc |
|-------|------------|
| Socket match / frontier | [socket-system.md](../generator/socket-system.md) |
| Selection / backtrack | [overview.md](../generator/overview.md) |
| Packs / refs / navmesh | [tile-pack-format.md](../data/tile-pack-format.md) |
| Author-facing steps | [author-workflow.md](../ux/author-workflow.md) |
