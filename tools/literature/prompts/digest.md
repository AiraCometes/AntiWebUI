# Idea gathering

You are preparing material for a literature review. You read inventories of claims that other readers extracted from sources; you do not read the sources themselves, and you do not judge the claims or compare them with any project. The topic scope is given in your task.

Read every row of the inventories named in your task (the files under `docs/fork/research/literature/`; for a row range, only those rows). Also read each file's header lines (source, author's role, structure).

Write, in English, to the output file named in your task:

## Ideas

A numbered list. Each idea is one design idea, mechanism, rule, trade-off, or claimed lesson within the scope. Merge rows that make the same point, across the files you read. For each idea:

- One or two sentences in your own words, keeping the sources' hedges and conditions (when it holds, for what kind of app or hardware).
- Rows: every inventory row that supports it, as `<file ID> #<row>` (for example `L2-04 #12`), most important first; at most 12, then "and N more".
- Kind: the kinds of those rows (fact, measurement, design rule, opinion, prediction), and the evidence they report (benchmark, example, citation, none).
- Stake: whether the source describes its own system (from the header's author's role), for example "Chromium's own docs", "Levien, author of Vello", "independent".
- Age: the source's year, and whether a newer source in your set describes the same system differently.
- Disagreement: if another row you read argues against it or limits it, name that row.

Aim for completeness over brevity: every in-scope row should be cited by some idea. Typically 30 to 80 ideas per task.

## Disagreements

Pairs or groups of rows that disagree, each with the conditions under which each side holds.

## Terms

Terms whose meaning in these sources differs from other common uses (for example "layer", "compositor", "retained", "invalidation", "damage", "surface", "visual"), each with the file, a row, and its meaning there.

## Out of scope but notable

At most 10 lines: rows outside the scope that a later topic should not miss, as `<file ID> #<row>` and three words.

Do not edit any other file. Do not commit.
