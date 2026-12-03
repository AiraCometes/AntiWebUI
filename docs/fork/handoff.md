# Handoff

- Updated: 2026-12-03
- Current phase: Phase 2, R1–R3 complete; R4 in progress (sessions 1–11 done)
- Active change: none
- Branch and commit: `phase-2-r4-replay`, based on the merge of PR #22
- Agent: Claude Code, Claude Opus 5.5

## Completed in this session

- R4 session 11 with the maintainer: [input replay decisions Y1–Y8](research/gap-analysis.md#input-replay-2026-12-03) settle unresolved choice 3. The determinism seams (virtual clock, seed, window size and scale, pinned fonts) and the definitions of what a replay records and when it reproduces are required; the file format and recorder wait for the trigger in Y6.
- Competitor evidence for input replay was added to each `competitor-*.md` report.
- The maintainer decided that the fork uses t3-pstack instead of OpenSpec across the whole fork ([decision log](decisions/README.md#decisions-awaiting-confirmation)). The migration is not done yet.

## Remaining work

- Migrate from OpenSpec to t3-pstack: an ADR that supersedes ADR-0003, the R6 output location, `openspec/` and its checks in `mise.toml` and `hk.pkl`, `AGENTS.md`, `documentation-policy.md`, `roadmap.md` (Phases 5 and 6), `phase-2-plan.md` (R6 row) and the templates. Grill the open points first.
- R4: unresolved choices 4 and 17 wait for Phase 4 measurements, so R4 has no session-ready topic left. Decide with the maintainer whether R4 is complete.
- Before R5: the maintainer's decisions on unresolved choices 1 (accept the R1 reviews) and 2 (L6–L8 dispositions).
- In R5, write the switch criteria for the [build strategy gate](roadmap.md#build-strategy-gate) when Reuse Before Rewrite is rewritten.

## Modified files

- `docs/fork/research/gap-analysis.md`
- `docs/fork/decisions/README.md`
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

Run a grilling session on the OpenSpec to t3-pstack migration: where R6's requirements live, the unit of change in Phase 6, and what happens to `openspec/` and its checks. Then write the ADR that supersedes ADR-0003 and apply it in one pull request. Load the `grilling` skill.
