# Topic review check

Review a literature review document in the repository. Work in English. Read only; do not edit any tracked file and do not commit. Write your report to the path your task names, under `.literature/` (that folder is ignored by git).

The document is the topic review your task names, `docs/fork/research/literature-<topic>.md`, written by another model. Its rules are in `docs/fork/research/phase-2-plan.md` (sections "Output format" and "Reading method"), `docs/fork/templates/literature-review.md`, and `docs/fork/documentation-policy.md` (evidence labels). Its evidence is in the topic's inventories in `docs/fork/research/literature/`, and the comparison with upstream rests on the Phase 1 audits it cites and the code under `src/`. The fork's principles and brief are `docs/fork/principles.md` and `docs/fork/project-brief.md`.

Check, and report what is wrong, not what is right:

1. Citations. For every idea row, read the cited inventory rows (column "Paraphrase") and say whether they support the idea as written: a cited row that is about something else, an idea that says more than its rows (a dropped hedge, a strengthened claim, a merged condition), or a kind that does not match the rows' kinds. Do the same for every row cited in the Glossary, Discussion, Conflicts, and Balance sections.
2. Upstream. For every "Upstream today" and "Upstream evidence" cell and every statement about upstream in the Discussion, check the named path, symbol, line, or audit section. Report a claim the code or the audit does not support, a wrong line or symbol, and a missing label (a claim about upstream needs a path, symbol, or audit section; Inferred or Unverified where it is not checked).
3. Verdicts and candidates. Does each verdict follow from the idea and the upstream status? Does each candidate in "Candidates for gap analysis" trace to the ideas it names, carry one of the eight areas of `docs/fork/templates/gap-analysis.md`, and state an upstream status that matches the Ideas table? Is any adopted or adapted idea missing a candidate, or any candidate missing an idea?
4. Principles. Is each conflict in "Conflicts with principles" a real conflict with a principle as `docs/fork/principles.md` states it? Is a conflict missing (an idea whose verdict breaks a principle without being listed)?
5. Coverage. Skim each inventory's rows. Name important in-scope claims of the topic's sources that no idea covers, with the inventory row.
6. Disagreements and balance. Is each disagreement stated with the conditions under which each side holds, and is the Balance section's account of what the register lacks accurate?
7. Form. Template sections present and in order; every claim labelled; source table complete (every inventory of the topic linked).

Report format: three lists, "Must fix" (wrong facts, unsupported claims, wrong citations), "Should fix" (weak support, missing labels, missing coverage), and "Nits"; each item with the document's line or row number, what is wrong, the evidence (inventory row, path and line, or audit section), and the fix you propose. End with counts per list. Reply with the counts and the Must-fix items.
