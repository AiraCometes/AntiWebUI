# Handoff

- Updated: 2026-12-03
- Current phase: Phase 2, R1–R3 complete; R4 in progress (sessions 1–10 done)
- Active change: none
- Branch and commit: `phase-2-r4-build-time`, based on the merge of PR #21
- Agent: Claude Code, Claude Opus 5.5

## Completed in this session

- R4 session 10 with the maintainer: [build-time decisions T1–T8](research/gap-analysis.md#build-time-work-2026-12-03) settle G-123. I-31 splits into G-123 (built-in shaders shipped precompiled, EXTEND, after G-024's measurement), G-165 (recommended release profile, NEW; PGO DEFER) and G-166 (build-time UI description, DEFER).
- Competitor evidence for build-time work was added to each `competitor-*.md` report.

## Remaining work

- R4 session on [unresolved choice 3](research/gap-analysis.md#unresolved-choices) (persisted replay). Choices 4 and 17 wait for Phase 4 measurements. No row is marked for R4 grilling any more.
- Decide the development workflow before R6, since R6's output location depends on it.
- Before R5: the maintainer's decisions on unresolved choices 1 (accept the R1 reviews) and 2 (L6–L8 dispositions).
- In R5, write the switch criteria for the [build strategy gate](roadmap.md#build-strategy-gate) when Reuse Before Rewrite is rewritten.

## Modified files

- `docs/fork/research/gap-analysis.md`
- `docs/fork/research/competitor-{gpui,slint,iced,egui,xilem,makepad,rune}.md`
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

Start R4 session 11 on unresolved choice 3 (persisted replay), with G-065 and G-089. Check the existing competitor reports for evidence first, and dispatch read-only research for what they lack. Load the `grilling` skill.
