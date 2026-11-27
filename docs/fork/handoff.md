# Handoff

- Updated: 2026-11-27
- Current phase: Phase 2 in progress (started 2026-11-27 by the maintainer); R1 of its plan approved
- Active change: none
- Branch and commit: `phase-2-literature-plan`, from `main` at `ec5e7d2` (Phase 1 merged as [#6](https://github.com/AiraCometes/AntiWebUI/pull/6)); the last commit is `7092808` (the L1 review fixes); not pushed
- Agent: Claude Code, Claude Opus 5.5

## Completed in this session

- [Phase 2 plan](research/phase-2-plan.md), draft: workstreams R1–R6, the items carried in from Phase 1, and for R1 (design literature review) the selection criteria, a source register of eight topics (L1–L8), the output format, order, and exit criteria.
- [Literature review template](templates/literature-review.md), with the per-source inventory format.
- anydoc 0.2.4 installed globally through chezmoi; the L1-01 PDF is in `.literature/L1-01/` (SHA-256 `2159e9ce…6d8f`).
- The anchor check, `tools/literature/check_anchors.py`, with 19 tests, as `mise run literature:check` inside `mise run check` and as hk steps.
- Sources from the maintainer added; unreadable ones removed. The reading method: snapshots in `.literature/` (ignored), anydoc for PDF and slides, one subagent per source, anchors checked by a script, a second reader of another model family.
- Roadmap marks Phase 2 in progress; the decision log, the fork README, and the documentation policy point to the plan and the template.

## Remaining work

1. R1, topic L1 (architecture, reactivity, and invalidation) is done: every source has its inventory in `research/literature/`, and the topic review is [literature-architecture.md](research/literature-architecture.md), with 17 candidates for R2 and seven principle conflicts for R4, reviewed by Pi (DeepSeek V4.1 Flash, thinking max) and corrected. The maintainer has not reviewed its verdicts yet. Next topic L2, the same way: snapshots, first readers (Sonnet), Pi second readers at most three at a time (twelve at once hit its rate limit), then the topic review, whose ideas are first gathered by subagents that see only the inventories and the scope. Conversion methods are in the plan's step 2 (anydoc for PDF and slides, pandoc 3.14 for HTML cut to its main element, the maintainer's transcription for pages without a text layer).
2. R2–R6 as the plan lists them.

## Modified files

- `docs/fork/research/phase-2-plan.md` (new)
- `docs/fork/templates/literature-review.md` (new)
- `.literature/.gitignore`, `tools/literature/` (new)
- `mise.toml`, `hk.pkl`, `_typos.toml` (new)
- `docs/fork/research/literature/L1-01.md` to `L1-18-*.md`, `docs/fork/research/literature-architecture.md` (new)
- `docs/fork/roadmap.md`, `docs/fork/decisions/README.md`, `docs/fork/README.md`, `docs/fork/documentation-policy.md`, `docs/fork/handoff.md`

## Verification

| Command | Result |
|---|---|
| `mise run check` | passes |
| `curl -L -w '%{http_code}'` on every register URL | 200, except `dl.acm.org` (403 to `curl`) |

## Unresolved issues

- The A6 handoff recorded `RUSTC_WRAPPER=""` in the agent sandbox; in the A7–A9 session it was `kache`. Check `env | rg RUSTC_WRAPPER` before relying on either.
- `/home/airacometes/projects/.a6-mutants` (cargo-mutants output) is outside the repository; the agent cannot delete it.
- Attachments pasted into T3 Code are under `~/.t3/userdata/attachments/`, which the safety hook does not let the agent read; ask for the file in the repository instead.
- Real macOS and Windows devices: no native Linux machine; Windows is this machine's host; a Mac's availability is unknown.
- Open questions from Phase 0 still stand ([plan](quality/ci-and-quality-services.md), [decision log](decisions/README.md#decisions-awaiting-confirmation)).

## Relevant documents

- [Phase 2 plan](research/phase-2-plan.md)
- [Roadmap](roadmap.md)
- [Gap-analysis template](templates/gap-analysis.md)
- Phase 1 audits, through the [fork README](README.md)

## Recommended next action

Ask the maintainer to review the L1 verdicts and candidates in [literature-architecture.md](research/literature-architecture.md); then start topic L2 from the [source register](research/phase-2-plan.md#source-register).
