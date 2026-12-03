# Handoff

- Updated: 2026-12-03
- Current phase: Phase 2, R1–R3 complete; R4 in progress (sessions 1–7 done)
- Active change: none
- Branch and commit: `phase-2-r4-commands`, based on the merge of PR #16
- Agent: Claude Code, Claude Opus 5.5

## Completed in this session

- R4 session 7 with the maintainer: [command and key binding decisions C1–C10](research/gap-analysis.md#commands-and-key-bindings-2026-12-03), which settle unresolved choice 7. Key bindings are shortcut values on nodes with an enabled signal, and one value feeds menus, tooltips and assistive technology. Undo history, remapping and palettes are the application's. G-117 moved from DEFER to NEW.
- Competitor evidence for commands and key bindings, gathered at the R3 pinned commits, was added to each `competitor-*.md` report.

## Remaining work

- Further R4 sessions, one topic each, from the [R4-owned unresolved choices](research/gap-analysis.md#unresolved-choices) (3; 4 and 17 after Phase 4 measurements) and the rows marked for R4 grilling (G-099, G-079, G-123).
- Decide the development workflow before R6, since R6's output location depends on it.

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

Start R4 session 8 on G-079, the line-break policy surface (DEFER, marked for R4 grilling). F9 already requires default UAX #14 breaking for CJK, so the session decides only the configurable surface. Load the `grilling` skill.
