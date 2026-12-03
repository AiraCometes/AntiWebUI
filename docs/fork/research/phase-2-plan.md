# Phase 2 plan

- Status: R1 completed by 2026-12-01. Its method was approved by the maintainer on 2026-11-27 (sources, output format, reading method). The maintainer approved the [R2 gap analysis](gap-analysis.md) on 2026-12-02. The maintainer approved the R3 source research. See the [R2 comparison findings](gap-analysis.md#r3-evidence-for-open-choices). R4 started on 2026-12-02; its decisions are in [R4 decisions](gap-analysis.md#r4-decisions) [ADR-0008](../decisions/0008-licence-classes-for-ideas-and-code-from-other-frameworks.md), and [ADR-0009](../decisions/0009-signal-writes-only-mark-and-effects-run-at-the-frame-update.md). R5 and R6 are planned in outline. Phase 2 started on 2026-11-27 (maintainer).
- Baseline: upstream `6908e3119db4ecf7080f57de59870e083f2cbc98`, the commit the Phase 1 audits describe ([ADR-0002](../decisions/0002-track-upstream-as-a-soft-fork.md)).
- Exit condition: the constitution and the master requirements are accepted ([roadmap](../roadmap.md#phase-2-requirements-engineering)).

Phase 2 turns the Phase 1 audits and outside knowledge into accepted requirements. It changes no Rust code.

## Workstreams

Run them in this order. A later workstream may send a finding back to an earlier file; the earlier file is then updated, not copied.

| ID | Workstream | Output | Depends on |
|---|---|---|---|
| R1 | Design literature review: textbook-grade documents and websites on UI framework design, by topic ([below](#r1-design-literature-review)) | `research/literature-<topic>.md`, one per topic | Phase 1 audits |
| R2 | Gap analysis: one row per requirement candidate, classified REUSE … DROP | `research/gap-analysis.md` ([template](../templates/gap-analysis.md)) | R1; the "Inputs for gap analysis" of each audit; the A8 [open items of `07-roadmap.md`](audit-design-docs.md#open-items-in-07-roadmapmd) |
| R3 | Competitor research: GPUI, egui, Iced, Slint, Xilem, Makepad and Rune ([comparison scope](../project-brief.md#framework-comparisons)) | `research/competitor-<framework>.md` ([template](../templates/competitor-analysis.md)); new rows in R2 | R2 |
| R4 | Grilling sessions: settle the open choices R2 and R3 leave, one topic per session | Decisions written into R2, the decision log, or ADRs | R2, R3 |
| R5 | Project constitution: principles with guarantee boundaries and checks; replaces [principles](../principles.md), and writes the switch criteria for the [build strategy gate](../roadmap.md#build-strategy-gate) | `constitution.md` ([template](../templates/project-constitution.md)) and its ADR | R4 |
| R6 | Master requirements: functional and non-functional requirements and non-goals | OpenSpec specs under `openspec/specs/` | R5 |

## R3 comparison criteria

Use the [competitor analysis template](../templates/competitor-analysis.md) for all seven frameworks. Pin each comparison to a commit and cite the implementation that demonstrates the behavior. For platform support, distinguish a backend present in source from behavior verified on a device. For idle behavior, trace what requests a frame and what wakes the event loop. Keep runtime costs unmeasured until a benchmark with a comparable workload exists.

Connect findings to the [R2 open choices](gap-analysis.md#unresolved-choices). For example, distinguish skipping paint from skipping child construction for G-045 and G-100, and distinguish an accessibility bridge from its default feature configuration for G-070. Identify which choice the evidence informs and what a fork-specific test or R4 decision must still settle.

R3 is ready for review when all seven reports cover the template, source limitations are explicit, and each proposed behavior maps to an existing R2 candidate or a distinct new gap. Record the source license for adoption ideas.

## R2 intake after the literature review

The maintainer supplied the [engineering blueprint, revision 2](engineering-blueprint-v2.md) on 2026-12-01. Treat it as a design proposal. Its section numbers identify sources, its S/A/B labels express priority, and its upstream hypotheses remain Unverified until checked against the pinned audit. The [fork roadmap](../roadmap.md) governs phase order and approval.

Use the [blueprint intake](blueprint-intake.md) to follow each source item to its proposed destination. Keep the detailed conditions, workloads and exclusions in the [source](engineering-blueprint-v2.md).

1. Review L6–L8 dispositions with the maintainer. For each distinct observable behavior, reuse the matching gap row and cite its intake references. Preserve differences in workload, platform, failure behavior and acceptance conditions on that row. Where the same topic requires independent decisions, give each decision its own row.
2. Apply the [gap-analysis template](../templates/gap-analysis.md), including dependencies, upstream evidence and the rationale for deferral or exclusion. A proposed API name, optimization or library alone supplies no evidence of a gap.
3. Use R3 for comparisons and R4 for unresolved trade-offs. Route accepted principles and their checks to R5 and accepted behaviors, non-goals and measurable scenarios to R6. Keep structural choices for ADRs and measurement-dependent choices for spikes.

R2 is ready for maintainer review when each literature candidate, blueprint destination and Phase 1 gap input maps to a row or a documented disposition. Check dependency references and classification totals against the table. Record remaining decisions alongside the affected candidates.

## Carried in from Phase 1

- Oracle-first verification from Kuniwak, "バイブ形式手法のハマりどころ2選" (<https://blog.kuniwak.com/entry/vibe-fm>): state the oracle at the start of each change, before specs, design, and tests; check it with examples, counterexample search, and mutation testing; check model fidelity; grill which failures matter before the oracle is written. R5 and the OpenSpec change workflow decide how; the tool-level checks are Phase 4 spikes.
- "Officially supported platforms" from the [decision log](../decisions/README.md#decisions-awaiting-confirmation), settled in R4 ([P1–P10](gap-analysis.md#supported-platforms-2026-12-02)) and written into R5.
- A true idle measurement needs an example that asks for nothing ([A9](../performance/2026-11-26-upstream-baseline.md#windowed-wslg-llvmpipe-and-the-igpu)). R2 records it as a candidate.

## R1: design literature review

### Purpose and limits

R1 collects ideas from how UI frameworks are built in general: architecture, invalidation, rendering, scheduling, layout, text, accessibility, motion, and resource use. Each idea is compared with upstream, using the Phase 1 audits, and judged against the [project brief](../project-brief.md) and [principles](../principles.md). What applies becomes a candidate for R2.

R1 is not competitor research. A source written about one framework is in R1 when it explains a general technique (for example Chromium's RenderingNG pipeline or Flutter's layout protocol). The frameworks in the R3 workstream are studied as products in R3; a design essay by one of their authors may still be R1.

### Source selection

A source qualifies when it meets all of these:

- It explains a design or the reasons for one, not only an API.
- It is a primary source: a specification, a book, a peer-reviewed paper, official architecture documentation, or an essay by someone who built the system.
- It can be cited with a stable URL, DOI, or ISBN, and its version or date can be recorded.

A source is read for what it says about design. Its code is not copied. Short quotations name the source; everything else is in our own words. A source that cannot be read is removed from the register.

### Source register

Approved; the maintainer added L1-13 to L1-17, L2-11, L2-12, and the course materials on 2026-11-27. Each URL answered HTTP 200 on 2026-11-27 unless the access column says otherwise (Confirmed: `curl -L -w '%{http_code}'`). A source the maintainer named twice (the ARIA Authoring Practices Guide, Flutter's architectural overview) keeps its first ID.

#### L1: architecture, reactivity, and invalidation

| ID | Source | Why | Access |
|---|---|---|---|
| L1-01 | Myers, Hudson, Pausch, "Past, present, and future of user interface software tools", ACM TOCHI 7(1), 2000, doi:10.1145/344949.344959 | Survey of toolkit architecture and why some approaches lasted | PDF from the maintainer; `dl.acm.org` answered 403 to `curl` |
| L1-02 | Raph Levien, "Towards a unified theory of reactive UI", 2019 (<https://raphlinus.github.io/ui/druid/2019/11/22/reactive-ui.html>) | Taxonomy of reactive UI as a pipeline of tree transformations | Free |
| L1-03 | Raph Levien, "Towards principled reactive UI", 2020 (<https://raphlinus.github.io/rust/druid/2020/09/25/principled-reactive-ui.html>) | Requirements for reactive UI in Rust | Free |
| L1-04 | Raph Levien, "Xilem: an architecture for UI in Rust", 2022 (<https://raphlinus.github.io/rust/gui/2022/05/07/ui-architecture.html>) | View trees, identity, and incremental update under Rust ownership | Free |
| L1-05 | Raph Levien, "Advice for the next dozen Rust GUIs", 2022 (<https://raphlinus.github.io/rust/gui/2022/07/15/next-dozen-guis.html>) | Problems every Rust GUI framework meets | Free |
| L1-06 | Raph Levien, "Entity-Component-System architecture for UI in Rust", 2018 (<https://raphlinus.github.io/personal/2018/05/08/ecs-ui.html>) | Entity-component storage for UI trees, and its limits | Free |
| L1-07 | Ryan Carniato, "A hands-on introduction to fine-grained reactivity" (<https://dev.to/ryansolid/a-hands-on-introduction-to-fine-grained-reactivity-3ndf>) | Signals, memos, and effects as used by SolidJS, upstream's model | Free |
| L1-08 | TC39 Signals proposal (<https://github.com/tc39/proposal-signals>) | Push-pull evaluation, glitch freedom, and auto-tracking, written as a specification | Free |
| L1-09 | Elm guide, "The Elm Architecture" (<https://guide.elm-lang.org/architecture/>) | Model-update-view with one-way data flow | Free |
| L1-10 | Andrew Clark, "React Fiber architecture" (<https://github.com/acdlite/react-fiber-architecture>) | Interruptible, prioritised reconciliation | Free |
| L1-11 | Jetpack Compose, "Compose phases" and "Architectural layering" (<https://developer.android.com/develop/ui/compose/phases>, <https://developer.android.com/develop/ui/compose/layering>) | Composition, layout, and drawing as separately invalidated phases | Free |
| L1-12 | Flutter, "Architectural overview" and "Inside Flutter" (<https://docs.flutter.dev/resources/architectural-overview>, <https://docs.flutter.dev/resources/inside-flutter>) | Widget, element, and render-object trees; sublinear layout; relayout boundaries | Free |
| L1-13 | Dear ImGui wiki, "About the IMGUI paradigm" (<https://github.com/ocornut/imgui/wiki/About-the-IMGUI-paradigm>) | What immediate mode means and costs, from the author | Free |
| L1-14 | Ian Hickson, "Building a UI framework" (<https://software.hixie.ch/ui-frameworks.pdf>), a Google Docs export dated 2025-10-23 in its PDF metadata | How to build a UI framework, from Flutter's founding lead | Free; 206 pages |
| L1-15 | Linebender, "Advice for the next 100 Rust GUIs" (<https://linebender.org/blog/next-100-guis/>) | Lessons for new Rust GUI frameworks; follows L1-05 | Free; author and date recorded when read |
| L1-16 | Chromium, "Views (Chromium UI framework)" (<https://www.chromium.org/chromium-os/developer-library/guides/views/intro/>) | A native, retained widget toolkit used in production | Free |
| L1-17 | Brad Myers, CMU 05-431/05-631 *Software Structures for User Interfaces*, fall 2021 (<https://www.cs.cmu.edu/~bam/uicourse/05631fall2021/schedule.html>): slides for lectures 4, 6–10, 14, 17, 18, 25, and their free readings: Myers, "Graphical user interface programming" (CRC handbook ch. 48, 2004); Myers et al., "The Amulet environment" (IEEE TSE, 1997); Kosbie et al., "Automatic graphical output management" (1990); Krasner and Pope, "A cookbook for using the model-view-controller user interface paradigm in Smalltalk-80" (JOOP, 1988); Buxton, "Lexical and pragmatic considerations of input structures" (1983) | Course on toolkit internals: input and output models, MVC and state machines, widget hierarchies and geometry management, command objects and undo, one-way constraints | Free: slides (`.pptx` and `.pdf`) and the readings above. |
| L1-18 | MIT 6.813/6.831 *User Interface Design and Implementation*, spring 2018, readings 5 (UI software architecture), 7 (output), and 8 (input) (<https://web.mit.edu/6.813/www/sp18/classes/05-ui-sw-arch/>, `07-output/`, `08-input/`) | View trees, listeners, model-view, and output and input models as taught | Free; the class list page answered 403, each reading 200 |

#### L2: rendering and compositing

| ID | Source | Why | Access |
|---|---|---|---|
| L2-01 | Chromium, "RenderingNG", "RenderingNG architecture", and "Key data structures in RenderingNG" (<https://developer.chrome.com/docs/chromium/renderingng>, <https://developer.chrome.com/docs/chromium/renderingng-architecture>, <https://developer.chrome.com/docs/chromium/renderingng-data-structures>) | A production pipeline from style to pixels: property trees, display lists, compositing, raster | Free |
| L2-02 | Chromium, "Life of a Pixel" slides (<https://docs.google.com/presentation/d/1boPxbgNrTU0ddsc144rcXayGA_WF53k96imRH8Mp34Y/>) | The same pipeline step by step | Free; exported as PPTX, with speaker notes |
| L2-03 | Chromium, "GPU accelerated compositing in Chrome" (<https://www.chromium.org/developers/design-documents/gpu-accelerated-compositing-in-chrome/>) | Layer trees and when to promote a layer | Free; older than RenderingNG |
| L2-04 | Raph Levien, "The compositor is evil", 2020 (<https://raphlinus.github.io/ui/graphics/2020/09/13/compositor-is-evil.html>) | Costs of OS compositors: latency, resize, power | Free |
| L2-05 | Raph Levien, "2D Graphics on Modern GPU", 2019, and "Fast 2D rendering on GPU", 2020 (<https://raphlinus.github.io/rust/graphics/gpu/2019/05/08/modern-2d.html>, <https://raphlinus.github.io/rust/graphics/gpu/2020/06/13/fast-2d-rendering.html>) | GPU 2D rendering approaches and their trade-offs | Free |
| L2-06 | Raph Levien, "Blurred rounded rectangles", 2020 (<https://raphlinus.github.io/graphics/2020/04/21/blurred-rounded-rects.html>) | Closed-form shadows, a common UI primitive | Free |
| L2-07 | Vello (<https://github.com/linebender/vello>) | A GPU compute 2D renderer; design notes in the repository | Free; read the design, not the code: `ARCHITECTURE.md`, `README.md`, and `research/doc/` (`vision.md`, `roadmap_2023.md`, `pathseg.md`) |
| L2-08 | Zed, "Leveraging Rust and the GPU to render user interfaces at 120 FPS" (<https://zed.dev/blog/videogame>) | Primitive batching and SDF shapes in a production Rust UI | Free |
| L2-09 | Apple, *Core Animation Programming Guide* (<https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/CoreAnimation_guide/Introduction/Introduction.html>) | Layer trees with a separate render server | Free; archived; the eight chapters are read, not the appendices of property tables |
| L2-10 | Microsoft, "Visual layer" and "DirectComposition" (<https://learn.microsoft.com/en-us/windows/apps/develop/composition/visual-layer>, <https://learn.microsoft.com/en-us/windows/win32/directcomp/directcomposition-portal>) | OS composition on Windows; where materials such as Mica live | Free; the DirectComposition portal is a list of links, so its pages "Why use DirectComposition?", "Architecture and components", and "Basic concepts" are read with it |
| L2-11 | Lin Clark, "The whole web at maximum FPS: how WebRender gets rid of jank", Mozilla Hacks, 2017 (<https://hacks.mozilla.org/2017/10/the-whole-web-at-maximum-fps-how-webrender-gets-rid-of-jank/>) | Retained display lists drawn by the GPU every frame, like a game engine | Free |
| L2-12 | Flutter, "Impeller rendering engine" (<https://docs.flutter.dev/perf/impeller>) | Shaders compiled ahead of time to avoid first-use jank | Free |
| L2-13 | egui `README.md` and `ARCHITECTURE.md`, and the epaint crate documentation (<https://github.com/emilk/egui>, <https://docs.rs/epaint/>) | Immediate mode drawn by tessellating shapes into textured triangles, with feathering for antialiasing; argues the other way from L2-01 and L2-11 on retained structure | Free; added by the main session on 2026-11-27, at the maintainer's request, to fill the gap L2's review reported |
| L2-14 | Dear ImGui, `docs/BACKENDS.md` (<https://github.com/ocornut/imgui/blob/master/docs/BACKENDS.md>) | The draw-list contract an immediate-mode library hands to a rendering backend: vertex and index buffers, clip rectangles, textures | Free; added as L2-13 |
| L2-15 | Spencer C. Imbleau, *Understanding Hardware-Accelerated 2D Vector Graphics*, master's thesis, Appalachian State University, 2022 (<https://appstate.figshare.com/articles/thesis/Understanding_Hardware-Accelerated_2D_Vector_Graphics/29867612>) | A benchmark of tessellating, compute, and CPU renderers (Pathfinder, resvg, a tessellation renderer) by an author who built none of the renderers compared except a minimal test renderer | Free; added as L2-13. Blend2D's performance page was considered and left out: its results are charts without text, and it is the benchmark of one of the renderers compared |

#### L3: frame pacing and scheduling

| ID | Source | Why | Access |
|---|---|---|---|
| L3-01 | Raph Levien, "Swapchains and frame pacing", 2021 (<https://raphlinus.github.io/ui/graphics/gpu/2021/10/22/swapchain-frame-pacing.html>) | Latency and smoothness across platforms' present models | Free |
| L3-02 | Raph Levien, "Smooth resize in Direct2D", 2018, and "The smooth resize test", 2019 (<https://raphlinus.github.io/personal/2018/04/08/smooth-resize.html>, <https://raphlinus.github.io/rust/gui/2019/06/21/smooth-resize-test.html>) | Why window resize stutters, per platform | Free |
| L3-03 | Android, "Frame pacing" (<https://developer.android.com/games/sdk/frame-pacing>) | Pacing against the display's refresh | Free |
| L3-04 | Robert Nystrom, *Game Programming Patterns*, "Game loop" (<https://gameprogrammingpatterns.com/game-loop.html>) | Fixed and variable time steps, for animation and physics | Free online |

#### L4: layout

[L4 topic review and candidate evidence](literature-layout.md)

| ID | Source | Why | Access |
|---|---|---|---|
| L4-01 | W3C, *CSS Flexible Box Layout Module Level 1* (<https://www.w3.org/TR/css-flexbox-1/>) | The flex algorithm upstream follows, and taffy's oracle | Free |
| L4-02 | W3C, *CSS Grid Layout Module Level 1* (<https://www.w3.org/TR/css-grid-1/>) | Grid sizing | Free |
| L4-03 | Flutter, "Inside Flutter", layout sections (L1-12) | Constraints down, sizes up; one pass; relayout boundaries | Free |
| L4-04 | L1-17 lectures 10, 17, and 18; MIT 6.813 reading 14 (<https://web.mit.edu/6.813/www/sp18/classes/14-layout/>) | Geometry management and constraint solving as taught; reading 14 may be visual layout rather than layout engines, which the review checks first | Free |

#### L5: text and input methods

[L5 topic review and candidate evidence](literature-text.md)

| ID | Source | Why | Access |
|---|---|---|---|
| L5-01 | Aria Desires, "Text rendering hates you" (<https://faultlore.com/blah/text-hates-you/>) | Why text rendering is hard: shaping, fallback, subpixels, emoji | Free |
| L5-02 | lord.io, "Text editing hates you too" (<https://lord.io/text-editing-hates-you-too/>) | Cursors, selection, bidirectional text, and IME in editors | Free |
| L5-03 | Raph Levien, "Text layout is a loose hierarchy of segmentation", 2020, and "Minikin retrospective", 2022 (<https://raphlinus.github.io/text/2020/10/26/text-layout.html>, <https://raphlinus.github.io/text/2022/11/08/minikin.html>) | A pipeline for text layout, from a builder of Android's | Free |
| L5-04 | Raph Levien, "Font fallback", 2019 (<https://raphlinus.github.io/rust/skribo/text/2019/04/04/font-fallback.html>) | Font fallback across platforms | Free |
| L5-05 | Unicode UAX #9 (bidi), UAX #14 (line breaking), UAX #29 (segmentation) (<https://www.unicode.org/reports/tr9/>, <https://www.unicode.org/reports/tr14/>, <https://www.unicode.org/reports/tr29/>) | The specifications text layout must follow | Free |
| L5-06 | MIT 6.813 readings 16 (typography) and 19 (internationalization) (<https://web.mit.edu/6.813/www/sp18/classes/16-typography/>, `19-internationalization/`) | What a toolkit must offer for typography and localisation | Free |

#### L6: accessibility and headless UI

[L6 topic review and candidate evidence](literature-accessibility.md)

| ID | Source | Why | Access |
|---|---|---|---|
| L6-01 | W3C, *ARIA Authoring Practices Guide* (<https://www.w3.org/WAI/ARIA/apg/>) | Keyboard and state patterns for widgets, independent of looks | Free |
| L6-02 | W3C, *Core Accessibility API Mappings 1.2* (<https://www.w3.org/TR/core-aam-1.2/>) | How roles and states map to UIA, AX API, and AT-SPI | Free |
| L6-03 | AccessKit (<https://github.com/AccessKit/accesskit>) | A cross-platform accessibility tree for Rust toolkits | Free |
| L6-04 | Microsoft, "UI Automation" (<https://learn.microsoft.com/en-us/windows/win32/winauto/entry-uiauto-win32>) | The Windows accessibility model | Free |
| L6-05 | Apple, "Accessibility for AppKit" (<https://developer.apple.com/documentation/appkit/accessibility-for-appkit>) | The macOS accessibility model | Free |
| L6-06 | MIT 6.813 reading 18 (<https://web.mit.edu/6.813/www/sp18/classes/18-accessibility/>); L1-17 lecture 24 slides | Toolkit support for accessibility as taught | Free |

#### L7: motion

| ID | Source | Why | Access |
|---|---|---|---|
| L7-01 | Apple, WWDC 2018 session 803, "Designing fluid interfaces" (<https://developer.apple.com/videos/play/wwdc2018/803/>) | Interruptible, gesture-driven, spring-based motion | Free video |
| L7-02 | Material Design 3, "Motion" (<https://m3.material.io/styles/motion/overview>) | Motion as a system: easing, duration, transitions | Free |

#### L8: performance and resources

[L8 topic review and candidate evidence](literature-performance.md)

| ID | Source | Why | Access |
|---|---|---|---|
| L8-01 | Richard Fabian, *Data-Oriented Design*, 2018 (<https://www.dataorienteddesign.com/dodbook/>) | Data layout for cache use; the basis of "Locality First" | Free online |
| L8-02 | Robert Nystrom, *Game Programming Patterns*, "Dirty flag" and "Data locality" (<https://gameprogrammingpatterns.com/dirty-flag.html>, <https://gameprogrammingpatterns.com/data-locality.html>) | Deferred recomputation and cache-friendly layout | Free online |
| L8-03 | Raph Levien, "Rust bloat", 2019 (<https://raphlinus.github.io/rust/2019/08/21/rust-bloat.html>) | Binary size and compile time in Rust GUI code | Free |

### Output format

Two kinds of file, both committed:

- An inventory per source, `research/literature/<source ID>.md`: the claims the reading subagent found, each with its locator, anchor, kind, and the second reader's mark (steps 7–11 of the [reading method](#reading-method)). This is the evidence; the anchor check runs on these files.
- A review per topic, `research/literature-<topic>.md`, from the [literature review template](../templates/literature-review.md). One topic fits in one session.

In the topic review:

- Each idea is one row: what the sources say, citing inventory rows; what upstream does, with evidence from an audit; and a verdict: adopt, adapt, reject, or not applicable.
- Each adopted or adapted idea becomes a candidate with an ID (`L1-C01`, …) and one of the eight requirement areas of the [gap-analysis template](../templates/gap-analysis.md). R2 imports the candidates; the literature files stay the evidence for them.
- An idea that conflicts with a principle is recorded with the conflict, not dropped, so R4 can grill it.
- Every claim carries an evidence label. A claim about a source is Confirmed by its inventory row; a claim about upstream needs a path, symbol, or audit section.

### Reading method

Agreed with the maintainer on 2026-11-27. The aim is that every statement "source X says Y" can be checked against X at once, and that what X says, what we think it means, and what we take from it stay apart.

#### Snapshots and text

1. Each source is saved once, before reading, under `.literature/<source ID>/` in the repository. The folder holds a `.gitignore` that ignores everything but itself, so the snapshots, which are third-party works, are never committed. Each source folder keeps the original file, its URL, the retrieval date, its SHA-256, and the version where one exists (a commit, a revision date, a Wayback Machine capture). A page that changes later is saved again as a new snapshot, not edited in place.
2. PDF, slide, and office files are converted to Markdown with [anydoc](https://github.com/firecrawl/anydoc), installed globally (not in `mise.toml`) at a pinned version, and always with its default `--ocr reject`: `--ocr hosted` would send the source to Firecrawl's service. A scanned PDF that anydoc rejects is reported to the maintainer; when only some pages lack a text layer, the other pages are split out and converted, and the maintainer may transcribe the missing pages, which are inserted in page order after a note saying so. HTML pages are saved as fetched, cut to the page's main element (`<article>` or `<main>`) with iframes removed so that pandoc fetches nothing, and converted to Markdown with pandoc (`-t gfm-raw_html --wrap=none`), installed globally at a pinned version; when the author publishes the page's Markdown source (for example a GitHub Pages blog), that source is saved at a pinned commit and used instead of a conversion; video is read from its transcript, with timestamps. The anydoc version and the SHA-256 of each Markdown file are recorded beside the original.
3. The anchor and the Markdown are normalised the same way before they are compared: Unicode NFKC (which also folds ligatures), bidirectional and zero-width control characters and soft hyphens removed, curly quotes made straight, Markdown links, emphasis, and underline tags reduced to their text, white space collapsed, and words split by a line-end hyphen joined. Confirmed need: anydoc 0.2.4 wraps every line of L1-14 in U+202D and U+202C, and leaves `applica- tions` and `*ubiquitous*` in L1-01.
4. A claim that rests on a figure, table, or equation is checked against the original page, not the Markdown alone.

#### Readers

5. Each source is read by its own subagent, which sees only that source. When one source is too long to read in one context without crowding out earlier parts, it is split at its own headings and each part goes to a separate subagent; a final pass joins the parts' inventories and removes duplicates.
6. The reading subagent is not given the fork's goals, principles, or upstream audits. It is told only the topic's scope. It produces the inventory (step 7). The judgement against the fork (step 9) is made afterwards, by the main session.
7. Inventory before analysis. The inventory lists the source's structure and every claim relevant to the topic, each with a locator (page, heading, or timestamp) and a verbatim anchor of one sentence at most. It includes the framing claims, where the author says why a section discusses its subject or what lesson it draws: the second reader's blind section of L1-01 found 4 claims of 55 missed, all of that kind.

#### Checks

8. [`tools/literature/check_anchors.py`](../../../tools/literature/check_anchors.py) checks every anchor against the normalised Markdown of its snapshot, the SHA-256 of the snapshot files, and every locator: `p. N` and `pp. N–M` against the page boundaries given by the inventory's page marker (the running heads of the PDF), `§ heading` against the text, `§ (introduction)` (text before the first heading, for a source whose Markdown has no title heading) against that text, and `mm:ss` by form. `mise run literature:check` runs it within `mise run check` and skips inventories whose snapshot is not on the machine; `mise run literature:check-strict` fails on them and runs before an inventory is committed. Anchors keep the author's misspellings; `_typos.toml` exempts the anchor cell of an inventory row from the spelling check, and paraphrases are still checked. When the converter drops running heads (anydoc 0.2.4 drops the odd-page heads after page 6 of L1-01), the text between two heads belongs to every page up to the next head, so a reader cites the span the Markdown shows, for example `pp. 6–7`.
9. Three layers per idea, kept apart in the review: what the source says (paraphrase, anchor, and locator); what kind of statement it is (fact, measurement, design rule, opinion, or prediction), with the source's own evidence, the system it describes, and its year; and what the fork takes from it (verdict and rationale).
10. A second reader checks every row: a model of a different family from the first reader's. For L1 the first reader was Claude Sonnet 5.5 and the second Pi `default` (DeepSeek V4.1 Flash). From L2 on, decided by the maintainer on 2026-11-27, every subagent runs in Pi: the first reader and the subagents that gather a topic's ideas are DeepSeek V4.1 Flash (`opencode-go/deepseek-v4.1-flash`, thinking `max`), the second reader is Hy4 Flash Free (`opencode-go/hy4-flash-free`, thinking `high`), and Claude Sonnet 5.5 is no longer used. The L1 inventories, whose second reader was DeepSeek, were checked again by Hy4 on 2026-11-27 and 28 at the maintainer's request; each inventory's `- Recheck:` header line records the result. The reader instructions are in [`tools/literature/prompts/`](../../../tools/literature/prompts/). It gets the snapshot and the inventory and marks each row supported, partly supported, unsupported, or misread. Disagreements are resolved against the source, and the result is recorded in the review.
   For the remaining L8 work, the maintainer selected Pi `opencode-go/deepseek-v4.1-flash` with thinking `max` for every reader role on 2026-12-01 after Hy4 became unavailable. For Fabian nodes 8–12 the blind pass still precedes access to the first inventory, but both readings use the same model family. The L8 topic review also uses this model. Previously completed reviews retain their recorded provenance.
11. Missed claims. The second reader also builds its own inventory of one section the first reader covered, without seeing the first inventory. Claims it finds that the first missed are added, and the miss count is recorded, which shows whether a reader skims. A missed item that rests only on a code sample, or that notes what the source does not say, is counted but not added, and the inventory says why.

#### Reader bias

- Confirmation bias: the reader does not know what the fork wants (step 6), and the inventory comes before any judgement (step 7).
- Correlated errors: the two readers are from different model families (step 10).
- Opinion read as fact: each claim's kind and evidence are recorded (step 9). An opinion or a prediction never becomes a Confirmed fact about the world, only a Confirmed fact about what the source says.
- Authority and stake: each source records its author's role in the system it describes (for example a framework's own documentation, or an author who built it). A claim of superiority from a source with a stake needs a second source or a benchmark before it is used as evidence.
- Age: a source superseded by a newer one (for example L2-01 over L2-03) is named, and the older claim is not used as current fact.
- Selection: each topic's register is checked for a source that argues the other way (for example immediate mode against retained mode). A topic with only one side is reported to the maintainer before the topic is closed.
- Disagreement is kept: when sources disagree, both are recorded with their conditions, not averaged into one claim.

#### Translation and terminology

- No translation inside the pipeline. English sources are read and recorded in English. Japanese is used only in conversation with the maintainer, and a Japanese explanation is never cited as evidence.
- A non-English source (for example the Kuniwak article in [Carried in from Phase 1](#carried-in-from-phase-1)) keeps its anchor in the original language, and its English paraphrase is marked as a translation. The second reader checks that paraphrase against the original.
- Terms drift between sources ("layer", "compositor", "retained", "invalidation", "damage" mean different things in different systems). Each review keeps a glossary that maps each source's term to the meaning it has there; a paraphrase uses the source's meaning, never the fork's.
- The Japanese edition of a review, when it exists, is derived from the English one under the [Japanese edition policy](../documentation-policy.md#japanese-edition).

### Order

L1, L2, L3, L4, L5, L6, L7, L8. L1 comes first because reactivity and invalidation shape every later topic. A topic may be split into two files if it does not fit one session.

### Exit criteria for R1

- Every source in the register is read.
- Every topic file follows the template and labels every claim.
- Every adopted or adapted idea has a candidate ID that R2 can import.
- The maintainer accepts the R1 files.

## Decisions before R1

All made by the maintainer on 2026-11-27.

| Decision | Outcome |
|---|---|
| Sources | The [register](#source-register) above; sources that cannot be read are removed |
| Output format | [Output format](#output-format): an inventory per source and a review per topic |
| Reading method | [Reading method](#reading-method), including reader bias, translation, and terminology |
| Snapshots | `.literature/` in the repository, ignored by git |
| Conversion tool | anydoc, installed globally |
| Second reader | Pi `default` or Claude Sonnet 5.5, a different model family from the first reader |
| Readers from L2 on (2026-11-27) | First reader and idea gathering: Pi DeepSeek V4.1 Flash, thinking `max`; second reader: Pi Hy4 Flash Free, thinking `high`; no Claude Sonnet 5.5 |
