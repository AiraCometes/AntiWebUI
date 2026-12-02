# Handoff

- Updated: 2026-12-02
- Current phase: Phase 2, R1–R3 complete; R4 in progress (sessions 1 and 2 done)
- Active change: none
- Branch and commit: `phase-2-r4-effect-scheduling`, based on `70af074` (PR #11 merged)
- Agent: Claude Code, Claude Opus 5.5

## Completed in this session

- R4 session 2 with the maintainer: [effect scheduling decisions E1–E7](research/gap-analysis.md#effect-scheduling-2026-12-02), which settle G-046.
- [ADR-0009](decisions/0009-signal-writes-only-mark-and-effects-run-at-the-frame-update.md): signal writes only mark, and effects run at the start of the frame's update. Where it is built waits for unresolved choice 11.

## Remaining work

- Further R4 sessions, one topic each, from the [R4-owned unresolved choices](research/gap-analysis.md#unresolved-choices) (3, 5, 6, 7, 10; 4 after its Phase 4 spike) and the rows marked for R4 grilling (G-099, G-079, G-123, G-149).
- Decide the development workflow before R6, since R6's output location depends on it.

## Modified files

- `docs/fork/decisions/0009-signal-writes-only-mark-and-effects-run-at-the-frame-update.md` (new)
- `docs/fork/decisions/README.md`
- `docs/fork/research/gap-analysis.md`
- `docs/fork/research/phase-2-plan.md`
- `docs/fork/handoff.md`

## Verification

| Command | Result |
|---|---|
| `mise run check` | Passed: links with fragments, Markdown lint, spelling, TOML, literature anchors |

## Unresolved issues

- The A6 handoff recorded `RUSTC_WRAPPER=""` in the agent sandbox; in the A7–A9 session it was `kache`. Check `env | rg RUSTC_WRAPPER` before relying on either.
- `/home/airacometes/projects/.a6-mutants` (cargo-mutants output) is outside the repository; the agent cannot delete it.
- Real macOS and Windows devices: no native Linux machine; Windows is this machine's host; a Mac's availability is unknown.
- Open questions from Phase 0 still stand ([plan](quality/ci-and-quality-services.md), [decision log](decisions/README.md#decisions-awaiting-confirmation)).

## Relevant documents

- [R4 decisions](research/gap-analysis.md#r4-decisions)
- [Unresolved choices](research/gap-analysis.md#unresolved-choices)
- [Rows that block the master architecture](research/gap-analysis.md#rows-that-block-the-master-architecture)

## Recommended next action

Start R4 session 3 on G-149, officially supported platforms and the order of manual verification. It is carried in from Phase 1 and feeds R5 directly. Load the `grilling` skill.
