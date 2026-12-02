---
status: accepted
date: 2026-12-02
decision-makers: AiraCometes (maintainer)
---

# Classify every source file by licence before taking ideas or code from other frameworks, and credit every idea taken

## Context and problem statement

R3 studied seven frameworks whose licences differ, sometimes inside one repository. egui and Makepad's UI crates are `MIT OR Apache-2.0`, Rune is MIT, Iced is MIT with Apache-2.0-derived and BSD-3-Clause-derived files, Xilem and GPUI's framework crates are Apache-2.0 only, Zed's `text` crate is GPL-3.0-or-later, and Slint is `GPL-3.0-only OR LicenseRef-Slint-Royalty-free-2.0 OR LicenseRef-Slint-Software-3.0` (Confirmed: [egui](../research/competitor-egui.md), [Makepad](../research/competitor-makepad.md), [Rune](../research/competitor-rune.md), [Iced](../research/competitor-iced.md), [Xilem](../research/competitor-xilem.md), [GPUI](../research/competitor-gpui.md), [Slint](../research/competitor-slint.md)). The fork is offered under `MIT OR Apache-2.0`, like upstream, and fork contributions keep that dual licence ([Phase 0](../research/phase-0-inspection.md#license-and-tracking-constraints); Confirmed). R4 and later phases will turn these comparisons into requirements and code, so the fork needs one rule for what may be taken and how.

## Decision drivers

- No licence violation, in the fork or in anything the fork might offer upstream.
- Respect for the authors of every framework the fork learns from, beyond what the licences require.
- Upstream's own practice: `anti-webui-symbols-outlined` is Apache-2.0 only to match the font it bundles, and the FFmpeg bindings were written by hand with no header copied ([A2](../research/audit-licenses.md#libraries-loaded-at-run-time); Confirmed).
- Licences differ per file inside one repository (Iced; Confirmed), so a crate's manifest is not enough.

## Considered options

- (a) Take ideas from any source; copy code only where the file's licence lets the copy be redistributed under both MIT and Apache-2.0 terms with its notice.
- (b) Take ideas only; never copy code from any framework.
- (c) Copy from any permissive licence, including Apache-2.0 only.

## Decision outcome

Chosen option: (a), with a separation rule for copyleft and proprietary sources.

The class is decided per source file, from its header and SPDX expression first and the crate manifest second.

| Class | Licences | What the fork may take |
|---|---|---|
| A | MIT, `MIT OR Apache-2.0`, BSD-2-Clause, BSD-3-Clause, ISC, Zlib | Ideas, and code when copying is clearly better than writing it. The copied part keeps its copyright line and licence text in the file, carries its own SPDX expression, is listed in the third-party notices (G-125), and is named in the pull request. Writing the code ourselves stays the default. |
| B | Apache-2.0 only | Ideas only. No code, and no line-by-line translation into another form. Code copied from it could not be offered under MIT. Using such a crate as a dependency, or adding an Apache-2.0-only crate as upstream did, needs its own ADR. |
| C | GPL, LGPL, AGPL, proprietary, source-available, multi-licence offers that include one of these, and files with no licence | Publicly documented behaviour and design ideas only. Fork documents describe them in the fork's own words and may link to the source. Whoever implements a fork requirement, an agent included, does not open these sources while implementing it. Not used as a dependency. |

Upstream's relation to this rule:

- Upstream's copyright lines, `authors` metadata, `LICENSE-MIT` and `LICENSE-APACHE`, and its Apache-2.0-only crate stay as they are.
- Class B and class C material never enters the fork, so nothing the fork might offer upstream carries it. A pull request that contains class A code says so, and upstream decides.

Respect beyond the licence:

- Every idea taken from another framework is credited, whether or not its licence requires it: in the R2 row that adopts it, and in the rustdoc of the module that implements it, with a link to the pinned commit.
- No other framework's name or trademark is used in an API, crate, or product name.
- No performance claim about another framework is made without a comparable measurement ([R3 criteria](../research/phase-2-plan.md#r3-comparison-criteria)).

### Consequences

- Good, because the fork's dual licence stays intact for every file.
- Good, because every idea has a visible origin, for readers and for the authors it came from.
- Bad, because good Apache-2.0-only code, such as Xilem's, must be rewritten rather than copied.
- Bad, because the separation rule for class C requires implementers to work from the fork's requirement text alone, so that text must be complete enough to implement from.

### Confirmation

- Each adoption idea in an R3 report and each R4 decision that draws on another framework names the source file's class.
- Review rejects a copied block without its notice and SPDX expression, and any code from a class B or class C file.
- From Phase 5, cargo-deny's licence allow list encodes the dependency half (G-128), and the notice collector (G-125, G-127) lists class A copies.

## Pros and cons of the options

### (a) Ideas from any source, code from class A only

- Good, because it keeps every licence obligation satisfiable under both of the fork's licences.
- Bad, because the class must be checked per file.

### (b) Ideas only

- Good, because it removes the notice work entirely.
- Bad, because it forbids copying small MIT code that the licence and its authors allow.

### (c) Copy from any permissive licence

- Good, because more code can be reused.
- Bad, because Apache-2.0-only code cannot be offered under MIT, which breaks the dual licence for that file.

## More information

- Revisit when the fork's own licence changes, or when an author of a class B or class C source grants explicit permission, which is recorded in a new ADR.
- Nothing here is legal advice ([A2 scope](../research/audit-licenses.md#scope)).
