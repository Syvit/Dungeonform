# Design diagrams

Place Mermaid and ASCII diagrams here. Prefer Mermaid in Markdown so diagrams stay reviewable in GitHub and most editors.

## Conventions

- One primary diagram per file; add a short prose caption above or below.
- Keep node labels short; link to design docs for detail.
- Prefer `flowchart` / `sequenceDiagram` over overly dense graphs.
- ASCII is fine for quick socket grids in PR comments; promote useful ones into this folder.

## Index

| File | Description |
|------|-------------|
| [generation-pipeline.md](generation-pipeline.md) | Seed → layout → ESP pipeline (Mermaid flowchart) |

## Embedding

```markdown
See the [generation pipeline](generation-pipeline.md).
```

When a diagram changes behavior that authors rely on, note it in the root `CHANGELOG.md`.
