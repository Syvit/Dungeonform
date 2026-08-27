# AGENTS.md — guidance for AI coding agents

This file orients automated and human agents working in the Dungeonform repository.

## Project purpose

Dungeonform is a **scaffold / early-design** project for **fully procedural tile-based dungeon generation for Skyrim Special Edition**. It builds on ideas and patterns from [Mundusform](https://github.com/hefftv/Mundusform). It is **not yet a working plugin**.

## Directory roles

| Directory | Role |
|-----------|------|
| `docs/` | Lasting documentation: architecture, APIs (when they exist), and **decisions** (`docs/decisions/`) |
| `research/` | Investigations and **experiments** (`research/experiments/`) — findings, not product promises |
| `design/` | Layout and system design artifacts |
| `schemas/` | Machine-readable contracts for tiles, layouts, and interchange |
| `examples/` | Fixtures and sample data aligned with schemas |
| `notes/` | Ephemeral scratch only — prefer `research/` or `docs/decisions/` for lasting content |
| `vendor/` | Future Mundusform (or related) source via submodule/subtree — **empty of source for now** |
| `tools/` | Future scripts (schema validation, doc generation, etc.) |
| `src/` / plugin trees | **Not present yet** — do not invent a full plugin tree unless explicitly tasked |

## Rules for agents

1. **Prefer extending Mundusform patterns** — when implementing or designing, align with Mundusform conventions rather than inventing parallel architectures. Document deliberate divergences.
2. **Document decisions** — durable choices belong in `docs/decisions/` (or the project's established ADR-style location under `docs/`).
3. **Log experiments** — exploratory work belongs under `research/experiments/` (or `research/`), with clear status and outcomes.
4. **Update CHANGELOG** — user-visible or structural changes go under the **Unreleased** section of `CHANGELOG.md`.
5. **Do not invent SKSE APIs** — only reference SKSE, Papyrus, or engine APIs that are documented or verified. If unsure, mark as speculative and cite sources.
6. **Mark speculative content** — label assumptions, unproven approaches, and forward-looking claims clearly (e.g. `> Speculative:` or a `Status: speculative` header).
7. **Respect sibling ownership** — do not casually rewrite `LICENSE`, `CONTRIBUTING.md`, `VERSION`, `.gitignore`, or wholesale replace sister-owned trees (`docs/`, `research/`, `design/`, `schemas/`, `examples/`) unless asked.

## Current phase

**Scaffold only.**

- No plugin source is vendored yet.
- No SKSE project / `src/` tree is expected to exist.
- Prefer schemas, examples, research notes, and design docs over premature C++/Papyrus implementations.
- When Mundusform source is needed, follow `vendor/README.md` (submodule or subtree) — do not clone the entire upstream tree unless the user explicitly requests it.
