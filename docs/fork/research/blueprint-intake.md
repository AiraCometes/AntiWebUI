# Blueprint intake

- Status: Proposed intake for R2. No requirement, class, scope, or phase decision is made here.
- Source: [engineering blueprint, revision 2](engineering-blueprint-v2.md), revised 2026-11-30, 796 lines, SHA-256 `5e12c1889826582bad5cbfbbc5638d923914fde6de67c652395496b66bde3663`.
- Baseline: upstream `6908e3119db4ecf7080f57de59870e083f2cbc98`, the commit the Phase 1 audits describe ([ADR-0002](../decisions/0002-track-upstream-as-a-soft-fork.md)).
- Workstream: R2 in the [Phase 2 plan](phase-2-plan.md#r2-intake-after-the-literature-review).
- Evidence: source items are Confirmed by reading the source at the recorded hash; every destination is a proposal for a downstream decision; an existing candidate or principle is Confirmed by its file, not accepted as a requirement here.
- Scope: this file only. It does not edit the plan, roadmap, handoff, code, or tools, and it does not assign gap-analysis classes.

## 1. What this file does

The blueprint is a design proposal with 26 sections (0–25). R2 needs one intake that says where every substantive item goes, which of the 78 R1 candidates already carry it, and which items need a new gap row. This file is that intake.

It does three things:

- Enumerates every source item under a grammar that a reader can check against the source.
- Routes each item to one primary destination and, where a different document carries part of it, a secondary one.
- Groups true overlaps: several blueprint items that ask for the same contract share one proposed row, and every existing R1 candidate is reused by its precise ID.

It deliberately does not:

- Assign a class (REUSE, EXTEND, OPTIMIZE, NEW, REPLACE, DEFER, DROP). R2 does that with audit evidence.
- Accept, reject, or schedule any item. The [roadmap](../roadmap.md) governs phase order and approval.
- Repeat acceptance criteria from the R1 reviews. It names the candidate and the unique content that must survive.

Two conventions keep the result separable:

- An `R1:L<n>-C<nn>` destination is an existing candidate. R2 imports it as a row; it is not an accepted requirement.
- An `R2:I-nn` destination is a new row proposed by this intake. R2 assigns the final `G-nnn` number and class, and may split or merge it.

## 2. Item model

### 2.1 Grammar

| Kind | Form | Example | Rule |
|---|---|---|---|
| Checkbox | `<section>c<n>` | `4.1c3` | The nth `- [ ]` line in that subsection, in source order. |
| Table row | `<section>t<t>r<r>` | `5t1r2` | Table `t` within the subsection, data row `r`; header and separator excluded. |
| Table cell | `<section>t1r1c<n>` | `21.3t1r1c2` | Only the §21.3 one-row, three-column order table; its cells are separate items. |
| Prose | `<section>p<n>` | `7.4p2` | The nth normative paragraph or sentence outside a checkbox, table, or bullet list. |
| Bullet | `<section>b<n>` | `22b3` | The nth list entry that has no checkbox. |
| Native or stable ID | source or intake ID | `PC-14`, `W07`, `P05`, `DoD3`, `X09` | Used where the source defines an ID (P, PC, W, DoD); `X01`–`X12` are assigned by this intake to §23.1's bullets. No `t/r` form is invented. |

Subsection prefixes are kept for sections that have them (`4.1c2`, `19.2c3`); sections without subsections use the section number (`6c4`). A range keeps its full prefix and is written with `..`; it expands over the last number (`4.1c1..4.1c4`, `5t1r1..5t1r7`). A row with several cells is one item except in §21.3, whose three columns are three delivery rules.

### 2.2 Counting rules

1. Checkboxes count only lines that begin with `- [ ]` or `- [x]` at the start of the subsection; nested prose lists do not count.
2. A table's data rows are the lines after the header and separator; a row that spans the full table width is one item.
3. Prose items are never inferred from a parse. They are enumerated in [Appendix A](#appendix-a-prose-and-bullet-inventory) with their source line, and each one appears in a mapping row.
4. Bullets without checkboxes are enumerated the same way. §23.1's twelve bullets get the stable `X01`–`X12` labels because the mapping to non-goals is one-to-one.
5. `DoD1`–`DoD7` are the numbered §21.4 definition-of-done items; the numbering is the source's.
6. Headings, table headers, the title metadata block, the table of contents, the mermaid diagram, the diagram note, and the illustrative Rust code block are not normative items. They are listed in [§10](#10-non-normative-text).

### 2.3 Counts

The source has **486 normative items**: 173 checkboxes, 165 table items, 69 prose and bullet items, and 79 stable IDs (18 P, 22 PC, 20 W, 7 DoD, 12 X).

The table-item count excludes the P, PC, and W tables, which are counted by their 60 stable IDs, and counts the three §21.3 cells separately from its one row.

| Section | Items | Mapping rows in this file |
|---|---:|---:|
| 0 | 6 | 6 |
| 1 | 19 | 19 |
| 2 | 10 | 4 |
| 3 | 21 | 21 |
| 4 | 18 | 17 |
| 5 | 18 | 17 |
| 6 | 21 | 18 |
| 7 | 42 | 37 |
| 8 | 7 | 4 |
| 9 | 6 | 6 |
| 10 | 13 | 12 |
| 11 | 9 | 6 |
| 12 | 8 | 7 |
| 13 | 10 | 7 |
| 14 | 7 | 6 |
| 15 | 10 | 4 |
| 16 | 8 | 8 |
| 17 | 41 | 27 |
| 18 | 8 | 1 |
| 19 | 20 | 16 |
| 20 | 81 | 76 |
| 21 | 39 | 9 |
| 22 | 7 | 7 |
| 23 | 25 | 25 |
| 24 | 20 | 20 |
| 25 | 12 | 11 |
| **Total** | **486** | **391** |

### 2.4 Verification

The source was parsed locally at the recorded SHA-256. Every checkbox and table row was enumerated in source order; every prose and bullet item was enumerated by hand and recorded with its line. The `Items` column of every mapping table was expanded and compared with that set.

Result: **486 of 486 items covered, 0 missing, 0 extra, 0 duplicates, 391 mapping rows**. The same check fails when one item is removed or listed twice, so it can be rerun by an independent verifier from the grammar and [Appendix A](#appendix-a-prose-and-bullet-inventory).

## 3. Destination vocabulary

| Prefix | Destination | Status |
|---|---|---|
| `R1:L<n>-C<nn>` | An existing candidate from the [L1](literature-architecture.md)–[L8](literature-performance.md) reviews; `R1:L1-C01` is the same ID as `L1-C01` in the review, and the prefix names the workstream. R2 imports the row. | Proposed candidate; the R1 review is accepted, the candidate is not a requirement. |
| `R2:I-nn` | A new gap-analysis row proposed in [§4](#4-new-r2-candidates). | Proposed; R2 assigns the final ID and class. |
| `R5:keep/<name>` | An existing provisional principle in [principles.md](../principles.md) that the constitution restates or extends. | Proposed constitution clause. |
| `R5:add/<name>` | A new constitution clause. | Proposed. |
| `R5:purpose` | The constitution's purpose and value statement. | Proposed. |
| `R6:NG-nn` | A non-goal or deferral in [§6](#6-non-goals-and-deferrals). | Proposed. |
| `R6:perf-contracts`, `R6:workloads`, `R6:change-workflow` | Proposed master-requirement registers for PC-01–PC-22, W01–W20, and the per-change workflow. | Proposed. |
| `P3:*` | A Phase 3 architecture artifact (arc42 building block, contract, or rule). | Proposed downstream home. |
| `P4:*` | A Phase 4 spike or decision. | Proposed downstream home. |
| `P5:*` | A Phase 5 infrastructure item. | Proposed downstream home. |
| `ADR:*` | A new architecture decision record candidate. | Proposed. |
| `ADR-0002` | The accepted soft-fork decision. | Accepted. |
| `AUD:*` | Reconciliation against a Phase 1 audit at the pinned SHA. | Proposed action; the audit exists. |
| `DL:*` | An entry in the decision log's awaiting-confirmation table. | Proposed. |
| `ROADMAP:blueprint` | The roadmap section that already maps blueprint phases and stages to fork phases. | Existing in the working tree. |
| `R2:disposition-rule` | The evidence and classification rule in the [gap-analysis template](../templates/gap-analysis.md), applied by this intake: evidence first, no class from a label. | Proposed rule; the template exists. |
| `R3:xilem` | The R3 competitor file for Xilem and Masonry. | Planned workstream output. |

A destination is a home, not an acceptance. The `R1:L` rows are candidates that R2 still classifies; the `R2:I` rows are proposals; `R5`, `R6`, `P3`, `P4`, and `P5` are downstream documents that do not exist yet. Only `ADR-0002`, the roadmap, and the Phase 1 audits are accepted or existing artifacts, and they are referenced as context.

Some `P3`–`P5` artifacts appear only in an I row's dependency column. They are downstream homes for a row that R2 may accept, not a second destination for a source item.

## 4. New R2 candidates

These rows are proposed because no existing R1 candidate covers the whole contract. The dependency column lists prerequisites and, for a measurement-dependent row, the spike or register that will settle it; R2 keeps the prerequisite part for the gap-analysis template. Each reuses an R1 candidate where one exists and names the unique content that would be lost if it were merged silently. Class is a suggestion for R2, not a decision.

| ID | Proposed row | Area | Suggested class | Depends on or settled by | Blueprint |
|---|---|---|---|---|---|
| I-01 | Damage model, bounds, and culling | rendering | EXTEND | L1-C01, L2-C05 | 4.1, 10.2, 17.1 |
| I-02 | Adaptive damage strategy and cost selection | rendering | EXTEND | I-01, L3-C07 | 4.1 |
| I-03 | Display-list and render-layer reuse | rendering | EXTEND | L1-C11, L2-C04 | 4.1 |
| I-04 | Custom Canvas damage propagation | rendering | EXTEND | I-01, L2-C05, I-34 | 4.1, 4.2 |
| I-05 | GPU context, device ownership, and renderer boundary | rendering | NEW | I-34 | 4.2, 17.1 |
| I-06 | GPU buffer lifecycle and device-loss recovery | rendering | EXTEND | I-49 | 4.2, 17.1 |
| I-07 | Memory budget model and accounting | lifecycle and resources | EXTEND | L2-C01, L8-C03 | 5.1, 7.4 |
| I-08 | Reclaim policy and cache oscillation | lifecycle and resources | EXTEND | I-07, L2-C01 | 5.1, 7.1, 7.4 |
| I-09 | Allocation strategy by lifetime | lifecycle and resources | NEW | I-46, L8-C01 | 5, 19.3 |
| I-10 | Allocator comparison | lifecycle and resources | DEFER | I-09, P4:allocator, L8-C04 | 5 |
| I-11 | Cross-cutting RAM cache policy | lifecycle and resources | NEW | I-07, P4:cache-policy, L8-C03 | 7.1, 7.4 |
| I-12 | Persistent disk cache | lifecycle and resources | NEW | I-11 | 7.1 |
| I-13 | Hash and key policy | lifecycle and resources | NEW | I-48, P4:hashing | 7.1, 7.2 |
| I-14 | GlyphKey completeness | typography and effects | EXTEND | L2-C02, I-26 | 7.2 |
| I-15 | Reactive graph hygiene and suspension | lifecycle and resources | EXTEND | L1-C04, L1-C12 | 9 |
| I-16 | No-op updates and update classification | rendering | EXTEND | L1-C01, L8-C02 | 6, 9 |
| I-17 | Public API tiers, stability, and update contracts | extensibility | NEW | R5:keep/controlled-public-api | 6 |
| I-18 | Machine-readable API specification | extensibility | NEW | I-17 | 6.1, 15.2 |
| I-19 | Incremental layout fast paths and boundaries | spatial and input | EXTEND | L4-C04, L8-C02 | 10.1 |
| I-20 | Coordinate, transform, and clipping contract | spatial and input | NEW | L4-C06, R5:keep/physical-pixel-precision | 10.1, 10.2 |
| I-21 | Input engine, gestures, and event delivery | spatial and input | EXTEND | L1-C13, L6-C03 | 10.3 |
| I-22 | Spatial index and incremental hit testing | spatial and input | DEFER | I-20, L8-C06 | 10.3 |
| I-23 | Lifecycle states and provider notifications | lifecycle and resources | NEW | L1-C12 | 11 |
| I-24 | Scheduler deadlines, backpressure, and priorities | motion | NEW | L3-C02, L3-C07 | 11, 17.6 |
| I-25 | Shaping and text-layout cache reuse | typography and effects | EXTEND | L5-C06, L5-C10 | 7.1, 12 |
| I-26 | Shared and paged glyph atlas | typography and effects | EXTEND | L2-C02 | 12, 17.5 |
| I-27 | Platform capability contract and matrix | extensibility | NEW | A5, I-34 | 13, 17.1 |
| I-28 | Multi-window, embedding, and desktop integration | extensibility | DEFER | L3-C03, A5 | 13 |
| I-29 | Accessibility semantic bridge and default policy | headless UI and accessibility | EXTEND | L6-C01, L6-C02 | 13 |
| I-30 | Feature matrix and exclusion guarantees | extensibility | EXTEND | L8-C05 | 14 |
| I-31 | Build-time specialization and AOT | extensibility | DEFER | I-30, P4:build-time, L8-C05 | 14 |
| I-32 | Headless component behavior contracts | headless UI and accessibility | NEW | L6-C02, L1-C13 | 15.1 |
| I-33 | External asset and tool integration contracts | extensibility | NEW | I-17, I-18 | 15.2 |
| I-34 | Surface descriptor and GPU interop contract | rendering | NEW | I-49 | 17.1, 17.5 |
| I-35 | External frame damage and acceptance contract | rendering | NEW | I-01, I-44 | 17.1, 17.6 |
| I-36 | Color management contract | rendering | NEW | L2-C13, I-34 | 17.2 |
| I-37 | Color conversion engine accuracy | rendering | DEFER | I-36, P4:color-engine | 17.2 |
| I-38 | Sampling and quality policy | rendering | NEW | I-36, P4:sampling, L2-C09 | 17.3 |
| I-39 | CPU/GPU resizing decision | rendering | DEFER | I-38, P4:cpu-resize | 17.3 |
| I-40 | Image I/O contract and input validation | rendering | NEW | I-34, P4:image-codecs | 17.4 |
| I-41 | Image codec and SVG cache decisions | rendering | DEFER | I-40, P4:image-codecs | 17.4 |
| I-42 | Adaptive texture atlas, array, and tiling | rendering | NEW | L2-C01, L2-C02, L2-C09, P4:atlas-allocator | 17.5 |
| I-43 | Texture pools, streaming, and compression | rendering | NEW | I-42, P4:gpu-compression | 17.5 |
| I-44 | Timestamped external frame adapter | rendering | NEW | I-34 | 17.6 |
| I-45 | Virtualization engine | spatial and input | NEW | L1-C07, L4-C09 | 18 |
| I-46 | Typed handles and generation semantics | lifecycle and resources | EXTEND | L8-C02 | 19.1, 19.3 |
| I-47 | Revision model | lifecycle and resources | EXTEND | L1-C01, L1-C02, L8-C02 | 19.1 |
| I-48 | Async request identity and stale-result rejection | lifecycle and resources | NEW | I-47, L8-C08 | 19.2 |
| I-49 | CPU/GPU completion and retirement | lifecycle and resources | NEW | I-46, I-48 | 19.3 |
| I-50 | Concurrency reclamation and verification scope | testing and performance | DEFER | P4:model-checking, L8-C08 | 19.3 |
| I-51 | Measurement schema and metric definitions | testing and performance | NEW | L8-C04, L3-C01, L2-C11 | 20.1, 20.3 |
| I-52 | Vectorized geometry | testing and performance | DEFER | L8-C01 | 8 |

Rows marked DEFER are still proposed as gap rows; the class records that the blueprint itself makes them measurement- or phase-dependent. No row is suggested REPLACE: the blueprint's replacement ideas are conditional (I-05) or rejected (R6:NG-08 to R6:NG-19). R2 may reclassify any row.

## 5. Constitution clauses

R5 is the home for principles, guarantee boundaries, and their checks. `existing` means the clause is present in the provisional principles file; it is not accepted until R5. Existing clauses keep their names from [principles.md](../principles.md); new clauses are added only where the blueprint states an obligation the existing sixteen do not cover. The table lists the clauses the blueprint touches, not the whole constitution.

| Clause | Status | Statement |
|---|---|---|
| R5:keep/native-first | existing | No WebView, Chromium, DOM, or JavaScript runtime |
| R5:keep/cross-platform-first | existing | Windows, macOS, and Linux are equal targets |
| R5:keep/physical-pixel-precision | existing | Integer physical-pixel layout under fractional scaling |
| R5:keep/zero-idle-rendering | existing | No acquire, submit, present, or periodic wakeup without a reason |
| R5:keep/zero-hot-path-allocation | existing | No heap allocation in the warmed-up steady-state redraw path |
| R5:keep/pay-for-what-you-use | existing | Unused features cost nothing at run time |
| R5:keep/locality-first | existing | Data and work stay close to where they are used |
| R5:keep/bounded-resources | existing | RAM and VRAM have budgets and eviction |
| R5:keep/reuse-before-rewrite | existing | Keep upstream assets; every rewrite needs evidence |
| R5:keep/benchmark-driven-development | existing | Performance claims need reproducible benchmarks |
| R5:keep/architecture-as-code | existing | Structural rules are machine-checked |
| R5:keep/explicit-ownership | existing | Every resource has one owner and a defined lifetime |
| R5:keep/minimal-abstraction | existing | An abstraction needs two real users |
| R5:keep/controlled-public-api | existing | Public API grows only on purpose |
| R5:add/change-driven | new | Process only what changed, at the earliest affected stage |
| R5:add/demand-driven | new | Do not initialize, compute, load, or materialize before it is needed |
| R5:add/work-proportional | new | Work scales with the change and its dependency scope, not total size |
| R5:add/allocation-aware | new | Allocation strategy follows lifetime; no global allocator is imposed |
| R5:add/deadline-aware | new | Input and presentation deadlines order work; background work is regulated |
| R5:add/compile-time-optimized | new | Statically decidable work moves to build time |
| R5:add/correctness-first | new | Correctness, accessibility, Unicode, and safety outrank speed |
| R5:add/progressive-disclosure | new | Ordinary APIs stay small; lower-level APIs are opt-in |
| R5:add/fidelity-aware | new | Color, luminance, coordinates, and sampling keep explicit contracts |
| R5:add/cache-aware | new | Regeneration cost, retained capacity, and lookup cost are judged together |
| R5:add/responsibility-first | new | The Core excludes media, playback, and application responsibilities |
| R5:add/accessibility-default | new | Accessibility is on by default; exclusions are documented requirements |

## 6. Non-goals and deferrals

The out-of-scope column of §16, the rejected items of §23.1, and the explicit exclusions in §6.1, §14, §15.2, §16, and §17.4 share one register. `out of scope` is permanent scope; `rejected` is a declined proposal; `deferred` is a valid option outside the current horizon.

| ID | Non-goal or deferral | Kind | Blueprint |
|---|---|---|---|
| R6:NG-01 | Application business logic, application data models, search, classification | out of scope | 16 |
| R6:NG-02 | Image editing, file management, persistent media libraries | out of scope | 16 |
| R6:NG-03 | Persistent thumbnail management, encoding and conversion services, archive compression | out of scope | 16, 17.4 |
| R6:NG-04 | Demux, playback engines, playback clocks, A/V synchronization policy | out of scope | 16 |
| R6:NG-05 | Audio decoding, playback, mixing, DSP, audio device management, audio processing crates | out of scope | 16 |
| R6:NG-06 | Application persistent caches, databases, storage, network synchronization | out of scope | 16 |
| R6:NG-07 | Specific applications, independent UI compilers, other projects' roadmaps | out of scope | 16, 15.2 |
| R6:NG-08 | Porting the renderer to Zig without performance evidence | rejected | 23.1 |
| R6:NG-09 | Custom general-purpose allocator, custom hash function, or whole GPU abstraction from scratch | rejected | 23.1 |
| R6:NG-10 | One cache algorithm or one hash function for everything | rejected | 23.1 |
| R6:NG-11 | A retained texture for every UI node | rejected | 23.1 |
| R6:NG-12 | Large generic abstraction before unused features are excluded | rejected | 23.1 |
| R6:NG-13 | Web runtime, DOM, or JavaScript compatibility as a Core objective | rejected | 23.1, 15.1 |
| R6:NG-14 | Implementing applications, external compilers, or specific design kits as a completion criterion | rejected | 23.1 |
| R6:NG-15 | Audio, media, persistent thumbnails, encoding, demux, and playback-engine development | rejected | 23.1 |
| R6:NG-16 | OxideAV, HTTP/OpenAPI infrastructure, custom generational GC, uniform generation metadata on all nodes | rejected | 23.1, 6.1 |
| R6:NG-17 | Replacing decoders or GPU APIs by name rather than measurement and boundaries | rejected | 23.1 |
| R6:NG-18 | Unmeasured speedup multipliers or RAM reduction rates as specifications | rejected | 23.1 |
| R6:NG-19 | Sacrificing events, Unicode, accessibility, or memory safety for performance | rejected | 23.1 |
| R6:NG-20 | C ABI or Zig support as a requirement at this stage | deferred | 2.1 |

## 7. Other downstream destinations

These are the Phase 3, Phase 4, Phase 5, ADR, audit, and decision-log homes referenced by the mapping, by an I row's dependency column, or named as the intended Phase 3 home for an R2 row. They are listed once so every code is defined. `P5:workload-runner` and `P5:dependency-cost` are downstream of `R6:workloads` and `L8-C05` respectively.

| Destination | Scope | Blueprint |
|---|---|---|
| P3:layering | Layer responsibilities and dependency direction in the arc42 building-block view | §2, §16 |
| P3:render-contract | Display list, damage, typed handles, coordinates, time, and Surface contracts | §4, §17.1 |
| P3:gpu-context | Device, queue, and external-memory ownership and sharing rules | §4.2, §17.1 |
| P3:memory-managers | Cache, allocation, and resource manager boundaries | §7.4 |
| P3:coordinates | Logical, physical, world, local, and screen spaces; transform and clip rules | §10 |
| P3:lifecycle | Handle, revision, request, submission, and cache-aging lifetimes | §19 |
| P3:public-api | API tiers, stability categories, and extension boundaries | §6 |
| P3:color | Color pipeline stages, bit depth, and output contracts | §17.2 |
| P3:virtualization | Item provider, item key, and measure contracts | §18 |
| P3:feature-architecture | Crate and Cargo Feature boundaries and target cfg | §14 |
| P3:platform-services | Capability detection, fallback, and OS service boundary | §13, §17.1 |
| P3:scheduler | Deadline, backpressure, and lifecycle state machine | §11 |
| P3:upstream-sync | Upstream sync flow, branch roles, and merge gates | §22 |
| P4:benchmark | Criterion, Divan, Gungraun, and profiler choice per workload | §20.4 |
| P4:dispatch | Static versus dynamic dispatch and lock-free justification | §6 |
| P4:allocator | System, mimalloc, and per-lifetime allocator comparison | §5 |
| P4:cache-policy | Moka, quick_cache, LRU, TinyLFU, and scan resistance on equal workloads | §7 |
| P4:hashing | FxHash, AHash, std, XXH3, and BLAKE3 on measured key distributions | §7.2 |
| P4:color-engine | moxcms against qcms or Little CMS for ICC accuracy and memory | §17.2 |
| P4:sampling | Filter, EWA, anisotropic, and anti-ringing choices by quality policy | §17.3 |
| P4:cpu-resize | fast_image_resize against existing paths, with color and alpha handled separately | §17.3 |
| P4:image-codecs | zune, image, image-webp, QOI, and SVG cache decisions | §17.4 |
| P4:atlas-allocator | etagere, guillotiere, and texture/atlas allocation and fragmentation | §17.5 |
| P4:external-surfaces | D3D11/12, IOSurface/Metal, and DMA-BUF/Vulkan support in wgpu and native backends | §17.1 |
| P4:platform-capabilities | Partial Present, HDR, materials, memory pressure, and device recovery per OS | §13, §17.2 |
| P4:build-time | AOT UI, static style resolution, shader precompilation, LTO, and PGO | §14 |
| P4:model-checking | Kani, Miri, Quint or Stateright, Loom, and Shuttle scope | §19.3, §20.4 |
| P4:technology-candidates | Version, licence, API, security, and maintenance checks for §24 targets | §24 |
| P4:gpu-compression | GPU texture compression support, use cases, and quality | §17.5 |
| P5:api-drift | Rustdoc JSON, cargo-public-api, and cargo-semver-checks in CI | §6.1 |
| P5:feature-matrix | cargo-hack builds for minimal, desktop, GPU canvas, and fidelity configurations | §14 |
| P5:quality-gates | Gate tiers, tool matrix, runners, and platform coverage | §20.4, §20.5 |
| P5:perf-gates | Baselines, noise margins, dedicated jobs, and regression records | §20.5 |
| P5:fidelity-oracles | Reference renderer, ICC and alpha fixtures, HDR and color-difference tests | §20.4 |
| P5:workload-runner | Repeatable W01–W20 runs with recorded conditions | §20.3 |
| P5:test-providers | All framework behavior testable through test providers alone | §2 |
| P5:upstream-sync-gates | Feature, API, safety, and performance gates during synchronization | §22 |
| P5:delivery-order | Design-first order, parallel tracks, and shared-module ownership | §21.3 |
| P5:change-checklist | Per-change definition of done in the OpenSpec workflow | §21.4 |
| P5:dependency-cost | Build-time and binary-size cost recorded per dependency or feature | §14, §20.4 |
| ADR:language-policy | Rust now; borrow Zig allocator, arena, layout, and specialization ideas | §2.1 |
| ADR:external-media-adapters | Keep video and FFmpeg as optional adapters, outside the Core | §16, §17.4 |
| ADR:upstream-branches | Adopt or reject upstream/*, sync/*, port/*, feature/*, and ports.toml | §22 |
| ADR:performance-tradeoffs | Record intentional correctness or accessibility trade-offs | §20.5 |
| AUD:recheck | Re-audit every §3 hypothesis at one pinned SHA and record paths and results | §3, §23 |
| AUD:A1 | Dependencies, features, duplicates, and cycles | §3, §23 |
| AUD:A3 | wgpu fork changes and maintenance cost | §3 |
| AUD:A4a | Core model, reactivity, layout, text, input, and scrolling | §3, §9 |
| AUD:A4b | Renderer, damage, layers, atlas, GPU canvas, pacing | §3 |
| AUD:A4c | Platform backends, media surfaces, accessibility, IME | §3 |
| AUD:A5 | Per-OS build, run, test, and backend matrix | §3, §13 |
| AUD:A6 | Test inventory, oracles, skips, coverage, mutation sample | §3 |
| AUD:A8 | Design documents, limits, stale statements, and open items | §3 |
| R6:perf-contracts | PC-01–PC-22 as measurable requirements with conditions and exceptions | §20.2 |
| R6:workloads | W01–W20 as reproducible scenarios with recorded hardware and seeds | §20.3 |
| R6:change-workflow | Per-change review, measurement, risk, and upstream-impact fields | §21.4 |
| DL:pull-requests-upstream | Whether to send upstream pull requests at all, and the approval rule | §22 |
| R2:disposition-rule | Classify each row; a proposed API or library alone is not evidence | §0, §24 |
| R3:xilem | Xilem and Masonry as competitor and design reference | §24 |

## 8. Mapping

Read each table by its `Items` column. `Destination` lists the primary home first; a semicolon separates a secondary home that carries part of the item. A secondary home is not a second requirement.

### 8.1 Source §0: purpose and how to read this document

| Items | Destination | Routing note |
|---|---|---|
| 0p1 | R5:add/progressive-disclosure; R5:keep/cross-platform-first | The ordinary-API foundation and the three target platforms are constitution purpose, not a new capability row. |
| 0p2 | R5:add/responsibility-first; R6:NG-01..R6:NG-07 | Pure UI Core, optional image and frame extensions, no media or playback scope; the §16 boundaries carry the detail. |
| 0b1 | R2:disposition-rule; AUD:recheck | Objectives are not an inventory: R2 must reuse audited upstream behavior first. |
| 0b2 | AUD:recheck | Every upstream statement is provisional until rechecked at the pinned SHA. |
| 0b3 | R2:disposition-rule | S, A, and B express priority only; no class or implementation follows from a label. |
| 0b4 | R2:disposition-rule | Example API names are evidence of intent, not of an existing or missing symbol. |

### 8.2 Source §1: fundamental principles

| Items | Destination | Routing note |
|---|---|---|
| P01 | R5:add/change-driven | Process only what changed, at the earliest affected stage. |
| P02 | R5:add/demand-driven | Defer initialization, computation, loading, and materialization. |
| P03 | R5:add/work-proportional | Work scales with the change and its dependency scope, not total system size. |
| P04 | R5:add/allocation-aware | Avoidance first, then lifetime-matched allocation; this extends the hot-path clause. |
| P05 | R5:keep/locality-first | Data-oriented layout becomes the guarantee boundary of the existing locality clause. |
| P06 | R5:keep/bounded-resources | CPU and GPU retention and cache capacity have budgets and eviction. |
| P17 | R5:add/cache-aware | Regeneration cost, retained capacity, and lookup cost are judged together; §7 carries the accounting. |
| P07 | R5:add/deadline-aware | Input and presentation deadlines order work; background work is regulated. |
| P08 | R5:keep/cross-platform-first | OS and GPU capabilities sit behind the common API with fallbacks. |
| P09 | R5:keep/pay-for-what-you-use | No cost for unused features, at run time and in distribution. |
| P10 | R5:add/compile-time-optimized | Move statically decidable work to build time; §14 holds the delivery mechanisms. |
| P11 | R5:add/correctness-first | Rendering, input, Unicode, accessibility, and safety outrank performance. |
| P12 | R5:keep/benchmark-driven-development | Measurement and reproducibility are the evidence rule already in principles.md. |
| P13 | R5:keep/reuse-before-rewrite | Soft-fork upstream; a custom replacement needs evidence. |
| P14 | R5:add/progressive-disclosure | Small ordinary API; lower-level layers are opt-in and stable-controlled. |
| P15 | R5:add/fidelity-aware | Color, luminance, coordinates, and sampling keep explicit contracts. |
| P16 | R5:keep/explicit-ownership | Handle validity, revisions, asynchronous completion, and resource lifetime stay separate. |
| P18 | R5:add/responsibility-first | UI and rendering responsibilities exclude media, playback, and application logic. |
| 1p1 | R5:add/correctness-first; R5:keep/bounded-resources | No hit-rate or FPS target in isolation; resident memory and idle overhead are explicit trade-off terms. |

### 8.3 Source §2: architecture and separation of responsibilities

| Items | Destination | Routing note |
|---|---|---|
| 2p1 | (not normative) | The mermaid diagram is an illustration; the same sentence says it does not imply crates. |
| 2t1r1..2t1r7 | P3:layering | Facade, UI core, render contract, renderer, platform, infrastructure, and extensions; one arc42 building block per row. |
| 2p2 | P3:layering; R5:add/responsibility-first; P5:test-providers; R5:keep/architecture-as-code | Dependency direction, safe public boundaries, no fragmentation, and test-provider-only verifiability. |
| 2.1p1 | ADR:language-policy; R5:keep/reuse-before-rewrite; R6:NG-20 | Rust stays; Zig ideas are adopted in Rust, and no C ABI or Zig requirement is created now. |

### 8.4 Source §3: initial upstream audit hypotheses

| Items | Destination | Routing note |
|---|---|---|
| 3p1 | AUD:recheck | Method: separate specification, implementation, testing, and hardware; record SHA and paths. |
| 3t1r1 | AUD:A4a | UI model: Builder, retained mode, fine-grained signals; dependency tracking and invalidation. |
| 3t1r2 | AUD:A4b | Custom wgpu renderer, GPU canvas, event-driven operation, partial rendering. |
| 3t1r3 | AUD:A4a; AUD:A4b | Allocator, SlotMap, Vec, Rc/RefCell use; reuse, shrinking, reclamation. |
| 3t1r4 | AUD:A4a | HashMap and purpose-specific IDs; internal versus external keys. |
| 3t1r5 | AUD:A4b | Shelf packing, RGBA8 atlas, paging, R8 separation, sharing. |
| 3t1r6 | AUD:A4b; AUD:A8 | Image store: async load, display-size resize, mipmaps, eviction, CPU pixel release. |
| 3t1r7 | AUD:A4b | Per-bitmap textures and glyph atlas; image atlas, array, or tiling. |
| 3t1r8 | AUD:A4a; AUD:A8 | content_visibility_auto, off-screen skipping, anchors; true virtual lists and grids. |
| 3t1r9 | AUD:A4a; AUD:A4b | SlotMap, dirty flags, canvas version, bitmap IDs; typed IDs and completion contracts. |
| 3t1r10 | AUD:A4c | Optional video extension, GPU color conversion, external Surface integration per OS. |
| 3t1r11 | AUD:A4a; AUD:A1 | Public Rust APIs only; Rustdoc JSON or machine-readable type, feature, and capability metadata. |
| 3t1r12 | AUD:A3; AUD:A4b | DX12 disk shader cache; keys, compatibility, corruption, OS differences. |
| 3t1r13 | AUD:A4a | Facade, Builder, extension and customization paths; public boundaries and semantic compatibility. |
| 3t1r14 | AUD:A1; AUD:A5 | Cargo Features; effective exclusion of dependencies and unused features. |
| 3p2 | AUD:recheck | Reported cache, atlas, and buffer figures are not specifications; recheck partial Present and wgpu extensions per commit. |
| 3p3 | AUD:recheck | The listed URLs are starting points, not fork HEAD facts. |
| 3b1 | AUD:recheck | Design documents: images, content visibility, video. |
| 3b2 | AUD:recheck | Source files: image store, wgpu renderer, glyph cache. |
| 3b3 | AUD:recheck | Source files: UI tree, reactive, canvas. |
| 3p4 | AUD:recheck | Absence in an earlier limited audit is not proof; recheck image atlas, virtual grids, separate budgets, and revision management. |

### 8.5 Source §4: rendering engine

| Items | Destination | Routing note |
|---|---|---|
| 4.1c1 | R1:L1-C01 | Existing earliest-stage invalidation candidate; verify structural, compositing, and text classes are needed. |
| 4.1c2 | R2:I-01 | Arbitrary rectangular invalidation from external data and Custom Canvas, beyond signal writes. |
| 4.1c3 | R2:I-01 | Previous and new bounds; movement, deletion, clipping, shadow, translucency, and scaling effects. |
| 4.1c4, 4.1c5 | R2:I-02 | Rectangle, merged, row, tile, viewport, or full-redraw strategies; area, overlap, draw calls, transfers, backend cost, measured thresholds. |
| 4.1c6 | R2:I-02; R1:L3-C07 | No damage means no new rendering; OS repaint requests stay a separate path, with the pacing candidate as the closest existing evidence. |
| 4.1c7 | R2:I-03 | Display list and render layer reuse, batch composition, partial resource updates. |
| 4.1c8 | R2:I-01 | Occlusion and viewport culling, nested scissor, Z-order, opaque versus translucent content. |
| 4.1c9 | R2:I-02 | Scroll blitting and newly exposed pixels, with redraw fallback when reuse is invalid. |
| 4.1c10 | R2:I-04; R1:L2-C05 | Custom Canvas damage reaches the parent compositor and OS Present; full update when unsupported. |
| 4.1p1 | R2:I-01; R2:I-02 | Natural damage units, glyph and combining-character bounds, and the warning that the smallest rectangle is not always fastest. |
| 4.2c1 | R2:I-05 | Share context, device, and queue; prohibit resource sharing across incompatible devices. |
| 4.2c2 | R2:I-30 | GPU Canvas, shaders, viewport, and render-pass control are optional features, not Core cost. |
| 4.2c3 | R2:I-06 | Preserve target contents, partial buffer updates, staging reuse. |
| 4.2c4 | R1:L2-C04; R1:L2-C06 | Instanced drawing and batching in the existing candidate; pipeline reuse and transfer reduction in the pipeline-cache candidate. |
| 4.2c5 | R2:I-06 | Adaptive GPU buffer growth and shrinkage, completion-safe reclamation, device-loss reconstruction. |
| 4.2c6 | R1:L1-C11 | Layer retention must pass the existing budget and eviction candidate; §23.1 repeats the exclusion. |
| 4.2c7 | R2:I-05 | Renderer replaceability through internal contracts first; general Render IR only after necessity and stability. |

### 8.6 Source §5: memory and allocation

| Items | Destination | Routing note |
|---|---|---|
| 5p1 | R2:I-09 | Lifetime-matched allocation, not one fast allocator; no global allocator imposed on consumers. |
| 5t1r1 | R2:I-09; R2:I-46 | Compact slot map, slab, and generational IDs; typed handle candidate carries stale-access rejection. |
| 5t1r2 | R2:I-09; R1:L8-C01 | Type-specific signal and event storage; storage split remains the existing layout candidate. |
| 5t1r3 | R2:I-09 | Frame arena or bump allocation, including Drop values and asynchronous GPU lifetimes. |
| 5t1r4 | R2:I-09 | Layout and render-preparation scratch buffers; monitor retained peak capacity. |
| 5t1r5 | R2:I-09 | SmallVec, ArrayVec, ring buffer; measure inline-capacity growth. |
| 5t1r6 | R2:I-09; R2:I-03 | Contiguous reusable drawing-command buffers, with borrowing periods and ownership. |
| 5t1r7 | R2:I-09; R1:L2-C01 | Budgeted GPU, image, and font pools; fences, pinning, and sharing. |
| 5t1r8 | R2:I-10 | System allocator against mimalloc and similar, per OS and real workload. |
| 5.1c1 | R2:I-07 | Separate CPU, GPU, and cache usage, capacity, peaks, allocations, and reclamations. |
| 5.1c2 | R2:I-09 | Lazy allocation, on-demand initialization, and pooling. |
| 5.1c3 | R5:keep/zero-hot-path-allocation | Existing principle already states the steady-state hot-path guarantee. |
| 5.1c4 | R2:I-07 | Soft and hard budget meaning, unreclaimable in-use resources, fallback, and explicit errors. |
| 5.1c5, 5.1c6 | R2:I-08 | Idle shrink, pressure reclaim, grace periods, hysteresis, and regeneration cost. |
| 5.1c7 | R2:I-07 | Budget and statistics APIs, explicitly not process RSS, OS memory, or driver memory. |
| 5.1c8 | R2:I-09 | try_reserve and recoverable failure; arena reset and pool release do not promise page return. |
| 5.1c9 | R5:keep/explicit-ownership; P5:quality-gates | Document and test unsafe invariants; Miri and Kani already have gate rows. |

### 8.7 Source §6: API design and execution paths

| Items | Destination | Routing note |
|---|---|---|
| 6p1 | R5:keep/controlled-public-api; R2:I-17 | Keep Builder and Signal usability; fast paths are added without importing multipliers from other domains. |
| 6t1r1..6t1r4 | R2:I-17 | High-level, extension, low-level, and private tiers; the tier table becomes the public-API map. |
| 6c1 | R2:I-17 | Zero-copy, borrowed data, and handle APIs with explicit ownership and lifetimes. |
| 6c2 | R2:I-17 | Batch, in-place, and transactional update APIs consolidate notification and validation. |
| 6c3 | R2:I-16 | No-op detection only where the contract says an identical value has no observable effect. |
| 6c4 | R2:I-16 | Paint, composite, text, layout, and structural update classes select the smallest safe path. |
| 6c5 | R2:I-16 | Static classification by types, flags, and compile-time specialization; dynamic decisions stay local. |
| 6c6 | R1:L8-C01; R1:L8-C06 | Hot-path clones, allocations, locks, and indirect calls; storage layout and event dispatch carry the measured work. |
| 6c7 | P4:dispatch | Static versus dynamic dispatch by speed, code size, and maintainability; lock-free only after measurement. |
| 6c8 | R2:I-17 | Capability detection, fallible APIs, thread constraints, cancellation, and error propagation. |
| 6c9 | R2:I-17; R5:keep/controlled-public-api | Public, experimental, and internal categories, SemVer, deprecation; doc(hidden) is not privacy. |
| 6c10 | R2:I-18 | Examples, types, and feature or capability metadata for consumers and tools. |
| 6p2 | P3:layering; R5:keep/minimal-abstraction | No standalone API execution engine; small fast paths stay in their modules. |
| 6.1c1 | R2:I-18; P5:api-drift | Rustdoc and doctest are the source of truth; cargo-public-api and cargo-semver-checks verify changes. |
| 6.1c2 | R2:I-18 | Rustdoc JSON or a narrow generator exports types, defaults, events, features, capabilities, and stability. |
| 6.1c3 | R2:I-18 | Versioned JSON Schema or IR only for public data contracts, with semantics Rust types cannot express. |
| 6.1c4 | R2:I-18; P5:api-drift | CI compares generated artifacts with actual APIs and preserves the public, experimental, and internal boundary. |
| 6.1c5 | R6:NG-16; R2:I-18 | No OpenAPI or Swagger in a Core without HTTP APIs; generator is never a runtime dependency. |

### 8.8 Source §7: cache and hashing strategy

| Items | Destination | Routing note |
|---|---|---|
| 7.1p1 | R5:add/cache-aware | Minimise recomputation and regeneration cost within the budget; compare against not caching. |
| 7.1t1r1 | R2:I-09 | Frame-local data is discarded or reused at frame boundaries; the arena row is in §5. |
| 7.1t1r2 | R1:L8-C02; R2:I-47 | Style, layout, and memo caches keyed by generation and version; revision candidate carries invalidation. |
| 7.1t1r3 | R1:L1-C11 | Display-list and layer caches compare redraw cost against VRAM; existing layer-budget candidate. |
| 7.1t1r4 | R1:L2-C02 | Paged glyph atlas with SLRU or CLOCK retention; existing atlas candidate. |
| 7.1t1r5 | R2:I-25 | Font and shaping caches keyed by font, DPI, text conditions, and shaping inputs. |
| 7.1t1r6 | R2:I-11 | RAM bitmap, SVG, and shared resources compare LRU, TinyLFU, SLRU, and quick_cache. |
| 7.1t1r7 | R2:I-42; R1:L2-C01 | GPU texture and atlas management with visibility, completion, and page-level reclamation. |
| 7.1t1r8 | R2:I-11 | ICC, geometry, and hit-test caches keyed by dependency revisions and regeneration cost. |
| 7.1t1r9 | R1:L8-C02; R2:I-47 | Derived-value memoization must stay semantically correct; audit dependency invalidation and avoid unnecessary reevaluation. |
| 7.1t1r10 | R2:I-12 | Shader and asset persistent cache validates format, version, environment, and corruption. |
| 7.1c1 | R2:I-11 | Adaptive, cost-aware, and scan-resistant caching compared on the fork's workloads. |
| 7.1c2 | R2:I-07; R2:I-11 | Byte size, regeneration time, frequency, recency, pinning, and eviction cost enter capacity policy. |
| 7.1c3 | R2:I-11 | RAM, VRAM, and disk tiering, CPU decode retention, and budget-aware prefetch. |
| 7.1c4 | R2:I-11 | Duplicate images, fonts, and styles; string and style interning with reclamation and input limits. |
| 7.1c5 | R2:I-08 | Hysteresis on growth and shrinkage prevents reclaim-regenerate oscillation. |
| 7.1c6 | R2:I-13 | Zero-allocation lookup, less rehashing and growth, smaller metadata. |
| 7.1c7 | R2:I-12 | Persistent cache location, capacity, expiry, compatibility, atomic update, corruption, and isolation. |
| 7.2t1r1..7.2t1r6 | R2:I-13 | Untrusted input, internal integers, dense IDs, identity hash, XXH3, and BLAKE3 with a format version. |
| 7.2p1 | R2:I-13 | DefaultHasher is not a compatibility spec; AHash is not cryptographic; external input stays threat-assessed. |
| 7.2c1 | R2:I-13 | Full key comparison and consistency checks where hash equality alone could misrender. |
| 7.2c2 | R2:I-14 | GlyphKey includes font, size, DPI, subpixel position, variable-font settings, and decorations. |
| 7.2c3 | R2:I-47 | Versions, generations, and dependencies invalidate caches; hash recomputation alone does not. |
| 7.2c4 | R2:I-13 | No custom hash or uniform HashMap replacement; measure key distributions and operations. |
| 7.3p1 | R1:L8-C03; R2:I-07 | Hit rate, lookup, miss penalty, eviction, invalidation, metadata, resident bytes, churn, and P95/P99; add Benefit per Byte to budget reporting. |
| 7.4p1 | R2:I-11 | RAM caching covers styles, layout, derived values, fonts, SVG, ICC, geometry, display lists, spatial indexes, and accessibility representations. |
| 7.4c1 | R2:I-11 | Frame-local, node-local, shared RAM, GPU, and persistent caches are distinct classes. |
| 7.4c2 | R2:I-11 | Moka synchronous TinyLFU plus LRU, lightweight single-threaded caches, quick_cache, and the existing LRU compared together. |
| 7.4c3 | R2:I-11 | Weighted capacity, single-flight, backpressure, deadlines, priorities, and retry policy. |
| 7.4c4 | R2:I-11 | Moka capacity is best-effort; measure Arc references, heap, metadata, and GPU usage. |
| 7.4c5 | R2:I-07 | Live, cache-owned, pinned, in-flight, allocator-reserved, staging, GPU, and pending-retirement bytes; no double count under UMA. |
| 7.4c6 | R2:I-07 | Independent RAM and GPU budgets reallocated from an overall budget; CPU pixel release after upload decided by resumption cost. |
| 7.4c7 | R2:I-07 | Transient peaks from large images, animation, and parallel decoding are reserved in advance and fail explicitly. |
| 7.4c8 | R2:I-07 | Invalid entries and released pixels excluded from usage; logical capacity reported apart from allocator retention. |
| 7.4c9 | P3:memory-managers | Cache Manager, Allocation Manager, and Resource Manager split, coordinated by pressure and common budgets. |
| 7.4c10 | R2:I-08 | Reclamation, compression, and shrinking overhead measured; no unconditional RAM and GPU copies; compression only with measured benefit. |
| 7.4p2 | R1:L8-C03; R2:I-11 | Equal-byte hit rates, scan survival, P99, regeneration cost, metadata, peak RSS, post-reclaim usage, and responsiveness. |

### 8.9 Source §8: data-oriented design

| Items | Destination | Routing note |
|---|---|---|
| 8c1, 8c2, 8c3, 8c5 | R1:L8-C01 | Hot/cold split, AoS/SoA/AoSoA, contiguous batch data, and cache-miss reduction are one storage candidate. |
| 8c4 | R2:I-52 | SIMD for rectangle intersection, hit testing, color, and coordinates only where measured. |
| 8c6 | R2:I-46 | Generation validity, bit width, overflow, and reference consistency when data moves. |
| 8p1 | R1:L8-C01; R5:keep/locality-first | Locality and software cache hit rate are distinct metrics; no blanket SoA or bit packing. |

### 8.10 Source §9: reactive system

| Items | Destination | Routing note |
|---|---|---|
| 9c1 | AUD:A4a; R1:L1-C14 | Audit existing dependency tracking, memo, and effect semantics before adding mechanisms; introspection candidate helps. |
| 9c2 | R1:L1-C01; R1:L8-C02 | Version-based detection, batching, push/pull, and incremental computation extend the existing invalidation candidates. |
| 9c3 | R1:L1-C01; R2:I-16 | Affected scope only; unchanged derived values skip downstream work, and no-op updates are one case. |
| 9c4 | R2:I-15 | Re-register dynamic dependencies, compact the graph, and release subscriptions. |
| 9c5 | R2:I-15; R1:L1-C12 | Suspend unobserved derivations, never side-effecting effects; attach/detach pause already exists as a candidate. |
| 9c6 | R1:L1-C03; R1:L1-C05 | Glitch freedom, ordering, reentrancy, cycles, destruction, and reads during batches; error diagnosis and one-way flow carry it. |

### 8.11 Source §10: layout, spatial operations, and input

| Items | Destination | Routing note |
|---|---|---|
| 10.1c1 | R1:L8-C02; R1:L4-C04; R1:L1-C02 | Dirty tracking, measure/paint split, layout boundary, and constraint/result caches already have invalidation and boundary candidates. |
| 10.1c2 | R2:I-19 | Fixed-size and static-subtree fast paths with correct propagation to dependent parents and siblings. |
| 10.1c3 | R2:I-45; R1:L1-C07; R1:L4-C09 | Virtual list, grid, masonry, table, and tree; virtualization engine is the shared row for the existing candidates. |
| 10.1c4 | R2:I-20; R5:keep/physical-pixel-precision | Logical, physical, world, local, and screen spaces; fractional scaling, pixel rounding, DPI, and IME. |
| 10.2c1, 10.2c2 | R2:I-20 | Transform containers, affine transforms, pan/zoom, inverse hit testing, and one transform/clip/Z-order source for render and input. |
| 10.2c3 | R2:I-20; R2:I-01 | Nested scissor, dynamic Z, layers, and out-of-view culling; damage candidate owns the renderer-side semantics. |
| 10.2c4 | R2:I-20 | Degenerate transforms, singular matrices, negative scales, boundary values, and rounding tests. |
| 10.3c1 | R2:I-21; R1:L1-C13; R1:L6-C03 | Pointer capture, focus traversal, propagation, gestures; existing state-machine and focus candidates carry parts. |
| 10.3c2 | R2:I-21; R1:L7-C01 | Keys, repeat, long press, drag threshold, click, wheel, touch, and trackpad. |
| 10.3c3 | R2:I-22 | Spatial index and incremental hit testing compared by node count and update frequency. |
| 10.3c4 | R2:I-21 | Event queue reuse and coalescing without losing key, IME, pointer, or capture transitions. |
| 10.3c5 | R2:I-21; R1:L8-C04 | Input-to-present latency, focus loss, window destruction, and capture release; latency budget stays in the metric candidate. |

### 8.12 Source §11: scheduler, dynamic FPS, and lifecycle

| Items | Destination | Routing note |
|---|---|---|
| 11c1 | R1:L3-C07; R5:keep/zero-idle-rendering | Event-driven wait, redraw only on request, deadline wakeups; existing pacing candidate already keeps idle-free frames. |
| 11c2 | R2:I-23; R1:L3-C06 | Idle, interaction, animation, inactive, minimized, and hidden pacing cases; platform render-ahead candidate covers paths. |
| 11c3 | R1:L3-C02; R1:L3-C01 | Refresh rate, VSync, VRR, backend capability, target presentation time, and panel refresh versus rendered FPS. |
| 11c4, 11c5 | R2:I-24 | Deadlines, frame budgets, backpressure, cancellation, adaptive parallelism, input and IME priority, and starvation. |
| 11c6, 11c7, 11c8 | R2:I-23 | Mount through unmount lifetimes, hidden-window rendering stop and GPU reclaim, and provider visibility and load notifications. |
| 11c9 | R1:L7-C02; R1:L7-C04; R1:L3-C04 | Spring and motion as optional features; existing motion and fixed-step candidates carry time-dependent verification. |

### 8.13 Source §12: text, typography, and glyph atlas

| Items | Destination | Routing note |
|---|---|---|
| 12c1 | R2:I-25; R1:L5-C06 | Font enumeration, fallback, lazy loading, shaping cache, and measurement/layout reuse. |
| 12c2 | R1:L5-C01 | ASCII and monospace fast paths only where shaping, widths, ligatures, and semantics survive; text conformance candidate is the oracle. |
| 12c3, 12c4 | R2:I-26 | Share the atlas across windows on one device, with page capacity, maximum size, reclamation, and repacking that does not break live rendering. |
| 12c5 | R2:I-26 | R8 coverage against RGBA8 for color emoji; verify shaders, color representation, and quality. |
| 12c6 | R1:L5-C01; R1:L5-C02; R1:L5-C03; R1:L5-C05; R1:L5-C09 | Unicode, grapheme clusters, BiDi, full width, fallback, variable fonts, and color emoji are split across the existing conformance candidates. |
| 12c7 | R1:L5-C07; R2:I-29 | IME composition, selection, caret, editing, clipboard, and accessibility; IME and semantic-bridge candidates carry them. |
| 12c8 | R1:L5-C10 | Keep Parley, Swash, and similar libraries; no general-purpose shaping from scratch. |

### 8.14 Source §13: platforms and accessibility

| Items | Destination | Routing note |
|---|---|---|
| 13t1r1..13t1r4 | R2:I-27 | Windows DXGI Present1 and DirectComposition; macOS Metal, IOSurface, Retina, memory pressure; Wayland DMA-BUF, damage_buffer, frame callback, fractional scaling; X11 DRI3/Present and fallback. |
| 13t1r5 | R2:I-28; R2:I-27; R2:I-36 | Multi-window, embedding, multi-monitor, clipboard, drag and drop, color output, and power states. |
| 13p1 | R2:I-27 | Every listed capability is verified, exposed as a capability, and paired with a correct fallback. |
| 13c1 | R2:I-29 | AccessKit infrastructure and a window-local semantic tree. |
| 13c2 | R1:L6-C02 | ARIA APG as the reference for headless interaction, mapped to native accessibility contracts. |
| 13c3 | R1:L6-C02; R1:L6-C04; R1:L6-C06; R2:I-29 | Roles, names, states, keyboard, focus, screen readers, high contrast, reduced motion, event targets, and visible focus. |
| 13c4 | R2:I-29; R5:add/accessibility-default | Accessibility on by default in standard desktop configurations; explicit exclusion states its requirements and limits. |

### 8.15 Source §14: modularity and build-time optimization

| Items | Destination | Routing note |
|---|---|---|
| 14c1 | R2:I-30; R6:NG-15 | Optional widgets, motion, SVG, PDF, images, external frames, and advanced color as features or crates; no audio or media decoding in the Core. |
| 14c2 | R2:I-30; P5:feature-matrix | Minimal, desktop, GPU-canvas, high-fidelity, image, and external-surface configurations; target cfg separates OS dependencies. |
| 14c3 | R2:I-30; R1:L8-C05 | Unused features add no allocation, initialization, threads, or dependencies; Cargo additive unification is accounted for. |
| 14c4, 14c5 | R2:I-31 | AOT UI, static style and token resolution, preconstructed subtrees, asset preprocessing, shader precompilation, LTO, PGO, dead-code elimination, and code-size analysis. |
| 14c6 | R2:I-30 | Build-time dependencies stay out of runtime and consumer builds; no JS or CSS parser burden. |
| 14c7 | R2:I-30 | Feature exclusion and lazy initialization are distinct guarantees, each with its own test. |

### 8.16 Source §15: headless UI, design kits, and general-purpose UI compilers

| Items | Destination | Routing note |
|---|---|---|
| 15.1p1, 15.1c1..15.1c5, 15.1p2 | R2:I-32; R5:keep/native-first | Appearance and behavior separate; five checklist groups covering controls, navigation, overlays, selection and optional components such as tables; native state machines, focus, keyboard, events, and accessibility; kit differences through adapters, not semantic unification. |
| 15.2c1 | R2:I-33 | Styles and tokens, primitives, states and events, accessibility, and motion compose through public APIs. |
| 15.2c2 | R2:I-18 | Machine-readable API specifications and minimal structured data let generated code use ordinary Rust APIs. |
| 15.2c3 | R2:I-33; R6:NG-13; R6:NG-14 | Unsupported styles and capabilities are diagnosed; no Web DOM, browser JS runtime, arbitrary compiler, or specific kit is required. |

### 8.17 Source §16: responsibility boundaries

| Items | Destination | Routing note |
|---|---|---|
| 16t1r1 | R5:add/responsibility-first; R6:NG-01 | UI keeps widgets, input, state, layout, virtualization, and accessibility; business logic and application models stay out. |
| 16t1r2 | R5:add/responsibility-first; R6:NG-02 | Graphics renders images, vectors, external frames, compositing, transforms, color, and GPU resources; editing and media libraries stay out. |
| 16t1r3 | R5:add/responsibility-first; R6:NG-03 | Image I/O loads and decodes for display as an optional extension; persistent thumbnails, encoding, conversion, and archive work stay out. |
| 16t1r4 | R5:add/responsibility-first; R6:NG-04 | Timed frames expose surfaces, deadlines, timestamps, and feedback; demux, playback engines, clocks, and A/V policy stay out. |
| 16t1r5 | R5:add/responsibility-first; R6:NG-05 | Audio is visualization of supplied data plus time synchronization; decoding, playback, mixing, DSP, and device management stay out. |
| 16t1r6 | R5:add/responsibility-first; R6:NG-06 | Data and cache cover regenerable UI and rendering resources; application persistence, databases, storage, and network sync stay out. |
| 16t1r7 | R5:add/responsibility-first; R6:NG-07 | Integration covers providers, capabilities, extension APIs, and machine-readable specs; applications and other projects' compilers stay out. |
| 16p1 | ADR:external-media-adapters; R6:NG-15 | Keep existing video and FFmpeg adapters outside the Core; no decoder development or playback-engine expansion, and no removal by library name. |

### 8.18 Source §17: graphics fidelity and GPU interoperability

| Items | Destination | Routing note |
|---|---|---|
| 17.1c1 | R2:I-34 | Represent owned and borrowed CPU buffers, GPU textures, multi-plane surfaces, and tile providers with full format, color, lifetime, and device descriptors. |
| 17.1c2 | R2:I-34 | Prefer no-copy paths, fall back to safe copy or conversion, and measure readback, upload, and internal GPU copies separately. |
| 17.1c3 | R2:I-34; R2:I-49 | Context, queue, and device compatibility; external-memory retain/release; fences; submission completion; device loss; no surface return before completion. |
| 17.1c4 | R2:I-34; P4:external-surfaces | D3D11/12 shared surfaces, IOSurface/Metal, DMA-BUF/Vulkan; verify wgpu and native support, and keep decoder calls out of the Core. |
| 17.1c5 | R2:I-34; R2:I-36 | GPU conversion and compositing of NV12 and P010 while preserving the format, with a correct software or upload fallback. |
| 17.1c6 | R2:I-35; R2:I-44 | External frame updates invalidate only affected regions without rerunning layout; visibility, deadline, and acceptance are general contracts. |
| 17.2t1r1..17.2t1r5 | R2:I-36 | Input color metadata, internal representation, conversion, output, and change responses; one contract for all five rows. |
| 17.2c1 | R2:I-36 | No double transform, no silent misrepresentation of unsupported profiles or HDR, and high-precision intermediates only where needed. |
| 17.2c2 | R2:I-37 | Start with moxcms; compare ICC accuracy and memory with qcms or Little CMS without adding all of them. |
| 17.2c3 | R2:I-36; P4:platform-capabilities | Detect DXGI Advanced Color, Metal EDR, and Wayland color management on hardware; verify mixed HDR/SDR, luminance, alpha, and quantization. |
| 17.3c1, 17.3c2 | R2:I-38 | Pixel alignment, filter choice, EWA, anisotropic filtering, anti-ringing, linear-light and alpha handling, boundary bleeding, aliasing, tiles, aspect, EXIF, and fractional DPI. |
| 17.3c3 | R2:I-38 | Interactive, balanced, high-quality, reference, and power-saving policies; deadlines and fixed settings; color and orientation never compromised. |
| 17.3c4, 17.3c5 | R2:I-39 | CPU versus GPU by measured transfers, allocation, surfaces, size, quality, and power; no GPU readback for resize; fast_image_resize comparison with color and depth handled separately. |
| 17.4c1, 17.4c2 | R2:I-40 | Image and resvg configuration audit; buffer borrow or ownership transfer; display size, metadata, priority, cancellation, coalescing; scaled decode, reusable buffers, no unnecessary RGBA expansion, color depth, JPEG DCT limits. |
| 17.4c3 | R2:I-41 | zune-image, individual codecs, image-webp, and QOI compared with the existing image path on identical inputs. |
| 17.4c4 | R6:NG-16; R6:NG-03; ADR:external-media-adapters | OxideAV excluded; encoding, export, conversion, and persistent thumbnails out; FFmpeg stays optional and unlinked where unused. |
| 17.4c5 | R2:I-41 | SVG parsing and rasterization cached separately by DPI, requested size, theme, color space, and fonts; GPU vector path compared if needed. |
| 17.4c6 | R2:I-40 | Untrusted image input limits and validates dimensions, pixels, frames, decoded size, concurrency, deadlines, and integer overflow. |
| 17.5t1r1 | R2:I-26 | Glyphs extend the existing atlas with R8/RGBA8 and per-page budgets. |
| 17.5t1r2..17.5t1r5 | R2:I-42 | Small-image atlas, identical-size arrays, standalone large textures, and tiled or virtual textures with bounded residency. |
| 17.5t1r6 | R2:I-34; R2:I-44 | External frames use Surface contracts, a bounded pool, and return after completion notification. |
| 17.5c1, 17.5c2, 17.5c3 | R2:I-42 | Workload-based texture versus atlas versus array choice; etagere/guillotiere comparison; page capacity, fragmentation, generational region IDs, gutters, mip bleeding, UVs, relocation; repack after completion; batching and bindless as optional. |
| 17.5c4, 17.5c5, 17.5c6 | R2:I-43 | Texture and staging pools, async upload, partial update, GPU mip and format conversion; viewport, level of detail, tiles, prefetch, duplicate and cancel handling; GPU compression only where accurate. |
| 17.6c1 | R2:I-44; R2:I-24 | External frame source, monotonic clock, timestamp and deadline, completion feedback with measured versus estimated, backpressure, visibility, and cancellation. |
| 17.6c2 | R2:I-44; R2:I-35 | Ordinary UI and external frame updates stay separate; multiple frequencies coordinate with VSync, VRR, and identical-content suppression. |
| 17.6c3 | R2:I-44; R5:add/responsibility-first | Slow providers and queue overflow have explicit policies; the renderer owns no playback or audio clock; hidden rendering and provider notification are separate. |
| 17.6c4 | R2:I-44 | Synthetic frames verify order, latency, queue limits, time discontinuities, cancellation, GPU release, and color conversion without a provider. |

### 8.19 Source §18: virtualization engine

| Items | Destination | Routing note |
|---|---|---|
| 18p1, 18c1..18c7 | R2:I-45; R1:L8-C07; R1:L4-C05; R6:NG-06 | One engine row: content-visibility and true virtualization as complements; fixed then variable list, grid, masonry, table, and tree; provider, key, and measure contracts; range lookup with prefix sums or Fenwick trees and masonry column assignment, height estimation and repositioning; materialization near visible plus overscan; stable identity and slot recycling with subscription, input and async request rebinding; overscan, anchoring, jump, mutations, focus, accessibility; resource requests, cancellation, and reclamation, with external retrieval and paging outside framework scope; 10k/100k/1M measurement. |

### 8.20 Source §19: generation and lifetime architecture

| Items | Destination | Routing note |
|---|---|---|
| 19p1 | R2:I-46; R6:NG-16 | Generation management is not one mechanism; keep SlotMap, dirty flags, canvas version, and RAII; no generational GC and no global counter. |
| 19t1r1 | R2:I-46 | Handle generation for reused slots across UI, signals, textures, layers, and tasks. |
| 19t1r2 | R2:I-47 | Revision covers content and dependency conditions: style, layout, text, paint, transform, color, source. |
| 19t1r3 | R2:I-48 | Request generation covers image loads, async computation, and widget rebinding. |
| 19t1r4 | R2:I-09 | Frame epoch bounds CPU working areas and snapshots; the arena row carries the mechanism. |
| 19t1r5 | R2:I-49 | GPU submission and device generation cover completion, pooling, and atlas retirement. |
| 19t1r6 | R2:I-11 | Cache aging stays purpose-specific and does not duplicate TinyLFU or cache-policy work. |
| 19.1c1, 19.1c2 | R2:I-46 | Type- and owner-specific handles with slot index plus generation; misuse, wraparound, ABA, reuse, destruction, and invalid-handle errors; retain SlotMap and RAII where sufficient. |
| 19.1c3, 19.1c4 | R2:I-47 | Dirty flag versus revision; retain revisions for content, constraints, fonts, DPI, theme, transforms, and device; verify identical values, batches, parent-child dependencies, cycles, ordering, and missed notifications without blanket atomic fields. |
| 19.2c1 | R2:I-48 | Dependency conditions and revisions in keys; logical invalidation separate from physical reclamation; bulk invalidation still reclaims within budget. |
| 19.2c2 | R2:I-48 | Async requests carry target handle, source revision, request token, capability, and device generation; compare on completion. |
| 19.2c3 | R2:I-48 | Stale results never reach the UI or GPU; shared-cache admission is decided independently; cancellation races stay correct. |
| 19.2c4 | R2:I-48 | Pinned, in-flight, retired, and reclaimable states; promotion and demotion only where a specialized cache benefits; no duplicate Moka policy. |
| 19.3c1 | R2:I-09 | Frame or task arena, node slab, and buffer pool by lifetime; Rust Drop and escaping references handled safely. |
| 19.3c2, 19.3c3 | R2:I-49 | GPU reuse and destruction follow submission completion, fences, and ownership, not CPU frame numbers; retirement queue bounded with backpressure; generations update on device loss, window destruction, surface release, and atlas reuse. |
| 19.3c4, 19.3c5 | R2:I-50 | Epoch reclamation only where concurrency requires it; Kani, Miri, property tests, Loom, or state-machine models for handles, wraparound, reversed completion, and release, plus hardware for GPU execution. |

### 8.21 Source §20: performance and correctness verification infrastructure

| Items | Destination | Routing note |
|---|---|---|
| 20.1t1r1, 20.1t1r2, 20.1t1r9, 20.1t1r10, 20.1t1r11 | R2:I-51 | Startup, CPU, power, distribution, and long-running metrics; one schema with per-OS definitions and measurement conditions. |
| 20.1t1r3 | R2:I-51; R1:L8-C03 | Resident, peak, live heap, retained capacity, allocation counts, fragmentation; cache budget candidate owns attribution. |
| 20.1t1r4 | R2:I-51; R1:L3-C01 | GPU time, draw calls, transfers, Present, utilization; frame statistics candidate owns the timing split. |
| 20.1t1r5 | R2:I-51; R1:L2-C01 | Estimated and measured VRAM per resource, peaks, and post-reclaim capacity. |
| 20.1t1r6 | R1:L3-C01; R1:L3-C05; R1:L2-C11 | Input-to-present, frame-time tails, deadline misses, and input waiting; latency and presentation traces exist as candidates. |
| 20.1t1r7 | R1:L8-C02; R2:I-51; R1:L4-C02 | Dirty area, rectangle count, layout recomputation, signal reevaluation, and batch counts. |
| 20.1t1r8 | R1:L8-C03; R2:I-51 | Hits, misses, eviction and regeneration time, metadata, and Benefit per Byte. |
| 20.1t1r12 | R1:L2-C08; R1:L2-C13; R2:I-51 | Pixel diff, PSNR/SSIM, ΔE2000, HDR luminance and color difference, alpha and coordinate accuracy; reference renderer and gamma pin candidates. |
| 20.1t1r13 | R2:I-51; R1:L3-C01; R1:L2-C15 | First image or frame latency, upload bytes and copies, presentation lateness, drop, queue depth, GPU wait. |
| 20.1t1r14 | R2:I-45; R2:I-51 | Materialized nodes and signals, overscan, lookup cost, reuse count, scroll P99, atlas occupancy. |
| 20.1t1r15 | R2:I-48; R2:I-49; R2:I-51 | Stale-result rejection, invalid handles, retirement queue, pinned and retired bytes, revision overhead. |
| 20.1p1 | R2:I-51 | RSS, working set, and private bytes differ by OS; VRAM is estimated or measured, never conflated. |
| 20.2p1 | R6:perf-contracts | Contracts are examples until target operation, warm-up, cache state, device, external factors, and exceptions are defined. |
| PC-01 | R1:L3-C07 | No unnecessary render or periodic wakeup while idle; caret and scheduled events distinguished. |
| PC-02 | R1:L1-C01 | A simple color change does not rerun layout; earliest-stage invalidation candidate. |
| PC-03 | R2:I-16 | Identical value with no side effects produces no update; no-op detection. |
| PC-04 | R5:keep/zero-hot-path-allocation | Zero additional heap allocations on named warmed-up hot paths. |
| PC-05 | R1:L1-C01; R1:L1-C02 | Localized updates do not recompute unrelated UI; stage and layout cut-off candidates. |
| PC-06 | R2:I-01; R1:L8-C08 | Partial rendering matches reference full rendering; damage model and replay oracle. |
| PC-07 | R2:I-07 | Unused over-budget resources are reclaimable and resume correctly. |
| PC-08 | R2:I-23 | Hidden UI stops rendering and retains no unnecessary GPU targets. |
| PC-09 | R2:I-30; R1:L8-C05 | Unused optional features are not linked or initialized in minimal configurations. |
| PC-10 | R2:I-21 | No loss of key, IME, pointer, or other important events under coalescing. |
| PC-11 | R2:I-13; R2:I-48 | Invalidation and hash collisions cannot select incorrect resources; keys and revisions. |
| PC-12 | R5:keep/benchmark-driven-development; R1:L8-C04 | Upstream updates and new features do not regress beyond recorded bounds. |
| PC-13 | R2:I-46; P4:model-checking | Stale handles cannot access reused slots across deletion, reuse, wraparound, and owner mismatch. |
| PC-14 | R2:I-48; R1:L8-C08 | Async results reach the UI only for the current request and dependency revisions. |
| PC-15 | R2:I-49; P4:model-checking | GPU regions still in use are never reallocated or returned. |
| PC-16 | R2:I-45 | Materialized counts approach visible range plus bounded overscan at 10k–1M items. |
| PC-17 | R2:I-36; R2:I-38; P5:fidelity-oracles | Fixed-quality image rendering meets color, coordinate, alpha, and sampling error bounds. |
| PC-18 | R2:I-34 | Compatible external surfaces avoid unnecessary CPU readback or re-upload. |
| PC-19 | R2:I-07 | Over-budget work is restricted and reclaimable RAM or VRAM is reclaimed with states distinguished. |
| PC-20 | R2:I-44; R1:L3-C02 | Check presentation, drops and queue length with synthetic frames, a virtual clock, presentation feedback and hardware measurements. |
| PC-21 | R2:I-42 | Atlas, tiled, and standalone textures match reference rendering and reuse correctly. |
| PC-22 | R2:I-18; R2:I-30; P5:api-drift; P5:feature-matrix | Machine-readable specs match public APIs and features; optional extensions remain excludable. |
| 20.2p2 | R6:perf-contracts; R5:add/correctness-first | No unconditional memory-growth, allocation-free, or whole-process RAM guarantee. |
| W01 | R1:L3-C07 | Minimal app cold startup and idle. |
| W02 | R1:L1-C01; R1:L8-C01 | Single element update or hover in a large UI. |
| W03 | R2:I-45; R2:I-11; R2:I-43 | Tens of thousands of virtualized image items scrolled back and forth; image cache, prefetch, VRAM, and P99. |
| W04 | R1:L5-C01; R2:I-26; R1:L5-C07 | ASCII, Japanese, emoji, and BiDi editing. |
| W05 | R2:I-04; R2:I-16; R1:L3-C01 | Synthetic cell canvas with cell, row, and bulk text updates. |
| W06 | R2:I-23; R2:I-49 | Tab switch, hide, and destroy with GPU reclaim and resume. |
| W07 | R1:L3-C03; R2:I-27 | Resize, DPI change, and multiple windows; full updates, layout, and OS-specific paths. |
| W08 | R2:I-24; R1:L3-C01 | Input and animation during background loading. |
| W09 | R2:I-07; R2:I-08 | Idle after large allocations, memory pressure, long run; reclaim and regeneration cost. |
| W10 | R2:I-02; R2:I-01 | High change rate, many small rectangles, full-screen change. |
| W11 | R2:I-13; R2:I-11 | Hash collisions and large cache scans. |
| W12 | R2:I-49; R2:I-46 | Device loss, resume, and abnormal input. |
| W13 | R2:I-43; R2:I-38 | Large and huge synthetic images with pan, zoom, and level-of-detail switches; tiles, sampling, peaks, boundaries. |
| W14 | R2:I-36; R2:I-47 | sRGB, P3, ICC, HDR, transparency, and mixed DPI; output changes and invalidation. |
| W15 | R2:I-44 | Synthetic 1080p, 4K, and 8K timestamped frames. |
| W16 | R2:I-45 | Fast scrolling, jumps, and reordering in fixed and variable grid or masonry. |
| W17 | R2:I-11; R1:L8-C03 | Hot set plus large one-time loads and repeated reclaim. |
| W18 | R2:I-42; R2:I-49 | Atlas fragmentation, repacking, and reuse during GPU delays. |
| W19 | R2:I-47; R2:I-48; R2:I-49 | Theme, DPI, source, and device changes with delayed tasks; invalidation scope, stale rejection, reclamation. |
| W20 | R2:I-30; R1:L8-C05 | Minimal, image, external-surface, and high-fidelity configurations; exclusion, startup, dependencies, binary, idle. |
| 20.3p1 | R2:I-51; R6:workloads | Record hardware, OS, driver, build, features, seed, size, DPI, cache state, repetitions, warm-up, variance, and instrumentation cost. |
| 20.4t1r1 | P5:quality-gates; AUD:A6 | Unit, integration, property, headless snapshots; kittest applicability. |
| 20.4t1r2 | P5:quality-gates; R1:L3-C04 | VirtualClock, fixed seeds, input replay, and allocation guards. |
| 20.4t1r3 | P5:quality-gates; P4:benchmark; R1:L2-C07 | Criterion or Divan, Gungraun where supported, and OS or GPU profilers. |
| 20.4t1r4 | P5:quality-gates | dhat, stats_alloc, and custom allocation counters; the matrix already holds the decision row. |
| 20.4t1r5 | P5:quality-gates; R1:L8-C05 | cargo-bloat, cargo-llvm-lines, and machine-code inspection. |
| 20.4t1r6 | R2:I-18; P5:api-drift | cargo-semver-checks, cargo-public-api, trybuild, Rustdoc and doctest, generated spec diffs. |
| 20.4t1r7 | R2:I-30; P5:feature-matrix | cargo-hack and builds of minimal, individual, and representative feature sets. |
| 20.4t1r8 | P5:quality-gates; P4:model-checking | Miri, Kani, sanitizers, property tests, and TLA+ models where needed. |
| 20.4t1r9 | P5:quality-gates | cargo-mutants and cargo-llvm-cov. |
| 20.4t1r10 | P5:quality-gates; R1:L8-C05 | cargo-shear, licence, advisory, and vulnerability checks. |
| 20.4t1r11 | P5:quality-gates | actionlint, zizmor, pinact, typos, taplo, and existing Rust infrastructure. |
| 20.4t1r12 | P5:quality-gates; R2:I-27 | Actual hardware and supported GPUs on Windows, macOS, Linux Wayland and X11. |
| 20.4t1r13 | P5:fidelity-oracles; R1:L2-C08 | Reference CPU renderer, ICC, alpha, and HDR patterns, color difference and pixel diff, capability matrix. |
| 20.4t1r14 | P4:model-checking; R2:I-50 | Kani, Miri, property tests, Loom, synthetic GPU submission models, hardware reclamation tests. |
| 20.4t1r15 | R2:I-40; P5:quality-gates | Malformed input fixtures, fuzzing, and boundary checks for dimensions, budgets, and cancellation. |
| 20.4p1 | P5:quality-gates; R5:add/correctness-first | Verify versions, OSes, and applicability; Kani, Miri, and TLA+ alone do not prove the GUI. |
| 20.5b1, 20.5b2 | P5:quality-gates | mise and hk remain the entry point; fast checks in hooks, GPU, long, and statistical runs in dedicated jobs. |
| 20.5b3 | R1:L8-C04; P5:perf-gates | Set baselines and noise margins first; the earlier +3–5% and +5% proposals are starting points, not thresholds. |
| 20.5b4 | R5:add/correctness-first; ADR:performance-tradeoffs | No correctness, accessibility, or API break for performance; record intentional trade-offs as ADRs. |

### 8.22 Source §21: development roadmap and parallel tracks

| Items | Destination | Routing note |
|---|---|---|
| 21p1 | ROADMAP:blueprint | Blueprint phases 0–7 are reconciled with the fork roadmap and existing issues; the roadmap section already carries the mapping. |
| 21.1t1r1..21.1t1r8 | ROADMAP:blueprint | Audit, runtime and GPU, renderer, spatial and input, motion, headless UI, design system and API, performance and stabilization. |
| 21.2t1r1..21.2t1r10 | ROADMAP:blueprint | Tracks A–J and their start conditions; cross-track dependencies are recorded in R2 rows, not duplicated. |
| 21.2.1p1 | ROADMAP:blueprint | Logical dependency sequence, parallel independent work, color contracts not retrofitted, no forced reimplementation. |
| 21.2.1t1r1..21.2.1t1r7 | ROADMAP:blueprint | Stages F0–F6: audit, identity, budgets and surfaces, color and sampling, visible ranges, tiles and retirement, comparison and tuning. |
| 21.3t1r1c1..21.3t1r1c3 | P5:delivery-order | Design now, implement alongside features, refine after measurement; the three columns are one delivery rule. |
| 21.3p1 | P5:delivery-order | Design and instrumentation first, shared foundations with features, measurement-dependent optimization later. |
| 21.3p2 | P5:delivery-order; ROADMAP:blueprint | Fix measured bottlenecks during feature work; define module ownership so parallel agents do not collide. |
| DoD1..DoD7 | R6:change-workflow; P5:change-checklist | Upstream and duplicate review, contracts and failure behavior, workloads and baselines, minimal implementation, measurement, regression tests and docs, PR conditions and risks. |

### 8.23 Source §22: soft fork and upstream synchronization strategy

| Items | Destination | Routing note |
|---|---|---|
| 22b1 | P3:upstream-sync; ADR-0002 | AntiWebUI is primary upstream; Masonry and Xilem are secondary references with selective ports. |
| 22b2 | P3:upstream-sync; R5:keep/reuse-before-rewrite | Use existing extension points; extract fork-independent functionality into separate crates. |
| 22b3 | R5:keep/reuse-before-rewrite | Fork-specific difference is not a value; custom work must be replaceable. |
| 22b4 | DL:pull-requests-upstream | General-purpose fixes may go upstream; internal API and wgpu-extension differences are managed. |
| 22b5 | ADR:upstream-branches | Adopt or reject upstream/*, sync/antiwebui/*, port/masonry/*, feature/*, and ports.toml. |
| 22b6 | P5:upstream-sync-gates; P3:upstream-sync | Feature, API, safety, and performance gates run on sync; conflicts and regressions block automatic merge. |
| 22b7 | P5:quality-gates; R5:keep/benchmark-driven-development | LTS or stable tools where available; tool updates and environment changes are distinguished from performance changes. |

### 8.24 Source §23: priority audit checklist

| Items | Destination | Routing note |
|---|---|---|
| 23p1 | AUD:recheck | Review in priority order and record implemented, partial, missing, not applicable, or unverified with files, SHAs, results, and issues. |
| 23t1r1 | R1:L8-C04; P5:quality-gates | Instrumentation and quality infrastructure: benchmarks, contracts, baselines. |
| 23t1r2 | R2:I-17; AUD:A1 | API, dependency boundaries, and ownership: ADRs, public API inventory, feature matrix. |
| 23t1r3 | R2:I-07 | Memory and resources: allocation profile, cache budgets, reclamation lifecycle. |
| 23t1r4 | R2:I-01; R2:I-02; R1:L2-C05 | Renderer and damage: full versus partial comparison, OS capability matrix, canvas contract. |
| 23t1r5 | R1:L8-C01; R1:L1-C01 | Data layout, reactivity, and layout: node size, dependency counts, scaling with change volume. |
| 23t1r6 | R2:I-11; R2:I-13; R1:L2-C02 | Cache, hash, and glyph: hit rate, regeneration cost, key audit, memory efficiency. |
| 23t1r7 | R2:I-23; R2:I-24; R2:I-21 | Scheduler, input, and lifecycle: latency, wakeups, hidden rendering and reclamation. |
| 23t1r8 | R1:L5-C01; R1:L6-C02; R2:I-27 | Text, OS, and accessibility: Unicode, IME, coordinates, platform conformance. |
| 23t1r9 | R2:I-30; R2:I-31; R2:I-18 | Modularity, AOT, and machine-readable API: minimal builds, extension APIs, spec consistency. |
| 23t1r10 | R2:I-46; R2:I-47; R2:I-48; R2:I-49 | Generation and lifetime: ID, revision, request, submission contracts, races, wraparound. |
| 23t1r11 | R2:I-34; R2:I-36; R2:I-38 | Graphics fidelity and interop: surface matrix, color references, transfer, deadline, synchronization. |
| 23t1r12 | R2:I-45; R2:I-42; R2:I-07 | Virtualization and texture: materialization, atlas occupancy, RAM/VRAM, scroll P99. |
| X01 | R6:NG-08 | No Zig port without performance evidence. |
| X02 | R6:NG-09 | No custom allocator, hash function, or whole GPU abstraction from scratch. |
| X03 | R6:NG-10 | No uniform cache algorithm or hash function. |
| X04 | R6:NG-11 | No retained texture for every node. |
| X05 | R6:NG-12 | No large generic abstraction before feature exclusion. |
| X06 | R6:NG-13 | No Web runtime, DOM, or arbitrary JavaScript Core objective. |
| X07 | R6:NG-14 | No application, external compiler, or design-kit implementation as completion. |
| X08 | R6:NG-15 | No audio, media, thumbnail, encoding, demux, or playback-engine development. |
| X09 | R6:NG-16 | No OxideAV, unnecessary HTTP/OpenAPI, custom generational GC, or blanket generation metadata. |
| X10 | R6:NG-17 | No decoder or GPU API replacement by name; measure and respect boundaries. |
| X11 | R6:NG-18 | No unmeasured speedup or RAM-reduction specification. |
| X12 | R6:NG-19 | No sacrifice of events, Unicode, accessibility, or memory safety for performance. |

### 8.25 Source §24: reference projects and investigation targets

| Items | Destination | Routing note |
|---|---|---|
| 24p1 | P4:technology-candidates | Every reference is rechecked for version, licence, API, security, and maintainability before adoption. |
| 24t1r1 | ADR-0002 | AntiWebUI as primary upstream and Core source. |
| 24t1r2 | R3:xilem | Xilem and Masonry as retained-UI, invalidation, testing, and accessibility references. |
| 24t1r3 | AUD:A3; P3:gpu-context | wgpu as GPU abstraction; the fork's wgpu changes stay under audit. |
| 24t1r4 | R2:I-10 | bumpalo, allocator-api2, and mimalloc for lifetime allocation and global allocator comparison. |
| 24t1r5 | R2:I-09; R1:L8-C01 | slotmap, smallvec, and arrayvec for compact storage, generations, and temporary data. |
| 24t1r6 | R2:I-13 | rustc-hash, aHash, and hashbrown for internal hashing and table comparison. |
| 24t1r7 | R2:I-13 | xxhash-rust and BLAKE3 for fingerprints and stable content identity. |
| 24t1r8 | R2:I-11; R2:I-42 | quick_cache, moka, and etagere for cache and atlas design. |
| 24t1r9 | R2:I-29; R1:L6-C01 | AccessKit and ARIA APG for accessibility and interaction design. |
| 24t1r10 | R2:I-32 | Radix UI, Base UI, React Aria, and Zag.js for headless UI and state machines. |
| 24t2r1 | R2:I-39; R2:I-41 | fast_image_resize, zune-image, and image for resizing, loading, and format paths. |
| 24t2r2 | R2:I-41 | resvg for SVG rasterization and caches, at the adopted version. |
| 24t2r3 | R2:I-37 | moxcms and Little CMS for ICC conversion and accuracy verification. |
| 24t2r4 | R2:I-36; R2:I-38 | libplacebo as a design and algorithm reference for sampling, color, and HDR. |
| 24t2r5 | R2:I-40; R2:I-43 | libvips as a design reference for demand-driven partial image processing. |
| 24t2r6 | R2:I-42 | guillotiere for image-atlas region allocation and reclamation. |
| 24t2r7 | ADR:external-media-adapters; R6:NG-15 | FFmpeg stays in optional adapters; it is not introduced into the Core. |
| 24p2 | P4:technology-candidates | Additional technology candidates are not mandatory dependencies. |
| 24p3 | P4:technology-candidates; R2:disposition-rule | Reference implementation is not a completion criterion; versions, licences, security, and stability are verified. |

### 8.26 Source §25: final objectives

| Items | Destination | Routing note |
|---|---|---|
| 25b1, 25b2 | R5:add/change-driven | Compute and render only what changes, with correctness preserved. |
| 25b3 | R5:add/allocation-aware | Allocate only what is needed, with appropriate lifetimes. |
| 25b4 | R5:add/cache-aware; R5:keep/bounded-resources | Retain only useful resources within budgets. |
| 25b5 | R5:add/deadline-aware | Execute only work required by input, presentation, and deadlines. |
| 25b6 | R5:keep/pay-for-what-you-use | Exclude unused features from artifacts and runtime processing. |
| 25b7 | R5:keep/benchmark-driven-development | Verify every optimization by correctness checks and measurement. |
| 25b8 | R5:add/fidelity-aware | Preserve color, coordinate, luminance, time, and compositing correctness. |
| 25b9 | R5:add/demand-driven | Materialize only what is visible or needed. |
| 25b10 | R5:keep/explicit-ownership | Retire old generations and in-use GPU resources safely. |
| 25b11 | R5:add/responsibility-first | Keep the Core pure and free of a required consumer. |
| 25p1 | R5:purpose | Fork value is measured by these properties, not by custom code size. |

## 9. Overlap and deduplication

The blueprint does not cite the R1 candidates, and many items restate one. The intake reuses the candidate instead of creating a row:

- **Damage, batching, and layers.** §4.1 and §4.2 reuse L1-C01 (earliest stage), L2-C04 (batch merging), L2-C05 (OS damage), L2-C06 (pipeline cache), L1-C11 (layer budget), and L3-C07 (idle-free pacing). I-01 to I-06 carry only what those do not: the bounds model, strategy selection, display-list reuse, custom-canvas propagation, device ownership, and buffer lifecycle.
- **Memory, cache, layout, lifetime.** §5, §7, §8, and §19 reuse L2-C01/L8-C03 (budgets), L8-C01 (storage), L8-C02 (invalidation), and L1-C11. I-07 to I-16 carry accounting classes, reclaim policy, allocation strategy, cache policy, hashing, and async identity.
- **Reactivity.** §9 reuses L1-C01–L1-C05, L1-C12 and L1-C14. I-15 carries dependency-graph hygiene and suspension; I-16 carries no-op and update classification.
- **Layout and input.** §10 reuses L4-C04, L4-C06, L4-C09, L1-C02, L1-C07, L1-C13, L8-C02, and L8-C06. I-19 to I-24 carry fast paths, coordinate and transform rules, event delivery, spatial indexing, lifecycle, and deadlines.
- **Scheduling and motion.** §11 reuses L3-C01, L3-C02, L3-C04, L3-C06, L3-C07, L7-C02, and L1-C12. I-23 and I-24 carry the lifecycle state model and scheduler policy.
- **Text and accessibility.** §12 and §13 reuse the L5 and L6 candidates by ID. I-25, I-26, and I-29 carry shaping reuse, the shared atlas, and the accessibility default.
- **Verification.** §20 reuses L8-C04, L2-C11, L2-C15, L3-C01, L3-C05, L4-C02, L2-C08, and L2-C13. I-51 carries the metric schema; PC and W rows keep their stable IDs and map to the candidate that owns the check.
- **Scope and process.** §16, §21, §22, §23.1, and §25 route to R5, R6, ADR-0002, the roadmap, and the decision log. They do not create product candidates.

Reuse is not forced. The intake uses 54 of the 78 R1 candidates as a destination. The other 24 are not destinations here: L1-C04, L1-C06, L1-C08, L1-C09, L1-C10, L1-C15, L1-C16, L1-C17; L2-C03, L2-C09, L2-C10, L2-C12, L2-C14; L4-C01, L4-C03, L4-C06, L4-C07, L4-C08, L4-C10; L5-C04, L5-C08, L5-C11; L6-C05; L7-C03. Three of them are dependencies of an I row (L1-C04 for I-15, L2-C09 for I-38, L4-C06 for I-20), and R2 may still cite them where a row's acceptance needs the contract.

Three merges are deliberate and should be checked by R2:

- **I-07** combines per-class accounting and budget semantics, because a budget without a class model cannot be tested; the reclaim policy is separate as I-08.
- **I-34** combines the surface descriptor, ownership, and platform-surface checks, because a descriptor without a completion contract would permit use-after-free.
- **I-45** combines every virtualization item into one engine row. Splitting it before the item-provider contract exists would duplicate acceptance criteria; R2 may split it by list, grid, masonry, and table later.

## 10. Non-normative text

These parts of the source are structural and are not mapped:

- The title metadata block (document status, revision, scope).
- The opening summary paragraph that says the document integrates existing functionality, additions, and optimizations (line 7).
- The table of contents.
- The mermaid architecture diagram and the sentence saying it is logical, not a crate split (`2p1` is mapped as a non-normative item).
- The illustrative Rust API block in §6.
- Section headings, table headers, and table separator rows.

## 11. Open questions for R2 and R4

1. Which `R2:I` rows are true gaps and which are extensions of an existing candidate? The suggested class is a starting point; the audit evidence decides.
2. Are image I/O and external frames in-tree optional features or separate extension crates? §16 and §17.4 state the boundary but not the distribution.
3. Is accessibility default-on a constitution clause, a desktop profile requirement, or both?
4. Which PC contracts become Phase 5 gates, and which stay R6 scenarios until a workload exists?
5. Do the F0–F6 stages need their own gates inside the fork phases, or is the roadmap mapping sufficient? The roadmap already says the fork phase gates govern when the work starts.
6. Is the §20.3 workload list a required benchmark menu or a candidate set? The intake keeps all twenty as proposed scenarios.
7. Should the §16 out-of-scope rows become R6 non-goals verbatim, or only the constitution's responsibility clause?
8. Which platform and HDR capabilities can Phase 4 verify on real hardware, and which remain Unverified?
9. Does the machine-readable API requirement cover internal crates, or public framework crates only?
10. Does the fork adopt a persisted replay oracle for W19 and PC-14, or wait for a concrete reproduction case as the L8 review suggests?

## Appendix A. Prose and bullet inventory

Every prose and bullet item used by the mapping, with its source line. Checkboxes and table rows are not repeated here; they are counted in §2.3 and enumerated by the grammar.

| Item | Source line | Locator |
|---|---:|---|
| 0p1 | 9 | Goal: ordinary APIs; three target platforms; no assumed application. |
| 0p2 | 11 | Pure UI Core; optional image and frame extensions; no media scope. |
| 0b1 | 13 | Requirements are objectives; reuse existing functionality first. |
| 0b2 | 14 | Upstream statements are provisional until audited at a pinned commit. |
| 0b3 | 15 | S, A, and B are priority labels, not implementation mandates. |
| 0b4 | 16 | API names are examples; existence and signatures are not guaranteed. |
| 1p1 | 49 | No hit-rate or FPS target in isolation; trade-offs include resident memory and idle overhead. |
| 2p1 | 73 | The diagram is logical; boxes are not necessarily crates. |
| 2p2 | 85 | Dependencies point to infrastructure; Core excludes extensions and decoders; test providers suffice. |
| 2.1p1 | 89 | Rust stays; adopt Zig ideas in Rust; no C ABI or Zig requirement now. |
| 3p1 | 93 | Re-audit method: specification, implementation, testing, hardware; record SHA and paths. |
| 3p2 | 112 | Earlier cache, atlas, and buffer figures are not specifications. |
| 3p3 | 114 | Listed upstream URLs are starting points, not fork HEAD facts. |
| 3b1 | 116 | Design documents: images, content visibility, video. |
| 3b2 | 117 | Source files: image store, wgpu renderer, glyph cache. |
| 3b3 | 118 | Source files: UI tree, reactive, canvas. |
| 3p4 | 120 | Absence in an earlier limited audit is not proof; recheck before duplicating. |
| 4.1p1 | 137 | Damage units, complex-glyph bounds, and the smallest-rectangle warning. |
| 5p1 | 151 | Lifetime-matched allocation; no global allocator imposed on consumers. |
| 6p1 | 178 | Preserve Builder and Signal compatibility; do not import cross-domain multipliers. |
| 6p2 | 212 | No standalone API execution engine; fast paths stay in modules. |
| 7.1p1 | 226 | Minimise recomputation and regeneration cost within the budget. |
| 7.2p1 | 260 | DefaultHasher is not a compatibility spec; AHash is not cryptographic. |
| 7.3p1 | 269 | Cache metrics and Benefit per Byte on the same workload. |
| 7.4p1 | 273 | RAM caching covers more than images; node state need not enter generic caches. |
| 7.4p2 | 286 | Comparison metrics at equal byte budgets and after scans. |
| 8p1 | 297 | Locality and software cache hit rate are distinct; no blanket SoA. |
| 13p1 | 365 | Platform capabilities are verified, exposed as capabilities, and paired with fallbacks. |
| 15.1p1 | 386 | Separate appearance from behavior; audit extension paths. |
| 15.1p2 | 394 | Native state machines, focus, keyboard, events, and accessibility; adapters for kit differences; no DOM. |
| 16p1 | 414 | Keep video and FFmpeg as adapters; no decoders or playback expansion; no removal by name. |
| 18p1 | 485 | Content-visibility and true virtualization are complementary. |
| 19p1 | 497 | Generation management is not one mechanism; no generational GC or global counter. |
| 20.1p1 | 552 | Per-OS metric meanings; estimated and measured VRAM are distinct. |
| 20.2p1 | 556 | Define operation, warm-up, cache state, device, factors, and exceptions first. |
| 20.2p2 | 583 | No unconditional memory-growth, allocation-free, or whole-process RAM guarantee. |
| 20.3p1 | 610 | Record hardware, OS, driver, build, features, seed, size, DPI, cache state, and noise. |
| 20.4p1 | 632 | Verify tool versions, OSes, and scope; model checking alone is not proof. |
| 20.5b1 | 636 | mise and hk remain the task and hook entry point. |
| 20.5b2 | 637 | Fast checks in hooks; GPU, long, and statistical runs in dedicated jobs. |
| 20.5b3 | 638 | Set baselines and noise margins first; earlier percentages are not thresholds. |
| 20.5b4 | 639 | No correctness, accessibility, or API break for performance; record trade-offs. |
| 21p1 | 643 | Define phases 0–7 and reconcile them with existing issues and status. |
| 21.2.1p1 | 685 | Logical dependencies; independent work may overlap; no retrofitted color contracts. |
| 21.3p1 | 689 | Design and instrumentation first; measurement-dependent optimization later. |
| 21.3p2 | 695 | Fix measured bottlenecks during feature work; define module ownership. |
| 22b1 | 709 | AntiWebUI is primary; Masonry and Xilem are secondary references with selective ports. |
| 22b2 | 710 | Use existing extension points; extract fork-independent code into crates. |
| 22b3 | 711 | Fork-specific difference is not a value; custom work must be replaceable. |
| 22b4 | 712 | General fixes may go upstream; manage internal API and wgpu-extension differences. |
| 22b5 | 713 | Decide the branch and tracking proposals against the repository structure. |
| 22b6 | 714 | Run gates on sync; do not auto-merge conflicts or regressions. |
| 22b7 | 715 | Use LTS or stable tools; separate tool and environment changes from performance changes. |
| 23p1 | 719 | Record status, files, SHAs, results, and issues for every audit item. |
| 24p1 | 753 | Verify versions, licences, APIs, security, and maintainability before adoption. |
| 24p2 | 768 | Additional technology candidates are not mandatory dependencies. |
| 24p3 | 780 | Reference projects are not completion criteria; verify versions, licences, security, stability. |
| 25b1 | 784 | Compute only what changes. |
| 25b2 | 785 | Render only what changes. |
| 25b3 | 786 | Allocate only what is needed. |
| 25b4 | 787 | Retain only what is useful. |
| 25b5 | 788 | Execute only when necessary. |
| 25b6 | 789 | Pay only for what you use. |
| 25b7 | 790 | Verify every optimization. |
| 25b8 | 791 | Preserve fidelity. |
| 25b9 | 792 | Materialize only what is visible or needed. |
| 25b10 | 793 | Retire safely. |
| 25b11 | 794 | Keep the core pure. |
| 25p1 | 796 | Fork value is measured by the properties, not by custom code size. |

## Appendix B. Verification record

- Source: `docs/fork/research/engineering-blueprint-v2.md`, 796 lines, SHA-256 `5e12c1889826582bad5cbfbbc5638d923914fde6de67c652395496b66bde3663`.
- Expected set: 173 checkboxes, 165 table items, 69 prose and bullet items, and 79 stable IDs.
- Mapping: 391 rows; every item appears exactly once; no item is unmapped and no mapping token is unknown.
- Class, adoption, and phase: not decided by this file. R2/R4/R5/R6 own those decisions.

The check is deterministic: expand every `Items` cell with the grammar in §2.1, compare with the source enumeration, and fail on a missing item, an extra token, or a duplicate. Removing one row or repeating one item makes it fail.
