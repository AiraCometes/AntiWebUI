# Handoff

- Updated: 2026-12-02
- Current phase: Phase 2, R1–R3 complete; R4 in progress (session 1 of several done)
- Active change: none
- Branch and commit: `phase-2-r4-virtualization-and-licences`, based on `cdc7afc6da89bcfd9b07c45f9bc76ba9da3be623`
- Agent: Claude Code, Claude Opus 5.5

## Completed in this session

- R4 session 1 with the maintainer: [virtualization decisions V1–V10](research/gap-analysis.md#virtualization-2026-12-02), which settle unresolved choice 8 for G-045.
- [ADR-0008](decisions/0008-licence-classes-for-ideas-and-code-from-other-frameworks.md): per-file licence classes for ideas and code from other frameworks, and crediting every idea taken.
- Decision log: the possible move from OpenSpec to a t3-pstack workflow is recorded as awaiting confirmation, to settle before R6.

## Remaining work

- Further R4 sessions, one topic each, from the [R4-owned unresolved choices](research/gap-analysis.md#unresolved-choices) and the rows marked for R4 grilling (G-046, G-099, G-079, G-123, G-149).
- Decide the development workflow before R6, since R6's output location depends on it.

## Modified files

- `docs/fork/decisions/0008-licence-classes-for-ideas-and-code-from-other-frameworks.md` (new)
- `docs/fork/decisions/README.md`
- `docs/fork/research/gap-analysis.md`
- `docs/fork/research/phase-2-plan.md`
- `docs/fork/handoff.md`

## Verification

| Command | Result |
|---|---|
| `mise run check` | Passed: links, Markdown lint, spelling, TOML, literature anchors (94 inventories) |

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

Start R4 session 2 on G-046, effect scheduling: whether a signal write only marks and effects run at the frame's update. It is the first R4-owned row in the master-architecture blockers. Load the `grilling` skill.
