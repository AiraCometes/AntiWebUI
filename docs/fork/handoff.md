# Handoff

- Updated: 2026-11-27
- Current phase: Phase 2 in progress (started 2026-11-27 by the maintainer); R1 of its plan approved
- Active change: none
- Branch and commit: `phase-2-literature-plan`, from `main` at `ec5e7d2` (Phase 1 merged as [#6](https://github.com/AiraCometes/AntiWebUI/pull/6)); the plan is the last commit
- Agent: Claude Code, Claude Opus 5.5

## Completed in this session

- [Phase 2 plan](research/phase-2-plan.md), draft: workstreams R1–R6, the items carried in from Phase 1, and for R1 (design literature review) the selection criteria, a source register of eight topics (L1–L8), the output format, order, and exit criteria.
- [Literature review template](templates/literature-review.md), with the per-source inventory format.
- anydoc 0.2.4 installed globally through chezmoi; the L1-01 PDF is in `.literature/L1-01/` (SHA-256 `2159e9ce…6d8f`).
- The anchor check, `tools/literature/check_anchors.py`, with 19 tests, as `mise run literature:check` inside `mise run check` and as hk steps.
- Sources from the maintainer added; unreadable ones removed. The reading method: snapshots in `.literature/` (ignored), anydoc for PDF and slides, one subagent per source, anchors checked by a script, a second reader of another model family.
- Roadmap marks Phase 2 in progress; the decision log, the fork README, and the documentation policy point to the plan and the template.

## Remaining work

1. R1, topic L1 (architecture, reactivity, and invalidation): L1-01 to L1-16 are done (inventories in `research/literature/`, each checked by a second reader, its blind-section misses appended). L1-17 (the CMU course) has first-read inventories `L1-17-slides.md`, `L1-17-crc.md`, `L1-17-amulet.md`, and `L1-17-krasner-pope.md`, not yet committed, awaiting their Pi second readers; the Kosbie reading needs OCR on pages 5 and 17, and the maintainer decides between skipping those pages and dropping it; the Buxton reading is HTML only. Next L1-17's second readers, then L1-11, L1-18, and Buxton (HTML only, through pandoc 3.14, added to the chezmoi mise config; the maintainer installs it), one subagent per source (prompts: first reader blind to the fork, second reader Pi `default` with a blind section; at most three Pi runs at a time, because twelve at once hit its rate limit), then the topic review `research/literature-architecture.md`; then L2–L8. HTML pages with no Markdown source are converted with pandoc, chosen by the maintainer on 2026-11-27.
2. R2–R6 as the plan lists them.

## Modified files

- `docs/fork/research/phase-2-plan.md` (new)
- `docs/fork/templates/literature-review.md` (new)
- `.literature/.gitignore`, `tools/literature/` (new)
- `mise.toml`, `hk.pkl`, `_typos.toml` (new)
- `docs/fork/research/literature/L1-01.md` to `L1-16.md` (new)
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

After the maintainer approves the plan, start R1 topic L1 with the literature review template; read the L1 sources and compare them with [A4a](research/audit-capabilities-core.md).
