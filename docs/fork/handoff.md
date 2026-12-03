# Handoff

- Updated: 2026-12-03
- Current phase: Phase 2, R1–R3 complete; R4 in progress (sessions 1–9 done)
- Active change: none
- Branch and commit: `roadmap-build-strategy-gate`, based on the merge of PR #20
- Agent: Claude Code, Claude Opus 5.5

## Completed in this session

- R4 session 9 with the maintainer: [relayout-boundary decisions B1–B10](research/gap-analysis.md#relayout-boundaries-2026-12-03) settle G-099. G-033 merged into G-099; there is no public declaration, and one rule stops relayout when a child's outputs are unchanged, with style-inferred boundaries as the case known without computing. Implementation waits for G-098's counters.
- Competitor evidence for layout invalidation was added to each `competitor-*.md` report.
- The maintainer added the [build strategy gate](roadmap.md#build-strategy-gate): soft fork, hard fork or a new codebase is decided at the Phase 4 exit, with switch criteria written in R5.

## Remaining work

- Further R4 sessions, one topic each, from the [R4-owned unresolved choices](research/gap-analysis.md#unresolved-choices) (3; 4 and 17 after Phase 4 measurements) and the remaining row marked for R4 grilling (G-123).
- Decide the development workflow before R6, since R6's output location depends on it.
- In R5, write the switch criteria for the build strategy gate when Reuse Before Rewrite is rewritten.

## Modified files

- `docs/fork/research/gap-analysis.md`
- `docs/fork/research/competitor-{gpui,slint,iced,egui,xilem,makepad,rune}.md`
- `docs/fork/roadmap.md`
- `docs/fork/research/phase-2-plan.md`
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

Start R4 session 10 on G-123 (marked for R4 grilling). Check the existing competitor reports for evidence first, and dispatch read-only research for what they lack. Load the `grilling` skill.
