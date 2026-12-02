# Handoff

- Updated: 2026-12-02
- Current phase: Phase 2, R1–R3 complete; R4 in progress (sessions 1–6 done)
- Active change: none
- Branch and commit: `phase-2-r4-image-io`, based on the merge of PR #15
- Agent: Claude Code, Claude Opus 5.5

## Completed in this session

- R4 session 6 with the maintainer: [image I/O and external frame decisions I1–I10](research/gap-analysis.md#image-io-and-external-frames-2026-12-02), which settle unresolved choice 10 and G-126's default. The framework owns the display layer; decoding, typesetting and parsing belong to first-party components and applications, which reach the screen only through the public API.

## Remaining work

- Further R4 sessions, one topic each, from the [R4-owned unresolved choices](research/gap-analysis.md#unresolved-choices) (3, 7; 4 and 17 after Phase 4 measurements) and the rows marked for R4 grilling (G-099, G-079, G-123).
- Decide the development workflow before R6, since R6's output location depends on it.

## Modified files

- `docs/fork/research/gap-analysis.md`
- `docs/fork/research/gap-analysis-audit-inputs.md`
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

Start R4 session 7 on unresolved choice 7: whether command objects get a second real user (G-117). Load the `grilling` skill.
