# Handoff

- Updated: 2026-11-28
- Current phase: Phase 2 in progress (started 2026-11-27 by the maintainer); R1 of its plan approved
- Active change: none
- Branch and commit: `phase-2-literature-plan`, from `main` at `ec5e7d2`; the last commit is `696b19a` (the fixes to L2 ideas 56–64); not pushed
- Agent: Claude Code, Claude Opus 5.5

## Completed in this session

- Readers changed by the maintainer: from L2 on, first readers and idea gathering run on Pi DeepSeek V4.1 Flash (thinking `max`), second readers on Pi Hy4 Flash Free (thinking `high`); recorded in the [Phase 2 plan](research/phase-2-plan.md#checks), step 10 (`9190e10`).
- The reader instructions, which lived only in a session scratchpad during L1, are committed in [`tools/literature/prompts/`](../../tools/literature/prompts/README.md) with the L1 and L2 scopes (`9190e10`).
- L2 snapshots of all twelve sources in `.literature/` (ignored), sixteen folders; each `source.txt` records URL, retrieval date, version, hashes, and conversion. L2-02 is the PPTX export with `## Slide N` headings added by the main session.
- L2 inventories: sixteen files `research/literature/L2-*.md`, 2,708 rows, each row marked by the second reader and every mark other than supported resolved against the source; missed claims from the blind sections appended (`d1a6fc8`).
- The register records the L2-05 title as published and which parts of L2-02, L2-07, L2-09, and L2-10 are read.
- L2 topic review, [literature-rendering.md](research/literature-rendering.md): 55 ideas, 14 candidates for R2 (L2-C01–C14), seven principle conflicts for R4, six open questions; ideas gathered by seven DeepSeek digests from the inventories only, checked by Pi DeepSeek with [`topic-review.md`](../../tools/literature/prompts/topic-review.md) (11 must-fix, 31 should-fix, 13 nits, all verified and applied) (`4785be1`, `3424918`).
- At the maintainer's request, L2's two gaps filled: L2-13 (egui and epaint), L2-14 (Dear ImGui `BACKENDS.md`), L2-15 (Imbleau's 2022 thesis, a benchmark by someone outside two of the three renderers compared); read, checked by Hy4, settled (`3ba867396485eafce4e6a022f0c0ff82cd1e6eff`); review ideas 56–64, candidate L2-C15, open question 7, and a rewritten Balance, checked by DeepSeek and fixed (`7a60e03`, `696b19a`). Blend2D's performance page was considered and left out (results are charts only, and it is one renderer's own benchmark).
- At the maintainer's request, every L1 inventory checked again by Hy4 (41 runs): 5,500 supported, 101 partly, 1 misread, all fixed; 172 missed claims of 1,744 in new blind sections, the claims of the prose appended (38 rows); each inventory's `- Recheck:` line records the result; L1 review idea 33 reworded, no verdict changed (`3ba867396485eafce4e6a022f0c0ff82cd1e6eff` for L1-14, `8b776ca` for the rest).

## Remaining work

1. The maintainer has not reviewed the verdicts of L1 ([literature-architecture.md](research/literature-architecture.md)) or L2 ([literature-rendering.md](research/literature-rendering.md)). L2's Balance section now names the limits of its one outside benchmark (L2-15).
2. Topic L3 (frame pacing and scheduling), the same way: snapshots, DeepSeek first readers and Hy4 second readers (at most three of each at a time), the main session settling every mark, then digests, the review, and a DeepSeek check. L3 also receives ideas 30, 31, and 36 and open question 3 from L2. Add the L3 scope to `tools/literature/prompts/README.md` first.
3. Topics L4 to L8, then R2–R6 as the plan lists them.

## Modified files

- `docs/fork/research/phase-2-plan.md`
- `tools/literature/prompts/` (new)
- `docs/fork/research/literature/L2-*.md`, `docs/fork/research/literature-rendering.md` (new)
- `docs/fork/research/literature/L1-*.md`, `docs/fork/research/literature-architecture.md` (the Hy4 recheck)
- `docs/fork/handoff.md`

## Verification

| Command | Result |
|---|---|
| `mise run check` | passes; `literature:check` 45 inventories, 0 problems |
| `python3 tools/literature/check_anchors.py --strict` on each L2 inventory | 0 problems |

## Unresolved issues

- The scratchpad scripts used to settle marks (`finalize.py` for a first second reading, `recheck.py` for a later one) are not in the repository; settling is done by the main session against the source, and the scripts only write the agreed cells.
- The A6 handoff recorded `RUSTC_WRAPPER=""` in the agent sandbox; in the A7–A9 session it was `kache`. Check `env | rg RUSTC_WRAPPER` before relying on either.
- `/home/airacometes/projects/.a6-mutants` (cargo-mutants output) is outside the repository; the agent cannot delete it.
- Attachments pasted into T3 Code are under `~/.t3/userdata/attachments/`, which the safety hook does not let the agent read; ask for the file in the repository instead.
- Real macOS and Windows devices: no native Linux machine; Windows is this machine's host; a Mac's availability is unknown.
- Open questions from Phase 0 still stand ([plan](quality/ci-and-quality-services.md), [decision log](decisions/README.md#decisions-awaiting-confirmation)).

## Relevant documents

- [Phase 2 plan](research/phase-2-plan.md)
- [Reader instructions](../../tools/literature/prompts/README.md)
- [Literature review template](templates/literature-review.md)
- Topic reviews: [L1](research/literature-architecture.md), [L2](research/literature-rendering.md)
- Phase 1 audits, through the [fork README](README.md)

## Recommended next action

Ask the maintainer to review the L1 and L2 verdicts and candidates; then start topic L3 from the [source register](research/phase-2-plan.md#l3-frame-pacing-and-scheduling).
