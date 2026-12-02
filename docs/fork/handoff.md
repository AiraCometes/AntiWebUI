# Handoff

- Updated: 2026-12-02
- Current phase: Phase 2, R1 and R2 complete. R3 competitor source research is complete and approved by the maintainer.
- Active change: none
- Branch and commit: `phase-2-r3-competitor-research`, based on `145e2bb70cb3c9b798517705d74ad234c6803284`.
- Agent: Codex, GPT-6.2 Astra

## Completed in this session

Seven dedicated source investigations, four Hy4 reinvestigations and three DeepSeek cross-checks are integrated. The [research index](README.md) links the seven reports. [R3 evidence for open choices](research/gap-analysis.md#r3-evidence-for-open-choices) records the proposed fork checks.

## Remaining work

Discuss the open choices in R4.

## Modified files

Seven competitor reports, the gap analysis, Phase 2 plan, research index and this handoff.

## Verification

Pinned source anchors and referenced R2 IDs were checked locally. Repository checks passed. Runtime, hardware and comparative performance remain unverified.

## Unresolved issues

- The scratchpad scripts used to settle marks (`finalize.py` for a first second reading, `recheck.py` for a later one) are not in the repository; settling is done by the main session against the source, and the scripts only write the agreed cells.
- The A6 handoff recorded `RUSTC_WRAPPER=""` in the agent sandbox; in the A7–A9 session it was `kache`. Check `env | rg RUSTC_WRAPPER` before relying on either.
- `/home/airacometes/projects/.a6-mutants` (cargo-mutants output) is outside the repository; the agent cannot delete it.
- Real macOS and Windows devices: no native Linux machine; Windows is this machine's host; a Mac's availability is unknown.
- Open questions from Phase 0 still stand ([plan](quality/ci-and-quality-services.md), [decision log](decisions/README.md#decisions-awaiting-confirmation)).

## Relevant documents

- [R2 intake](research/phase-2-plan.md#r2-intake-after-the-literature-review)
- [L8 dispositions](research/literature-performance.md#maintainer-review-of-r2-options)

## Recommended next action

Start the R4 discussion with which rows a virtual list must preserve across scrolling.
