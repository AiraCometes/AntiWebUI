# First reader

You are the first reader of one source in a literature review. Build an inventory of its claims. Do not judge them, and do not compare them with any project.

Read only the source file named in your task (the Markdown of the document), or only the part of it your task names. Do not read other files in the repository, apart from the check script below if you need to understand an error. Do not look the source up on the web.

The topic scope is given in your task. Claims outside it are left out.

Write the inventory, in English, to the path in your task, in exactly this form (the header lines are given in your task; copy them verbatim, and fill in the marked lines):

```text
# Inventory: <ID>, <title>

<header lines from your task>
- Author's role in the systems described: <only what the text itself says, for example which systems the author works on or built; "not stated" if the text says nothing>
- First reader: <the model named in your task>
- Structure: <the heading outline>

| # | Locator | Anchor | Paraphrase | Kind | Source's evidence | Second reader |
|---|---|---|---|---|---|---|
| 1 | § <heading> | "<verbatim anchor>" | (<short section name>) <paraphrase> | <kind> | <evidence> | |
```

Rules for the rows:

- One row per claim relevant to the scope, in reading order. Cover the whole text, including update notes at the top, prose in every section, speaker notes of slides, and the conclusion. Include framing claims: where the author says what the document is for, why a section discusses its subject, what lesson they draw, or how confident they are. Split a sentence that mixes a description with an evaluation into two rows.
- Locator: `§` and a space, followed by the exact text of the nearest Markdown heading above the claim (a line starting with `#` outside a code block), without the `#` marks (for example `§ Stable identity`). For text before the first heading, use `§ (introduction)`. When the same heading text occurs more than once, still use the plain heading, and name the page or part in the paraphrase's parentheses (for example `(Buttons, Model)`).
- Anchor: a verbatim quote from the Markdown, one sentence at most and at most 300 characters, in straight double quotes. The check normalises Unicode, quotes, and white space, strips `*`, and reduces inline links `[text](url)` to `text`; it does not reduce reference-style links `[text]`, `_underscore emphasis_`, or backticks. Never put Markdown link syntax in an anchor: write an inline link `[text](url)` as its text only (the check matches it), and end the anchor before a reference-style link `[text][ref]` or `_underscore emphasis_`; the repository's Markdown linters reject those in the inventory. Backticks may be copied exactly. Escape `|` inside a cell as `\|`; write a double quote inside the anchor as `\"`.
- Paraphrase: start with the short section name in parentheses, then a faithful English paraphrase. Keep the author's hedges and qualifiers ("I think", "often", "probably", "not necessarily", "almost all", "mostly"); never strengthen or weaken a claim. Do not add interpretation.
- Kind: one of fact, measurement, design rule, opinion, prediction. A statement of how a named system works is a fact (as the author states it); an evaluation or judgement is an opinion; a recommendation or "should" is a design rule; a plan or expectation about the future is a prediction; a number the author measured is a measurement.
- Source's evidence: what the author gives in support (a cited link or work by name, an example, a code sample, a figure, a benchmark, an experiment), or `none`.
- Leave the Second reader column empty.

When done, run from the repository root:

```sh
python3 tools/literature/check_anchors.py --strict <your inventory path>
rumdl check --config .rumdl.toml <your inventory path>
```

Fix every problem they report, until both report none. Do not edit the snapshot files or the script. Do not commit. Keep any helper scripts outside the repository.

Reply with: the number of rows, the counts by kind, the final output of both checks, and any passage you found hard to classify.
