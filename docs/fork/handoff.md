# Handoff

- Updated: 2026-11-27
- Current phase: Phase 2 in progress (started 2026-11-27 by the maintainer); R1 of its plan approved
- Active change: none
- Branch and commit: `phase-2-literature-plan`, from `main` at `ec5e7d2`; the last commit is `d1a6fc8` (the L2 inventories); not pushed
- Agent: Claude Code, Claude Opus 5.5

## Completed in this session

- Readers changed by the maintainer: from L2 on, first readers and idea gathering run on Pi DeepSeek V4.1 Flash (thinking `max`), second readers on Pi Hy4 Flash Free (thinking `high`); recorded in the [Phase 2 plan](research/phase-2-plan.md#checks), step 10 (`9190e10`).
- The reader instructions, which lived only in a session scratchpad during L1, are committed in [`tools/literature/prompts/`](../../tools/literature/prompts/README.md) with the L1 and L2 scopes (`9190e10`).
- L2 snapshots of all twelve sources in `.literature/` (ignored), sixteen folders; each `source.txt` records URL, retrieval date, version, hashes, and conversion. L2-02 is the PPTX export with `## Slide N` headings added by the main session.
- L2 inventories: sixteen files `research/literature/L2-*.md`, 2,708 rows, each row marked by the second reader and every mark other than supported resolved against the source; missed claims from the blind sections appended (`d1a6fc8`).
- The register records the L2-05 title as published and which parts of L2-02, L2-07, L2-09, and L2-10 are read.

## Remaining work

1. R1 topic L2: the idea-gathering subagents (seven digests, DeepSeek, inventories only) were started in this session; their output is in the session scratchpad and is lost if the session ends. If it is gone, run them again from `tools/literature/prompts/digest.md`, grouped as: L2-01 (three pages); L2-02 and L2-03; L2-04, L2-05, L2-06; L2-07; L2-08, L2-11, L2-12; L2-09; L2-10 (two pages). Then write `research/literature-rendering.md` from the [template](templates/literature-review.md), comparing each idea with upstream through the Phase 1 rendering audit, and have a reviewer of another model family check it.
2. The maintainer has not reviewed the L1 verdicts in [literature-architecture.md](research/literature-architecture.md).
3. Topics L3 to L8, then R2–R6 as the plan lists them.

## Modified files

- `docs/fork/research/phase-2-plan.md`
- `tools/literature/prompts/` (new)
- `docs/fork/research/literature/L2-*.md` (new)
- `docs/fork/handoff.md`

## Verification

| Command | Result |
|---|---|
| `mise run check` | passes; `literature:check` 42 inventories, 0 problems |
| `python3 tools/literature/check_anchors.py --strict` on each L2 inventory | 0 problems |

## Unresolved issues

- Hy4 marks rows more strictly than DeepSeek did as second reader in L1, mostly for dropped hedges and for paraphrases that use the next sentence; its blind sections found 0 to 12 missed claims per source. Whether this means the L1 inventories, checked by DeepSeek, are less complete is not known.
- The A6 handoff recorded `RUSTC_WRAPPER=""` in the agent sandbox; in the A7–A9 session it was `kache`. Check `env | rg RUSTC_WRAPPER` before relying on either.
- `/home/airacometes/projects/.a6-mutants` (cargo-mutants output) is outside the repository; the agent cannot delete it.
- Attachments pasted into T3 Code are under `~/.t3/userdata/attachments/`, which the safety hook does not let the agent read; ask for the file in the repository instead.
- Real macOS and Windows devices: no native Linux machine; Windows is this machine's host; a Mac's availability is unknown.
- Open questions from Phase 0 still stand ([plan](quality/ci-and-quality-services.md), [decision log](decisions/README.md#decisions-awaiting-confirmation)).

## Relevant documents

- [Phase 2 plan](research/phase-2-plan.md)
- [Reader instructions](../../tools/literature/prompts/README.md)
- [Literature review template](templates/literature-review.md)
- [L1 topic review](research/literature-architecture.md), for the form of a topic review
- Phase 1 rendering audit, through the [fork README](README.md)

## Recommended next action

Write the L2 topic review, `research/literature-rendering.md`, from the seven digests and the inventories.
