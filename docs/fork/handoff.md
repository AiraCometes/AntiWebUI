# Handoff

- Updated: 2026-12-02
- Current phase: Phase 2, R1–R3 complete; R4 in progress (sessions 1–5 done)
- Active change: none
- Branch and commit: `phase-2-r4-fonts`, based on `be3ec47` (PR #14 merged)
- Agent: Claude Code, Claude Opus 5.5

## Completed in this session

- R4 session 5 with the maintainer: [font decisions F1–F11](research/gap-analysis.md#fonts-2026-12-02). They settle the size half of unresolved choice 6: core and app embed no font, fonts come from design kits behind features, size deltas are recorded per pull request, tests use pinned fonts, and CJK is supported natively. Whether the framework ships an official font moved to unresolved choice 17.

## Remaining work

- Further R4 sessions, one topic each, from the [R4-owned unresolved choices](research/gap-analysis.md#unresolved-choices) (3, 7, 10; 4 and 17 after Phase 4 measurements) and the rows marked for R4 grilling (G-099, G-079, G-123).
- Decide the development workflow before R6, since R6's output location depends on it.

## Modified files

- `docs/fork/research/gap-analysis.md`
- `docs/fork/handoff.md`

## Verification

| Command | Result |
|---|---|
| `mise run check` | Passed: links with fragments, Markdown lint, spelling, TOML, literature anchors |

## Unresolved issues

- The A6 handoff recorded `RUSTC_WRAPPER=""` in the agent sandbox; in the A7–A9 session it was `kache`. Check `env | rg RUSTC_WRAPPER` before relying on either.
- `/home/airacometes/projects/.a6-mutants` (cargo-mutants output) is outside the repository; the agent cannot delete it.
- Real devices: only the Windows 11 laptop and WSL2 on it; no Mac and no native Linux machine (R4 P2). Local storage is limited, so heavy checks run in CI.
- Open questions from Phase 0 still stand ([plan](quality/ci-and-quality-services.md), [decision log](decisions/README.md#decisions-awaiting-confirmation)).

## Relevant documents

- [R4 decisions](research/gap-analysis.md#r4-decisions)
- [Unresolved choices](research/gap-analysis.md#unresolved-choices)
- [Rows that block the master architecture](research/gap-analysis.md#rows-that-block-the-master-architecture)

## Recommended next action

Start R4 session 6 on unresolved choice 10: whether image I/O and external frames are in-tree optional features or separate extension crates (G-018, G-020, G-021, G-013). F2 and F5 give a precedent for feature-gated assets and size deltas. Load the `grilling` skill.
