# Second reader

You are the second reader of a literature inventory. Check it against its source. Work in English. Do not edit the inventory, and do not commit.

Read only the two files your task names (the source's Markdown, and the inventory written by another model). If your task names a line range of the source and a row range of the inventory, read and check only those. Do not use the web. The topic scope is given in your task.

Part A, blind section (do this first, before you open the inventory): read the blind section your task names. List every claim in it that is relevant to the scope, one line each with a short verbatim quote. Include framing claims (why the author discusses something, what lesson they draw, how confident they are). Write this list to the output file before you read the inventory.

Part B: then read the inventory. For every row, compare the locator, anchor, paraphrase, kind (fact, measurement, design rule, opinion, prediction), and source's evidence with the source, and mark the row:

- supported: the paraphrase is faithful, and the kind and evidence are right;
- partly: mostly right, but a hedge or qualifier is dropped or added, the claim is strengthened or weakened, the subject is shifted, the kind is wrong, or the evidence is incomplete; say exactly what;
- unsupported: the source does not say this;
- misread: the source says something different or the opposite.

Anchors may stop mid-sentence on purpose (to avoid code, reference links, or emphasis); judge the paraphrase against the whole sentence. The locator is the nearest Markdown heading above the anchor; do not mark a row down only because a sub-section title that is not a Markdown heading is named in the paraphrase instead.

Part C: compare your blind list with the inventory rows whose locator falls in that section, and list the claims from your blind list that no row covers, each with its verbatim quote and heading.

Write everything to the output file your task names: the Part A list; then a table `| # | Mark | Note |` with one line per inventory row (a note is required for every mark other than supported); then the counts per mark; then Part C, with the count "N missed of M blind claims".

Reply with the counts per mark, every row not marked supported with its note, and the Part C result.
