# Gap analysis

- Date: 2026-12-02
- Status: approved by the maintainer on 2026-12-02 as the R2 gap analysis. Classes, dependencies and phases remain provisional.
- Upstream commit: `6908e3119db4ecf7080f57de59870e083f2cbc98`, the baseline the Phase 1 audits describe ([ADR-0002](../decisions/0002-track-upstream-as-a-soft-fork.md)).
- Audits used: [A1 dependencies](audit-dependencies.md), [A2 licences](audit-licenses.md), [A3 wgpu fork](audit-wgpu-fork.md), [A4a core](audit-capabilities-core.md), [A4b rendering](audit-capabilities-rendering.md), [A4c platform](audit-capabilities-platform.md), [A5 platform matrix](audit-platform-matrix.md), [A6 tests](audit-tests.md), [A7 baseline quality](audit-baseline-quality.md), [A8 design documents](audit-design-docs.md), and the [A9 performance baseline](../performance/2026-11-26-upstream-baseline.md).
- Inputs: the eight R1 reviews [L1](literature-architecture.md)–[L8](literature-performance.md) (78 candidates), the [blueprint intake](blueprint-intake.md) (52 `I` rows and the reused candidate map), and the Phase 1 audit inputs listed in the [Phase 2 plan](phase-2-plan.md#r2-intake-after-the-literature-review).

Apply the [framework scope and performance criteria](../principles.md) before implementing any candidate.

## Scope and boundary

This file classifies the candidates that come from the design literature (R1) and from the [engineering blueprint, revision 2](engineering-blueprint-v2.md) (through its [intake](blueprint-intake.md)). It is the R2 output that R5 and R6 consume.

The [Phase 1 input table](gap-analysis-audit-inputs.md) records audit evidence against shared IDs and adds candidates found only by the audits. Its source coverage includes the open upstream roadmap items and the three inputs carried in by the Phase 2 plan.

A proposed API name, optimization, or library supplies no evidence of a gap. A row is EXTEND or REUSE only where an audit names the mechanism at the pinned SHA.

## Method

### Evidence labels

Every evidence cell links an audit section at the pinned SHA. Those statements are Confirmed by the audit. A statement that is not in an audit is written with an explicit `Inferred:` or `Unverified:` prefix. The figures the blueprint reported about upstream are Unverified here even where the intake cites them, because the audit is the baseline.

### Class rules

See [Classification](#classification) for the meaning of each class. The rules this file applied:

- A verifier is EXTEND when the harness it extends exists, and NEW when the harness itself is the deliverable.
- REUSE adds no upstream code, only a regression check.
- OPTIMIZE never changes observable output, so it must carry a before-and-after measurement.
- Any REPLACE or DROP would need an ADR; none is proposed ([REPLACE and DROP decisions](#replace-and-drop-decisions)).

### Columns

- **Upstream status**: present, partial, or absent, with a short qualifier where the audit gives one.
- **Evidence**: the audit section and the symbol or path it records. Candidate IDs in the row name the R1 review or intake row that carries the full acceptance criteria.
- **Depends on**: written as a source candidate ID (`L4-C02`, `I-34`). Each resolves to one row in the [crosswalk](#crosswalk).
- **Phase**: the first fork phase that must act on the row. `3` is a contract that arc42 must state; `4` is a spike or measurement; `5` is an oracle, workload, budget, or gate; `6` is implementation with its first consumer; `7` is tuning after stabilisation. A DEFER row names the phase whose output could reverse it. Phase order and approval stay with the [roadmap](../roadmap.md).
- **Upstreamable**: whether the change *could* be offered to `bea4dev/AntiWebUI`. `yes` for a test, measurement, or defect fix that adds no fork-only API or dependency; `maybe` for a general behaviour extension whose scope is upstream's decision; `no` for a new crate, an added dependency, or a fork-only contract. Whether any pull request is sent is open in the [decision log](../decisions/README.md#decisions-awaiting-confirmation), and sending one needs the maintainer's approval.

## Classification

| Class | Meaning |
|---|---|
| REUSE | Keep the existing implementation as it is |
| EXTEND | Add to the existing implementation |
| OPTIMIZE | Keep the behaviour, improve cost |
| NEW | Nothing exists; build it |
| REPLACE | Replace the existing implementation; needs an ADR with evidence |
| DEFER | Valid, but later than the current roadmap horizon |
| DROP | Not needed, or duplicates something else |

## Requirement candidates

Rows are grouped by requirement area and ordered so that a row follows the contract it depends on. The ID in each Candidate cell is the source: an `L`-ID is an R1 candidate, an `I`-ID a blueprint-intake row, and a second ID means the sources were merged into one row.

### Rendering

| ID | Candidate | Area | Upstream status | Evidence | Class | Rationale | Upstreamable | Depends on | Phase |
|---|---|---|---|---|---|---|---|---|---|
| G-001 | L1-C01 — Each reactive binding invalidates only the earliest frame stage that reads it, with a test that a paint-only change never runs layout | rendering | partial | [A4a signals](audit-capabilities-core.md#signals-and-reactivity): `Signal`/`Memo`/`Effect` at `reactive.rs:475`, `:571`, `:688`; [A4a node tree](audit-capabilities-core.md#node-tree): `Dirty` and `Document::dirty` | EXTEND | The stage flags exist and bindings set them, but no test pins the cut-off, so a new binding can mark a later stage than it needs without failing anything. | maybe | G-061, L8-C02 | 6 |
| G-002 | I-16 — No-op detection and update classification (paint, composite, text, layout, structural) so the smallest safe path runs | rendering | partial | [A4a signals](audit-capabilities-core.md#signals-and-reactivity): `State::{Clean, Check, Dirty}`, `update_if_necessary` at `reactive.rs:300`; [A4a layout](audit-capabilities-core.md#layout-engine): `layout.rs:548` skips layout when the resolved style and layout-relevant computed style are equal | EXTEND | One cut-off exists, for layout. Paint-only and composite updates have no equivalent, and no class is stated per update kind, which is what PC-03 asks for. | maybe | G-001, I-01 | 6 |
| G-003 | I-01 — Damage model: previous and new bounds, occlusion and viewport culling, nested scissor, external damage sources | rendering | partial | [A4b damage](audit-capabilities-rendering.md#damage-tracking): `Damage::add` caps at `MAX_RECTS = 8` (`damage.rs:11`), `expand_for_backdrops` (`:214`); `Ui` holds no damage | EXTEND | Rectangles come only from a scene diff made by the presenter. There is no culling, no damage from outside the scene, and no bounds model for movement. | maybe | — | 3 |
| G-004 | I-02 — Adaptive damage strategy (rectangle, merged, row, tile, viewport, full) chosen by measured cost | rendering | partial | [A4b damage](audit-capabilities-rendering.md#damage-tracking): merging at four times the wasted area, then a hard cap; cost is "rectangles times primitives", not area | OPTIMIZE | One strategy is hard-coded. The thresholds must come from the recorded workloads, not from the blueprint's table. | maybe | G-003, L3-C07 | 7 |
| G-005 | L2-C05 — Damage reaches the OS on every presentation path that can carry it; a path that cannot is documented as a full redraw | rendering | partial | [A4b damage](audit-capabilities-rendering.md#damage-tracking): per-platform table (`wl_surface.damage_buffer`, `Present1` dirty rects, no macOS damage, full-redraw fallback) | EXTEND | Two paths (macOS, wgpu-surface fallback) cannot carry damage. The requirement is to state that and keep the third honest, not to invent a macOS API. | maybe | G-003 | 3 |
| G-006 | I-03 — Display-list and render-layer reuse: persistent draw data, batch composition, partial resource updates | rendering | partial | [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): `InstanceBuffer::upload` (`renderer.rs:511`), `Batch` 11 variants, `push_batch` (`:3363`); "no persistent vertex or index data" | OPTIMIZE | Layers persist, draw data does not. The pixels are already correct, so this is cost only. | maybe | L1-C11, L2-C06 | 6 |
| G-007 | I-04 — Custom Canvas damage propagates to its parent, the compositor, and the OS presentation | rendering | partial | [A4b damage](audit-capabilities-rendering.md#damage-tracking) and [layers](audit-capabilities-rendering.md#compositing-layers-and-texture-caches): `gpu_canvas` texture kept while the painter lives (`renderer.rs:2653`) | EXTEND | A canvas renders into its own texture, so a canvas-only change must still mark the parent's damage. No test covers that path. | maybe | G-003, L2-C05 | 6 |
| G-008 | L1-C11 — Compositing-layer policy with a memory budget and eviction for layer, filter, and canvas textures | rendering | partial | [A4b layers](audit-capabilities-rendering.md#compositing-layers-and-texture-caches): `LayerCache` (`renderer.rs:215`), `plan_layers` (`:1346`), `keep_layer` (`:1485`); every budget column reads "None" | EXTEND | Retention follows use, not bytes. The byte model is G-050; this row owns what a layer may keep and what a resize or hide frees. | maybe | G-050, I-08 | 3 |
| G-009 | I-34 — Surface descriptor, ownership, and external-memory contract (format, color, device, lifetime, fences) | rendering | partial | [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): `dmabuf.rs` (`DmabufContext::new`, `VideoImporter` `:1063`), `iosurface.rs`, `dxgi.rs:361` | EXTEND | Video surfaces exist per OS with per-OS code. A general surface contract, with device compatibility and completion rules, does not. | maybe | I-49 | 3 |
| G-010 | I-05 — GPU context, device ownership, and renderer boundary | rendering | partial | [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): `Gpu::with_window` (`wgpu/src/lib.rs:189`), `Renderer::new` (`renderer.rs:648`), `configure_window` (`:352`) | NEW | One renderer implicitly owns the context, device, and queue. There is no rule for a shared or supplied device, and no internal boundary that would let a renderer be replaced. | no | G-009 | 3 |
| G-011 | I-06 — GPU buffer lifecycle: growth, shrinkage, staging reuse, device-loss reconstruction | rendering | partial | [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): per-kind `InstanceBuffer` that grows and is reused (`:511`), one `CommandEncoder` per frame | EXTEND | Buffers grow and never shrink, and no path rebuilds them after device loss. | maybe | I-49 | 6 |
| G-012 | I-35 — External-frame damage and acceptance contract: partial update, visibility, deadline, acknowledgement | rendering | partial | [A4b damage](audit-capabilities-rendering.md#damage-tracking); [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): video pipeline, three planes (`video.rs`) | EXTEND | A new video frame damages through the scene diff. There is no per-frame partial update, no acceptance feedback, and no visibility rule. | maybe | G-003, I-44 | 6 |
| G-013 | I-44 — Timestamped external frame adapter with monotonic clock, deadline, bounded queue, and cancellation | rendering | partial | [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): `VideoInstance`, upload path; `video.rs` (549 lines) | NEW | Frames are taken as they arrive; no timestamp, deadline, queue bound, or synthetic-frame test exists. R4 made the entry a public core API limited to display ([I5](#image-io-and-external-frames-2026-12-02)). | no | I-34 | 6 |
| G-014 | I-36 — Color management contract: input metadata, internal representation, conversion, output | rendering | absent | [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): `configure_window` picks non-sRGB `Bgra8Unorm`/`Rgba8Unorm` (`lib.rs:352`); PQ/HLG-to-SDR in the video shader | NEW | Blending in gamma space is deliberate and unrecorded as a contract. Nothing carries ICC profiles or HDR metadata. | no | I-34 | 3 |
| G-015 | I-37 — Color conversion engine accuracy (`moxcms` against `qcms` or Little CMS) | rendering | absent | [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): no color conversion path | DEFER | Needs the G-014 contract and a measured accuracy-and-memory comparison first. | no | G-014, L2-C13 | 4 |
| G-016 | I-38 — Sampling and quality policy: filters, EWA, anisotropic filtering, anti-ringing, alpha and linear-light rules | rendering | partial | [A4b images](audit-capabilities-rendering.md#images-and-shapes-on-the-gpu-path): eight samplers (`renderer.rs:860`–`890`), mip choice at `every_nth_pixel` (`:3158`) | NEW | Sampler choice is encoded per batch and mip level; a named quality policy with deadlines does not exist. | no | G-014 | 4 |
| G-017 | I-39 — CPU versus GPU resizing by measured transfer, allocation, quality, and power | rendering | partial | [A4b images](audit-capabilities-rendering.md#images-and-shapes-on-the-gpu-path): decoding and upload only; no resize path in the renderer | DEFER | Needs G-016 and a comparison against `fast_image_resize` on identical inputs. | no | G-016 | 4 |
| G-018 | I-40 — Image I/O contract: buffer ownership, display-size decode, limits and validation of untrusted input | rendering | partial | [A4b images](audit-capabilities-rendering.md#images-and-shapes-on-the-gpu-path): `push_picture` (`renderer.rs:2255`), `create_picture` (`:2485`), `upload_pictures` (`:2525`); `images/decode.rs`, `images/worker.rs` | EXTEND | A decode path exists; dimension, pixel, and concurrency limits for untrusted input do not, and neither does a display-size decode contract. | maybe | I-34 | 6 |
| G-019 | I-41 — Image codec, SVG cache, and rasterization decisions per DPI, size, theme, and color space | rendering | partial | [A4b images](audit-capabilities-rendering.md#images-and-shapes-on-the-gpu-path): SVG becomes `PathDraw`; `svg.rs`, `svg_file.rs`; no raster cache | DEFER | A technology decision (`zune-image`, `image-webp`, QOI, `resvg`) that needs measured comparisons with the existing path. | no | G-018, G-016 | 4 |
| G-020 | I-42 — Texture atlases, arrays, and tiling for images, with bounded residency | rendering | absent | [A4b images](audit-capabilities-rendering.md#images-and-shapes-on-the-gpu-path): one texture per bitmap, every mip level kept, `pictures.retain` (`renderer.rs:2650`) | NEW | Only the glyph atlas exists. There is no image atlas, array, tiling, or region allocator. | no | I-34, L2-C02 | 6 |
| G-021 | I-43 — Texture and staging pools, async upload, streaming and level of detail; GPU compression only with measured benefit | rendering | absent | [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): per-frame instance upload; no pool, no compression | NEW | Pools and streaming do not exist. Compression is measurement-dependent and stays conditional. | no | G-020 | 6 |
| G-022 | L2-C03 — Measure overdraw and add an opaque front-to-back pass if it pays | rendering | partial | [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): `opaque` pipelines exist (`renderer.rs:648`), no measurement | OPTIMIZE | The opaque path exists for single primitives; scene-level overdraw is unmeasured, so the pass cannot be justified yet. | maybe | I-51 | 7 |
| G-023 | L2-C04 — Merge batches across primitives whose bounds do not overlap, measured as draw calls per frame | rendering | partial | [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): `push_batch` (`renderer.rs:3363`), per-instance clips (`clip_coverage`) | OPTIMIZE | Batching is a run of the same kind. Merging across kinds or order breaks is a cost improvement only. | maybe | G-006 | 7 |
| G-024 | L2-C06 — Cache pipelines on every backend that offers one, and measure first use of each shader | rendering | partial | [A4b renderer](audit-capabilities-rendering.md#code-against-the-design-documents): `shader_cache.rs` saves a `PipelineCache` on DX12 only | EXTEND | The DX12 disk cache exists. Other backends neither cache nor record first-use cost. | maybe | I-31 | 6 |
| G-025 | L2-C10 — OS backdrop materials (Mica, acrylic, vibrancy, `ext-background-effect-v1`) with detection and a drawn fallback | rendering | absent | [A8 open items](audit-design-docs.md#open-items-in-07-roadmapmd): "Blur behind the window" absent, `rg -ni 'background.effect' src/` finds nothing | NEW | Absent by inspection, and it is an OS-composition feature that must degrade to a drawn fallback. | no | I-27 | 6 |
| G-026 | L3-C06 — Callback-paced commit (render-ahead) on the Windows and macOS paths, or a recorded reason it cannot pay | rendering | partial | [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing): `can_hold_back` returns `false` on IOSurface (`present/iosurface.rs:86`), Windows uses the uninhabited fallback | EXTEND | Only the Linux dmabuf path can hold a commit. The row asks for the other two or for the recorded reason. | no | L3-C02 | 6 |
| G-027 | L3-C07 — Keep the pacing path: callback-paced commits on Linux, `Auto`'s trial, layout before paint, refresh-paced frames, idle-free frames, refresh-grid timebase | rendering | present | [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing): `Pacing::begin_frame` (`pacing.rs:399`), `end_frame` (`:451`), `AutoAdvance` (`:128`), `FrameClock` (`vsync.rs:36`) | REUSE | A working path with 40 unit tests. It becomes a guarantee with a regression check, not a rewrite. | no | — | 3 |
| G-028 | L4-C03 — Baseline alignment for flex: per-item baseline, synthesized fallback, first and last sets, integer rounding | rendering | absent | [A4a layout](audit-capabilities-core.md#layout-engine): `AlignItems` in `style/types.rs` has no baseline; [A4a fixtures](audit-capabilities-core.md#taffy-test-fixtures): `align-items: baseline` blocks 73 fixtures | NEW | Absent, blocks 73 usable oracles, and needs a single rounding point under the integer model. | maybe | L4-C01 | 6 |
| G-029 | L4-C06 — Writing modes and direction-aware layout, or a recorded left-to-right limitation with the blocked fixtures named | rendering | absent | [A4a layout](audit-capabilities-core.md#layout-engine): `Display`/`Position` in `types.rs:268`; [A4a fixtures](audit-capabilities-core.md#taffy-test-fixtures): `direction` blocks 51 fixtures | DEFER | Conflicts Bounded Complexity and Pay for What You Use. R4 chose logical names in the fork's contract and API now, with right-to-left and vertical layout deferred ([R4 decisions](#writing-direction-2026-12-02)). | no | — | 4 |
| G-030 | L4-C07 — Grid feasibility: placement and track sizing behind a feature gate, with the taffy grid fixtures as oracle | rendering | absent | [A4a layout](audit-capabilities-core.md#layout-engine): flex and block only; [A4a fixtures](audit-capabilities-core.md#taffy-test-fixtures): `display: grid` blocks 628 fixtures; taffy is an oracle only ([decision log](../decisions/README.md#decisions-awaiting-confirmation)) | DEFER | A second layout mode with its own algorithm, caches, and corpus. Needs a Phase 4 spike and a product decision, not a Phase 2 commitment. | no | L4-C01 | 4 |
| G-031 | L4-C08 — Auto margins absorb free space before alignment keywords, with safe fallbacks for negative free space | rendering | partial | [A4a layout](audit-capabilities-core.md#layout-engine): `distribute` (`layout.rs:170`), `justify-content`/`align-*` handling | EXTEND | A CSS-conformance gap on an existing surface. It changes behaviour, so it needs two real users before it earns the flag. | maybe | L4-C01 | 6 |
| G-032 | L4-C10 — Keep the layout invariants: one size pass, separate position pass, integer distribution, measurement and placement caches, block and flex, physical axes | rendering | present | [A4a layout](audit-capabilities-core.md#layout-engine): `distribute` (`layout.rs:170`), `RLen::resolve`, `position_document` (`:996`), `tests/layout.rs::same_spec_same_size_at_fractional_scale` | REUSE | These are the guarantees the fork's other layout work must not break. | no | — | 3 |

### Spatial and input

| ID | Candidate | Area | Upstream status | Evidence | Class | Rationale | Upstreamable | Depends on | Phase |
|---|---|---|---|---|---|---|---|---|---|
| G-033 | L1-C02 — Layout cut-offs: a dirty node does not dirty its parent when its constraints are tight or the parent does not use its size | spatial and input | partial | [A4a layout](audit-capabilities-core.md#layout-engine): `Engine::compute` (`layout.rs:1422`), `last_perform`, `same_layout` (`:270`) | EXTEND | Caches return a previous result, but dirtiness still walks to the root. The declaration needs a test per case. | maybe | G-099 | 6 |
| G-034 | L1-C13 — Reusable interaction behaviours as explicit state machines (press, drag, tap, long press, double tap) | spatial and input | partial | [A4a input](audit-capabilities-core.md#input): `Gesture` (`drag.rs:493`), `GestureConfig` (`:397`); "no tap, long-press, or double-tap recognizer" | EXTEND | Press and drag are state machines; the other three recognizers are absent, which is why L7-C01 cannot pass today. | maybe | — | 6 |
| G-035 | L6-C03 — Composite focus versus selection, and modal focus entry, confinement, and return | spatial and input | partial | [A4a input](audit-capabilities-core.md#input): `set_focus` (`ui.rs:1680`), `apply_pending_focus` (`:1737`), `focus_next` (`:1749`); [A4c multi-window](audit-capabilities-platform.md#multi-window): modal test | EXTEND | Focus is tracked and modal windows exist. Confinement and return targets are not verified, and a composite's selected item is not distinguished from focus. | maybe | G-070 | 6 |
| G-036 | L5-C01 — Text-position conformance suite (wrap affinity, short-line moves, paragraph drags, CJK and URL double-click, ligature caret, opposite-direction selection) | spatial and input | partial | [A4a selection](audit-capabilities-core.md#selection-editing-and-ime): `text/selection.rs` (`hit_text_point`, `node_range`), `tests/interaction.rs::japanese_double_click_selects_a_word` | EXTEND | The behaviours exist and are tested as examples. The row turns them into one conformance suite with an oracle per case. | yes | — | 5 |
| G-037 | L5-C02 — One Unicode segmentation source for deletion, cursor motion, and selection; affinity on the row-based editor | spatial and input | partial | [A4a selection](audit-capabilities-core.md#selection-editing-and-ime): affinity in `EditData.nav` (`edit.rs:343`); `editor.rs` rows have no affinity field | EXTEND | Two editing models with different caret rules. One segmenter and one affinity bit is the contract. | maybe | G-109, G-036 | 6 |
| G-038 | L5-C07 — IME purpose, surrounding-text deletion, and one real composition session per platform | spatial and input | present | [A4a selection](audit-capabilities-core.md#selection-editing-and-ime): `apply_ime` (`edit.rs:679`), `sync_ime` (`ui.rs:2326`); [A4c IME](audit-capabilities-platform.md#ime-per-backend): only Wayland carries surrounding text; macOS and Windows ignore purpose | EXTEND | The table exists; the per-platform gaps and the unverified sessions are the work. | maybe | I-27 | 6 |
| G-039 | L7-C01 — Separate press feedback from activation; replay tap, drag, cancellation, competing double tap, deliberate activation | spatial and input | partial | [A4a input](audit-capabilities-core.md#input): press state machine, `cancel_press` (`ui.rs:1391`), `DOUBLE_CLICK_MS` (`:31`) | EXTEND | Cancellation and exactly-once activation are behaviours the current recognizers cannot express. | maybe | G-034 | 6 |
| G-040 | L7-C03 — Snap destinations for slow and fast releases at the same coordinate, including bounds and interruption | spatial and input | partial | [A4a scrolling](audit-capabilities-core.md#scrolling-and-settings): `Fling`, `BOOST_TIMEOUT`, `scroll_edge`; no snap destination | EXTEND | Kinetic scrolling exists; snapping does not, and it must interrupt a fling cleanly. | maybe | G-067 | 6 |
| G-041 | L8-C06 — Measure pointer-heavy event dispatch; replace the per-node listener set with a typed handler table only if the cost shows | spatial and input | partial | [A4a node tree](audit-capabilities-core.md#node-tree): `Listeners` (`tree.rs:35`–`43`, `Option<Rc<dyn Fn>>`); [A4a input](audit-capabilities-core.md#input): `handle_event` (`ui.rs:814`) | OPTIMIZE | Measurement first; the handler-table replacement is deferred (maintainer review C06), so this row is the measurement and the equal-behaviour criterion. | maybe | G-086 | 4 |
| G-042 | I-20 — Coordinate, transform, and clipping contract: logical, physical, world, local, and screen spaces | spatial and input | partial | [A4a transforms](audit-capabilities-core.md#coordinate-transforms): `Affine` (`geometry.rs`), `step_out` (`tree.rs:895`), `to_window` (`:911`), `hit` (`ui.rs:2464`), `tests/transform.rs` | EXTEND | Transforms are exact and paint-time only. The space names, rounding, clip inheritance, and degenerate-matrix rules are conventions in code, not a stated contract. G-029 adds logical axes only if R4 chooses them, so it refines this contract without waiting on it. | maybe | — | 3 |
| G-043 | I-21 — Input engine: capture, propagation, gestures, coalescing, and priority, without losing key or IME transitions | spatial and input | partial | [A4a input](audit-capabilities-core.md#input): implicit pointer capture, `PointerEvent`, `WindowEvent` (22 variants) in `event.rs` | EXTEND | Capture and propagation exist. Coalescing rules and recognizers do not, and event loss under coalescing is untested. | maybe | G-042 | 6 |
| G-044 | I-22 — Spatial index and incremental hit testing by node count and update frequency | spatial and input | partial | [A4a transforms](audit-capabilities-core.md#coordinate-transforms): `hit_stacked` (`ui.rs:2524`) walks the paint order | DEFER | A linear walk is fine at today's sizes and nothing measures it. Benchmark-driven principle; revisit after G-086. | maybe | G-042, G-086 | 7 |
| G-045 | I-45, L1-C07 — Virtualization engine: item provider, keys, measure, recycling, anchoring, and overscan for lists, grids, masonry, tables, and trees | spatial and input | partial | [A4b content visibility](audit-capabilities-rendering.md#content-visibility): `Visibility`/`check`/`anchor_in` (`visibility.rs`, `WAITS = 8`); "not creating the nodes of far-away blocks at all" is listed as future | EXTEND | `content-visibility` already skips paint and layout for off-screen boxes, but nodes are created. L1-C07 and I-45 are one contract: skip work *and* skip materialization, keyed. R4 made materialization skipping required and recycling deferred ([R4 decisions](#virtualization-2026-12-02)). | no | G-100, L8-C02 | 6 |

### Lifecycle and resources

| ID | Candidate | Area | Upstream status | Evidence | Class | Rationale | Upstreamable | Depends on | Phase |
|---|---|---|---|---|---|---|---|---|---|
| G-046 | L1-C04 — Effects that only affect the UI run at the frame's update, and a write only marks | lifecycle and resources | absent | [A4a signals](audit-capabilities-core.md#signals-and-reactivity): effects run synchronously inside the write; `batch` (`reactive.rs:365`), `flush` (`:335`) | NEW | There is no scheduling point between a write and an effect. R4 chose to mark on write and drain at the frame's update ([R4 decisions](#effect-scheduling-2026-12-02), [ADR-0009](../decisions/0009-signal-writes-only-mark-and-effects-run-at-the-frame-update.md)); where it is built waits for unresolved choice 11. | no | — | 3 |
| G-047 | L1-C05 — Reactive failures reported instead of panicked: an error value, a diagnosed cycle, membership in the message | lifecycle and resources | absent | [A4a signals](audit-capabilities-core.md#signals-and-reactivity): a stale handle panics with "accessed a reactive value after its owner was disposed" (`reactive.rs:483`); 1,000,000-iteration guard | EXTEND | Adds an error path to the hottest module. Conflict Bounded Complexity; upstream-owned `reactive.rs`. | maybe | G-046 | 6 |
| G-048 | L1-C06 — Keyed child reconciliation specified and tested against a brute-force oracle, with an O(N) move | lifecycle and resources | partial | [A4a node tree](audit-capabilities-core.md#node-tree): `Document::remove` (`tree.rs:1204`), `children: Vec<NodeId>`; moves re-append every child | EXTEND | State survives within a list; a move re-appends all children. The oracle is what makes the rule checkable. | maybe | G-091 | 6 |
| G-049 | L1-C12 — Attach and detach hooks so a detached node pauses its timers and animations and resumes on attach | lifecycle and resources | partial | [A4a node tree](audit-capabilities-core.md#node-tree): animation state on the node (`transitions`, `presence`, `moving`) | EXTEND | Disposal exists; pause and resume do not, so an off-screen animation keeps scheduling frames. | maybe | G-059 | 6 |
| G-050 | L2-C01, L8-C03, I-07 — Memory budget model for derived caches: byte classes, soft and hard limits, reporting, workload attribution, and reclaim triggers | lifecycle and resources | partial | [A4b layers](audit-capabilities-rendering.md#compositing-layers-and-texture-caches): every cache budget is "None", effect pool `POOL_KEEP_FRAMES = 8` (`effects.rs:15`); the picture cache's `ImageSettings::cache_bytes` is the only precedent | EXTEND | One row owns bytes, classes, and reporting: the intake's I-07 and C03's disposition ("fold damage-history bytes and workload reporting into L2-C01") are the same contract. Reclaim policy stays G-052. | maybe | — | 3 |
| G-051 | L2-C09 — A layer's texel ratio follows the shown scale down as well as up, within its bounds | lifecycle and resources | partial | [A4b layers](audit-capabilities-rendering.md#compositing-layers-and-texture-caches): `k` "never decreases while the layer lives", `MAX_K = 4` | EXTEND | Memory only ever grows for a layer that shrinks. This trades resolution for bytes, inside G-050's budget. | maybe | G-050 | 6 |
| G-052 | I-08 — Reclaim policy: idle shrink, pressure reclaim, grace periods, hysteresis, and regeneration cost | lifecycle and resources | partial | [A4b glyph atlas](audit-capabilities-rendering.md#glyph-atlas-and-subpixel-positioning): `size_when_full` (`:99`), `mostly_passing` (`:107`); [A4b layers](audit-capabilities-rendering.md#compositing-layers-and-texture-caches): `keep_layer` | EXTEND | Two ad-hoc policies exist. Oscillation between reclaim and regeneration is unmeasured and unpriced. | maybe | G-050 | 3 |
| G-053 | I-09 — Allocation strategy by lifetime: frame arena, node slab, buffer pool, `SmallVec`, `ArrayVec`, ring buffer | lifecycle and resources | partial | [A4a node tree](audit-capabilities-core.md#node-tree): `NodeId` is a `slotmap` key; [A4a layout](audit-capabilities-core.md#layout-engine): `resolved.clone()` per child per pass | NEW | `slotmap` is the only lifetime-aware container in the workspace ([A1 counts](audit-dependencies.md#external-dependency-counts)); there is no arena or pool. | no | — | 3 |
| G-054 | I-10 — Allocator comparison: system, `mimalloc`, and per-lifetime allocators on the recorded workloads | lifecycle and resources | absent | [A1 counts](audit-dependencies.md#external-dependency-counts): no allocator crate; [A9 build and memory](../performance/2026-11-26-upstream-baseline.md#build-time) | DEFER | Measurement-dependent, and a new dependency against Pay for What You Use. Uses the P4 allocator spike. | no | G-053 | 4 |
| G-055 | I-11 — Cross-cutting RAM cache policy: weighted capacity, single-flight, tiering, deduplication, and scan resistance | lifecycle and resources | partial | [A4a settings](audit-capabilities-core.md#scrolling-and-settings): `ImageSettings`, picture cache (`renderer.rs:2650`); no shared policy | NEW | Each cache invents its own retention. There is no shared policy object and no comparison of LRU, TinyLFU, or SLRU on the fork's workloads. | no | G-050 | 3 |
| G-056 | I-12 — Persistent disk cache: shader and asset cache with version, compatibility, corruption, and isolation rules | lifecycle and resources | partial | [A4b renderer](audit-capabilities-rendering.md#code-against-the-design-documents): `shader_cache.rs` writes a DX12 `PipelineCache` under `%LOCALAPPDATA%` | NEW | One backend has a shader cache with no format version, no corruption policy, and no asset cache. | maybe | G-055 | 6 |
| G-057 | I-13 — Hash and key policy: hasher by key class, format-stable fingerprints, full key comparison where a collision would misrender | lifecycle and resources | partial | [A4a signals](audit-capabilities-core.md#signals-and-reactivity); [A4a node tree](audit-capabilities-core.md#node-tree): `HashMap<NodeId, _>`/`HashSet` with the default hasher (`tree.rs:577`–`602`), `ChunkKey` in `damage.rs` | OPTIMIZE | The default hasher is not a compatibility specification and hashing is never measured. Output stays the same. | maybe | G-111 | 7 |
| G-058 | I-15 — Reactive graph hygiene: re-register dynamic dependencies, compact the graph, release subscriptions, suspend unobserved derivations | lifecycle and resources | partial | [A4a signals](audit-capabilities-core.md#signals-and-reactivity): dependencies rebuilt per run through a read cursor, `on_cleanup` (`:382`), owners (`:437`) | EXTEND | Re-registration works; compaction and suspension do not, so an unread derivation still computes. | maybe | G-046 | 6 |
| G-059 | I-23 — Lifecycle states and provider notifications: mount to unmount, hidden stops rendering, memory pressure, visibility | lifecycle and resources | partial | [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing): the idle rule at `runner.rs:343`–`357`; [A4b layers](audit-capabilities-rendering.md#compositing-layers-and-texture-caches): a hidden layer releases its texture | NEW | Hidden windows stop drawing by accident of the idle rule; there are no named states and no memory-pressure notification. | no | — | 3 |
| G-060 | I-46 — Typed handles and generation semantics per owner, with wraparound and misuse rules | lifecycle and resources | partial | [A4a node tree](audit-capabilities-core.md#node-tree): `NodeId` is a `slotmap` key; [A4a signals](audit-capabilities-core.md#signals-and-reactivity): a stale handle panics (`reactive.rs:483`) | EXTEND | `slotmap` gives nodes a generation; signals, textures, layers, and tasks do not share the rule, and misuse is a panic. | maybe | G-053, L8-C02 | 6 |
| G-061 | I-47 — Revision model: content, constraint, font, DPI, theme, transform, and source revisions per node and cache | lifecycle and resources | partial | [A4a styles](audit-capabilities-core.md#style-system): `mark_style_all` and `invalidate_all_layout` (`ui.rs:944`–`948`); `Dirty` flags | EXTEND | Scale changes still drop every cache, which is the absence of a dependency-conditioned revision. | maybe | — | 3 |
| G-062 | I-48 — Async request identity: target handle, source revision, token, capability, device generation, stale-result rejection | lifecycle and resources | absent | [A4b images](audit-capabilities-rendering.md#images-and-shapes-on-the-gpu-path); `images/worker.rs`, `task.rs`; no request generation | NEW | A late decode can only be ignored by luck. Stale rejection and cancellation races need the identity contract. | no | G-061 | 3 |
| G-063 | I-49 — CPU/GPU completion and retirement: fences, submission completion, bounded retirement queue, device generation | lifecycle and resources | partial | [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): sync-file semaphores (`dmabuf.rs`), `linux_sync.rs`; [A4b layers](audit-capabilities-rendering.md#compositing-layers-and-texture-caches): retention by frame count | NEW | There is no contract that a returned surface or texture is no longer in flight. Atlas and layer reuse follow frame numbers, not completion. | no | G-062 | 3 |
| G-064 | L8-C01 — Record what each frame pass reads and writes; split per-node storage only where the measured hot set is smaller | lifecycle and resources | partial | [A4a node tree](audit-capabilities-core.md#node-tree): `Node` (`tree.rs:202`), `Document` (`:561`); [A4a layout](audit-capabilities-core.md#layout-engine): `Resolved` cloned per child | OPTIMIZE | Same output, lower cost. The fields must be written down before any split, per maintainer review C01. | maybe | G-098 | 4 |
| G-065 | L8-C02 — Invalidation write-path audit: every write that feeds layout, paint, or accessibility marks the right node, and a deliberately broken invalidation fails the test | lifecycle and resources | partial | [A4a layout](audit-capabilities-core.md#layout-engine): `tests/incremental.rs::random_changes_match_a_full_update` (`:582`), `tests/layout.rs::incremental_layout_matches_full_layout` | EXTEND | The differential test proves equality of results, not that each write marked the right node. It reads G-098's counters, which G-098 owns, so the two rows share one harness and one definition of skipped work. | yes | G-098 | 5 |

### Motion

| ID | Candidate | Area | Upstream status | Evidence | Class | Rationale | Upstreamable | Depends on | Phase |
|---|---|---|---|---|---|---|---|---|---|
| G-066 | L3-C02 — Request the next refresh multiple where the platform accepts a target presentation time; keep callback pacing as fallback | motion | partial | [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing): `Pacing::begin_frame` (`pacing.rs:399`), `FrameClock::place` (`vsync.rs:141`), refresh grid from `wp_presentation` | EXTEND | The grid exists; no path asks a platform for a target time (X11 `target_msc` is unused). Must stay optional per Cross-platform First. | no | G-093 | 6 |
| G-067 | L7-C02 — Interruptible spring with continuity of position and velocity across repeated redirects, and no frame requests at rest | motion | partial | [A4a animation](audit-capabilities-rendering.md#animation): `RunningTransition::redirect`, `animation.rs`, transitions resolved in `apply_transitions` (`layout.rs:649`) | EXTEND | Redirect exists. Continuity across two handoffs and the at-rest check are not verified. | maybe | G-095 | 6 |
| G-068 | L7-C04 — Motion presets and role selection (spatial, effects), with size and opacity sampled after a reversal | motion | partial | [A4a styles](audit-capabilities-core.md#style-system): `style/transition.rs` (`Transition`, `Easing`, `Prop`, `AnimatedValue`); no presets | EXTEND | A per-property model exists; role-based presets do not. Product-level scheme selection needs two consumers (Minimal Abstraction). | maybe | G-067 | 6 |
| G-069 | I-24 — Scheduler deadlines, backpressure, priorities, cancellation, and starvation rules | motion | partial | [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing): `tick` and `next_deadline` (`ui.rs:760`), frame callbacks; no queue with priorities | NEW | Deadlines are per-source (caret, image, video, timeout). There is no scheduler that orders work or applies backpressure. | no | G-027, G-059 | 3 |

### Headless UI and accessibility

| ID | Candidate | Area | Upstream status | Evidence | Class | Rationale | Upstreamable | Depends on | Phase |
|---|---|---|---|---|---|---|---|---|---|
| G-070 | L6-C01, I-29 — Native accessibility bridge: connect the window-local semantic tree to a platform client and complete a round trip | headless UI and accessibility | partial | [A4c accessibility](audit-capabilities-platform.md#accessibility-api): `snapshot` (`access.rs:297`), `watch` (`:357`), `perform` (`:304`), `AccessTree` (`:254`); no `accesskit` dependency in `Cargo.lock` | NEW | The core tree and its 7 tests exist; the bridge crate does not. The default-on policy is a constitution clause, so it routes to R5, not here. | no | I-27 | 3 |
| G-071 | L6-C02 — ARIA pattern conformance for relations, roles, names, states, ranges, and supported actions across headless and styled controls | headless UI and accessibility | partial | [A4c accessibility](audit-capabilities-platform.md#accessibility-api): `Role` (39 variants), `AccessAction` (five, `access.rs:277`); no `SetValue`, no ranges | EXTEND | Roles exist; relations, ranges, and value actions do not, and the conformance evidence is 7 tests. | maybe | G-070 | 6 |
| G-072 | L6-C06 — Keyboard focus stays visible and distinct from selection across skins and in high contrast | headless UI and accessibility | partial | [A4a styles](audit-capabilities-core.md#style-system): `tests/sheets.rs::the_focus_is_only_shown_when_it_came_from_the_keyboard`; [A4c accessibility](audit-capabilities-platform.md#accessibility-api): separate focus and selection fields | EXTEND | Focus and selection are separate in the tree; visibility across skins and high contrast is unverified. | maybe | G-071 | 6 |
| G-073 | L4-C05 — Reorder structurally: move the subtree and let paint, focus, and accessibility follow; never add a visual-only `order` | headless UI and accessibility | absent | [A4a layout](audit-capabilities-core.md#layout-engine): `Display`/`Position` in `types.rs:268`; no `order` property | EXTEND | The absence is correct today. The row adds the test and the guard; the non-goal routes to R6. | maybe | — | 6 |
| G-074 | I-32 — Headless component behaviour contracts: state machines, focus, keyboard, events, and accessibility separate from appearance | headless UI and accessibility | partial | [A4c accessibility](audit-capabilities-platform.md#accessibility-api): widgets attach roles independently of MD3E styling | NEW | Styling is already separable; a behaviour contract per component, testable without a renderer, is not. | no | G-071 | 6 |

### Typography and effects

| ID | Candidate | Area | Upstream status | Evidence | Class | Rationale | Upstreamable | Depends on | Phase |
|---|---|---|---|---|---|---|---|---|---|
| G-075 | L2-C02, I-26 — Glyph atlas capacity policy: keep glyphs on spill, share across windows on one device, page and repack without breaking live rendering, R8 coverage | typography and effects | partial | [A4b glyph atlas](audit-capabilities-rendering.md#glyph-atlas-and-subpixel-positioning): `clear` (`glyph_cache.rs:85`), `size_when_full` (`:99`), `SIZE_TO_STAY_AT = 2048`, `LASTING_INSTANCES = 8`; no per-glyph eviction | EXTEND | One capacity contract: retention on spill, sharing, paging, and colour coverage are the same policy with one set of acceptance criteria. | maybe | G-050 | 6 |
| G-076 | L2-C12 — Blurred rounded-rectangle shadows match a reference within a tolerance, and the method's cost is measured | typography and effects | partial | [A4b renderer](audit-capabilities-rendering.md#code-against-the-design-documents): Dual Kawase levels, `σ ≤ 1.68`; `effects.rs` | EXTEND | The method exists with no reference test. The reference is the acceptance criterion. | yes | G-104 | 5 |
| G-077 | I-14 — GlyphKey completeness: font, size, DPI, subpixel position, variable-font settings, decorations | typography and effects | partial | [A4b glyph atlas](audit-capabilities-rendering.md#glyph-atlas-and-subpixel-positioning): `GlyphKey` (`glyph_cache.rs:19`) holds font id, index, glyph, size in 1/64 px, `subpixel: u8`, embolden, skew, stroke, instance | EXTEND | A missing key component misrenders rather than missing the cache. DPI is covered by the size field; decorations are not. | maybe | G-075 | 6 |
| G-078 | I-25 — Shaping and text-layout cache reuse keyed by font, DPI, text, and shaping inputs | typography and effects | partial | [A4a text](audit-capabilities-core.md#text-shaping): `ShapeKey { version, fonts, style, rich }`, `TextLayout::shape` (`text/mod.rs:668`), `prepare_fallbacks` (`:147`) | OPTIMIZE | Shaping is cached per version and style. Measurement and reuse across equal inputs are the improvement. | maybe | G-081 | 7 |
| G-079 | L5-C04 — Line-break policy surface: `line-break`, `word-break`, emergency wrapping, soft hyphen, per-inline-box suppression | typography and effects | partial | [A4a text](audit-capabilities-core.md#text-shaping); `text/rich.rs` inline boxes; parley's line breaking | DEFER | Conflicts Controlled Public API and Pay for What You Use: a CSS-shaped surface with no second user. R4 decides. | no | G-081 | 4 |
| G-080 | L5-C05 — Paragraph base direction (auto, LTR, RTL) with the UAX #9 L1 gap recorded | typography and effects | partial | [A4a text](audit-capabilities-core.md#text-shaping): parley bidi; no base-direction style field; [A4a fixtures](audit-capabilities-core.md#taffy-test-fixtures): `direction` blocks 51 fixtures | EXTEND | Shaping already reorders bidi runs. The paragraph base direction is a style field plus a conformance case. R4 made it a requirement independent of G-029 ([R4 decisions](#writing-direction-2026-12-02)). | maybe | — | 6 |
| G-081 | L5-C06 — Feed the run's language into shaping and fallback, measure the fallback path, and decide bundling or system fonts | typography and effects | partial | [A4a text](audit-capabilities-core.md#text-shaping): `user_locale` (`text/mod.rs:269`), `prepare_fallbacks` (`:147`), `STAND_INS` (`:39`); no per-run language | EXTEND | Locale reaches parley per thread, not per run, so Han glyphs cannot follow a run's language, which native CJK needs. R4 settled the size rules and left shipping a font open ([R4 decisions](#fonts-2026-12-02)). | maybe | — | 6 |
| G-082 | L5-C08 — Expose the font metrics the reading names and decide whether the style gains `ex` and `ch` | typography and effects | partial | [A4a text](audit-capabilities-core.md#text-shaping): `baselines_of` (`text/mod.rs:481`), `average_letter` (`:515`) | EXTEND | Metrics are computed internally. Exposing them adds a public surface, so it needs the second user Minimal Abstraction asks for. | maybe | G-081 | 6 |
| G-083 | L5-C09 — Write down and test the emoji and colour-glyph policy: variation selectors, modifiers, multi-colour ligatures, synthetic bold and skew, missing glyphs | typography and effects | partial | [A4b glyph atlas](audit-capabilities-rendering.md#glyph-atlas-and-subpixel-positioning): colour-outline-then-bitmap-then-outline order, synthetic embolden at `size / 24`, no stroke on colour glyphs | EXTEND | The behaviours exist as code paths; the policy and its tests do not. | maybe | G-075 | 6 |
| G-084 | L5-C10 — Keep the text stack: parley, fontique, `harfrust`, ICU, logical selection, affinity in `TextEdit`, brush spans, the IME apply order, 140% line height, UTF-8 | typography and effects | present | [A4a text](audit-capabilities-core.md#text-shaping) (parley 0.12, `complex-scripts`), [A4a selection](audit-capabilities-core.md#selection-editing-and-ime) | REUSE | A working stack with conformance risk concentrated in the cases the other rows add. Rewriting it has no evidence. | no | — | 3 |
| G-085 | L5-C11 — Rendering preferences surface: subpixel and antialiasing switches, hinting, smoothing, variation, gamma, with a documented default | typography and effects | partial | [A4a settings](audit-capabilities-core.md#scrolling-and-settings): `RenderingSettings`, `DebugSettings` in `settings.rs`; [A4b glyph atlas](audit-capabilities-rendering.md#glyph-atlas-and-subpixel-positioning): grayscale only, `Nearest` sampler | EXTEND | Some switches exist. Which belong to the app, the theme, or the framework is undecided, and the default is undocumented. | maybe | G-014 | 6 |

### Testing and performance

| ID | Candidate | Area | Upstream status | Evidence | Class | Rationale | Upstreamable | Depends on | Phase |
|---|---|---|---|---|---|---|---|---|---|
| G-086 | L8-C04 — Turn the baseline metrics into budgets with tolerances, a recorded run per change, and a named hot path | testing and performance | partial | [A9 baseline](../performance/2026-11-26-upstream-baseline.md#results); [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing): `frame_stats.rs` prints p50/p95/p99 (`:221`) | EXTEND | Startup, latency, RSS, build time, binary size, and wakeups are measured. Tolerances, allocation counts, VRAM, and a true-idle figure are not. | yes | G-093, G-105 | 5 |
| G-087 | carried in — A true-idle example that asks for nothing, and the idle-wakeup measurement it makes possible | testing and performance | partial | [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing): the idle rule at `runner.rs:343`–`357`; `bench_pacing --linger` keeps asking for callbacks (L8-C04) | NEW | The plan carried this in from Phase 1: no idle figure exists, so an idle-wakeup budget cannot be set. | yes | G-086 | 5 |
| G-088 | L8-C05 — Gate a new dependency or optional feature by its measured build-time and binary-size cost, recorded in review | testing and performance | partial | [A9 build](../performance/2026-11-26-upstream-baseline.md#build-time) (149.1 s cold release), [A9 size](../performance/2026-11-26-upstream-baseline.md#binary-size) (27.1 MB `showcase`), [A1 features](audit-dependencies.md#features-and-optional-dependencies) | EXTEND | The figures exist; the gate does not. Kept as its own criterion per maintainer review C05, with variance from G-086. | yes | G-086 | 5 |
| G-089 | L8-C08 — Replay oracle for layout and paint that reruns the pure passes and compares the scene; persisted replay deferred | testing and performance | partial | [A6 oracles](audit-tests.md#test-oracles): self-consistency oracles (6 tests); `tests/incremental.rs` compares scenes | EXTEND | Share scene comparison and fault checks with G-065. Persisted replay waits for a concrete reproduction case, per the maintainer's disposition; the inputs it would need are listed in [Unresolved choices](#unresolved-choices), item 3. | yes | G-065 | 5 |
| G-090 | L1-C03 — One-way data flow within a frame, checked in debug builds: a write to a value an earlier stage read is reported | testing and performance | absent | [A4a signals](audit-capabilities-core.md#signals-and-reactivity): effects may write signals, caught only by the iteration guard; [A4a state machines](audit-capabilities-core.md#state-machines) | NEW | No checker exists, and whether a loop occurs on real screens is Unverified. Debug-only, so it costs no release frame. | maybe | G-046 | 6 |
| G-091 | L1-C14 — Introspection: the reactive graph's sources and sinks, why a value recomputed, and a per-phase frame timeline | testing and performance | partial | [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing): `PerfOverlay`, `PresentTrace`, `FrameRecord`; [A6 tests](audit-tests.md#test-oracles) | EXTEND | Frame and presentation traces exist; the reactive side does not, which is what a graph bug needs. | maybe | G-111 | 5 |
| G-092 | L1-C17 — Measure what eager memo creation costs, and make creation lazy only if a benchmark shows it | testing and performance | partial | [A4a signals](audit-capabilities-core.md#signals-and-reactivity): `memo` computes once at creation (`reactive.rs:571`, `run(id)`) | OPTIMIZE | A measurement first, per Benchmark-driven Development; laziness is conditional on it. | maybe | G-086 | 7 |
| G-093 | L3-C01 — Frame statistics split the wait into acquire, submit-to-GPU-start, and GPU-done-to-deadline, and count skipped refreshes per path | testing and performance | partial | [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing): `PresentTrace`, `FrameRecord`, `FrameRecord.flags` (`vsync.rs:36`) | EXTEND | Records exist with less resolution than the requirement needs. Additive reporting only. | maybe | G-111 | 5 |
| G-094 | L3-C03 — Resize acceptance test on each backend: frame and content together, no stale size, no temporary background, content follows the drag | testing and performance | partial | [A4c backends](audit-capabilities-platform.md#checklist); [A5 matrix](audit-platform-matrix.md#the-matrix); `present/iosurface.rs`, `dxgi.rs` | EXTEND | Needs a real device per platform, which is unresolved ([Unresolved choices](#unresolved-choices), item 16). | maybe | G-096 | 5 |
| G-095 | L3-C04 — A test pins the fixed-step spring's motion across frame intervals and long pauses | testing and performance | partial | [A4a scrolling](audit-capabilities-core.md#scrolling-and-settings): `tests/kinetic.rs::the_path_does_not_depend_on_the_frame_rate` is the precedent for scrolling | EXTEND | The same guarantee for motion is untested. | yes | — | 5 |
| G-096 | L3-C05 — Per-platform presentation trace: direct scanout versus composited, and input-to-photon latency | testing and performance | partial | [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing): `FrameRecord.flags`, `wp_presentation` timestamps | EXTEND | The flag is set where a platform reports it; no report distinguishes scanout from composited frames per platform. | yes | G-093 | 5 |
| G-097 | L4-C01 — Differential geometry cases for the supported flex features first, then block, percentage, and absolute placement, with a pixel-rounding allowance | testing and performance | partial | [A4a fixtures](audit-capabilities-core.md#taffy-test-fixtures): 813 usable fixtures, 749 without a font; `tests/flex_wrap.rs::same_as_chromium` (82 cases) | EXTEND | The harness and one oracle exist; block, percentage, and absolute layout have no oracle. | yes | — | 5 |
| G-098 | L4-C02 — Measure incremental layout work: visited nodes, real measurements, cache hits, reused placements per edit sequence | testing and performance | partial | [A4a layout](audit-capabilities-core.md#layout-engine): `Engine::compute` (`layout.rs:1422`), `MeasureCache`, `last_perform` | EXTEND | Equality with a full pass is proven; the work skipped is not measured. This row owns the visit, hit, and skip counters that G-065 reads. | yes | — | 5 |
| G-099 | L4-C04, I-19 — Relayout boundaries: a node declares whether its parent uses its size, whether constraints are tight, or whether it uses constraints only for its own geometry; static subtrees are fast paths | testing and performance | partial | [A4a layout](audit-capabilities-core.md#layout-engine): `same_layout` (`layout.rs:270`), `MeasureCache`, `last_perform` | EXTEND | The two candidates describe one mechanism. Conflicts Bounded Complexity: a new flag and invalidation rule per node, so R4 grills it with tests as the proof. | maybe | G-098 | 6 |
| G-100 | L4-C09, L8-C07 — Decide viewport-aware layout: build only visible children, or record that `content-visibility` plus renderer culling meets the requirement | testing and performance | partial | [A4b content visibility](audit-capabilities-rendering.md#content-visibility): `Visibility::check` (`visibility.rs:39`), `WAITS = 8`, scroll anchoring; `29`'s future work | EXTEND | The decision row for C07 for long documents: compare estimation and culling against full work on the 20,000-row scene. R4 moved lists, tables, trees and uniform grids to G-045 ([R4 decisions](#virtualization-2026-12-02)). | yes | G-065 | 4 |
| G-101 | L6-C04 — Verify accessibility event targets and user-visible results with keyboard and assistive technology on a native backend | testing and performance | absent | [A4c accessibility](audit-capabilities-platform.md#accessibility-api): no OS consumer; `tests/accessibility.rs` (7 tests) | EXTEND | Cannot exist before G-070. Then it is the end-to-end oracle for the bridge. | no | G-070 | 6 |
| G-102 | L6-C05 — Measure idle and active-watcher cost for a one-node change in a large tree | testing and performance | partial | [A4c accessibility](audit-capabilities-platform.md#accessibility-api): `tell_watchers` (`access.rs:371`), whole tree rebuilt and compared while watched | EXTEND | The cost is a known design choice with no measurement, and Pay for What You Use needs one. | yes | G-070 | 6 |
| G-103 | L2-C07 — Every GPU resource has a label, and a frame can be captured for a GPU debugger | testing and performance | partial | [A4b wgpu renderer](audit-capabilities-rendering.md#wgpu-renderer): debug output exists; resource labels Unverified | EXTEND | Debuggability of the renderer's only failure mode. Cheap, and it makes the other renderer rows investigable. | yes | G-111 | 5 |
| G-104 | L2-C08 — A CPU reference renderer behind a feature, so pixel tests draw without a GPU adapter | testing and performance | absent | [A4b GPU tests](audit-capabilities-rendering.md#tests-that-need-a-gpu-and-what-they-do-without-one): pixel tests skip and still report success without an adapter | NEW | Conflict Minimal Abstraction and Bounded Complexity: allowed behind a feature and for tests first. It is the precondition for GPU-free fidelity oracles. | no | G-106 | 4 |
| G-105 | L2-C11 — Benchmarks report frame-time tails (P95, P99, worst frame) on worst-case scenes | testing and performance | partial | [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing): `frame_stats.rs` (p50/p95/p99 at `:221`) | EXTEND | Tails exist in the reporter; worst-case scenes are not in the workload set. | yes | — | 5 |
| G-106 | L2-C13 — A test pins gamma-space blending, so a surface-format change cannot alter it unnoticed | testing and performance | absent | [A4b renderer](audit-capabilities-rendering.md#wgpu-renderer): non-sRGB `Bgra8Unorm`/`Rgba8Unorm` chosen in `configure_window` (`lib.rs:352`) | EXTEND | The behaviour is deliberate; the test is missing. Pixel suite exists, so EXTEND. | yes | — | 5 |
| G-107 | L2-C14 — A test looks for seams where antialiased shapes meet | testing and performance | absent | [A4b images](audit-capabilities-rendering.md#images-and-shapes-on-the-gpu-path): coverage store cleared when full (`path.rs`) | EXTEND | Seams are a fixed-function artefact of the coverage store; no test looks for them. | yes | G-104 | 5 |
| G-108 | L2-C15 — Report a surface's first frame separately from its steady state, with CPU and GPU time per frame | testing and performance | partial | [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing); [A9 windowed run](../performance/2026-11-26-upstream-baseline.md#windowed-wslg-llvmpipe-and-the-igpu) | EXTEND | Shader compilation and first rasterisation are inside the frame figure today. | yes | G-093 | 5 |
| G-109 | L5-C03 — Run the published UAX #14 and UAX #29 test files through the public layout path, plus the cases a pair file cannot express | testing and performance | partial | [A4a text](audit-capabilities-core.md#text-shaping): parley does line breaking and segmentation; no conformance files in the workspace | EXTEND | Taffy has a conformance corpus; text does not. Unicode version must be recorded with the result. | yes | G-084 | 5 |
| G-110 | I-50 — Concurrency reclamation and its verification scope (Kani, Miri, property tests, Loom, or Shuttle; state-machine models) | testing and performance | partial | [A4a signals](audit-capabilities-core.md#signals-and-reactivity): no threads, `Rc`/`RefCell` by design; [A6 oracles](audit-tests.md#test-oracles): 5 property tests; [decision log](../decisions/README.md#decisions-awaiting-confirmation): no Quint Connect | DEFER | A scope decision, not a behaviour. Valid once G-063 introduces completion races; the oracle choice belongs to the Phase 4 spikes. | no | G-063 | 4 |
| G-111 | I-51 — Measurement schema and metric definitions: per-OS meaning, conditions, and instrumentation cost | testing and performance | partial | [A9 baseline](../performance/2026-11-26-upstream-baseline.md#method); [A4b frame pacing](audit-capabilities-rendering.md#frame-pacing) | NEW | Metrics are printed in several formats with no shared definition, and RSS, working set, and VRAM are easy to conflate. | yes | — | 5 |
| G-112 | I-52 — Vectorized geometry for rectangle intersection, hit testing, color, and coordinates, only where measured | testing and performance | partial | [A4a layout](audit-capabilities-core.md#layout-engine): `distribute`, `RectI`; [A4a transforms](audit-capabilities-core.md#coordinate-transforms): `Affine::bounds_of` | DEFER | SIMD only where measured, per the blueprint's own condition and Pay for What You Use. | maybe | G-064 | 7 |

### Extensibility

| ID | Candidate | Area | Upstream status | Evidence | Class | Rationale | Upstreamable | Depends on | Phase |
|---|---|---|---|---|---|---|---|---|---|
| G-113 | L1-C08 — Inherited configuration with O(1) lookup and per-key subscription, replacing the single settings signal | extensibility | partial | [A4a settings](audit-capabilities-core.md#scrolling-and-settings): one thread-local `Signal<Settings>` in a root of its own, `update_settings` broadcasts via `channel::ui_channel` | EXTEND | One signal means every reader reruns when any setting changes. Per-key subscription is the fix, and it is internal. | maybe | G-058 | 6 |
| G-114 | L1-C09 — The reactive runtime behind its own boundary, with no dependency on the node tree, enforced by a check | extensibility | partial | [A1 module cycles](audit-dependencies.md#module-cycles); `reactive.rs` lives in core beside `tree.rs` | EXTEND | The rule is stated as a fitness function; the boundary is not there yet. | no | — | 3 |
| G-115 | L1-C10 — Layers use only the public API of the layer below; the core module cycle is a baseline that may not grow | extensibility | partial | [A1 crate layers](audit-dependencies.md#crate-layers), [A1 violations](audit-dependencies.md#upstream-layer-rules-against-the-code), [A1 module cycles](audit-dependencies.md#module-cycles) | EXTEND | The baseline is recorded; the ratchet is not. Architecture as Code needs the check. | maybe | — | 5 |
| G-116 | L1-C15 — A documented default application architecture (state in signals, logic in the model, one-way binding) in templates and the first examples | extensibility | partial | [A8 `02-reactivity-and-view.md`](audit-design-docs.md#02-reactivity-and-viewmd-the-reactive-system-and-the-view-builders) | EXTEND | Documentation and examples, no runtime change. It is the on-ramp that keeps the public API small. | maybe | G-118 | 6 |
| G-117 | L1-C16 — Key bindings as shortcut values attached to nodes, with enabled state, and one source for the shortcut text shown in menus, tooltips and assistive technology. Undo history is the application's | extensibility | partial | [A4a selection](audit-capabilities-core.md#selection-editing-and-ime): `Step`/`UNDO_STEPS` (`editor.rs:1008`), `Snapshot` (`edit.rs:40`); key events bubble from the focused node (`ui.rs:1807`) and `Modifiers::primary` exists (`event.rs:61`), but md3e menu shortcut text is a free string (`menu.rs:49`) | NEW | R4 split the row: bindings and enabled state are the framework's, undo is not ([R4 decisions](#commands-and-key-bindings-2026-12-03)). Four users already handle shortcuts on their own: text editing, code, PDF and md3e menus. | maybe | — | 6 |
| G-118 | I-17 — Public API tiers (high-level, extension, low-level, private), stability categories, and update contracts | extensibility | partial | [A4a node tree](audit-capabilities-core.md#node-tree) and [A4a layout](audit-capabilities-core.md#layout-engine): public Rust APIs only; no tier map; `doc(hidden)` is not privacy | NEW | Controlled Public API has no machine-readable tiers, and an extension story needs them before design kits exist. | no | — | 3 |
| G-119 | I-18 — Machine-readable API specification generated from rustdoc, kept in step with the public API in CI | extensibility | absent | [A1 counts](audit-dependencies.md#external-dependency-counts); rustdoc and doctest only | NEW | Nothing generated. Only worth building after G-118 defines the tiers. | no | G-118 | 5 |
| G-120 | I-27 — Platform capability contract and matrix: verified capability, exposure, and a correct fallback per OS | extensibility | partial | [A5 matrix](audit-platform-matrix.md#the-matrix), [A4c abstraction](audit-capabilities-platform.md#the-platform-abstraction): `PlatformRequest` (22), `WindowEvent` (22), `Host` 52 methods, `Platform` 14 | NEW | Features are compiled per backend, not detected and reported. A capability contract costs one request, one event, and up to four backends. | maybe | G-009 | 3 |
| G-121 | I-28 — Multi-window positioning, child windows, embedding, clipboard, drag and drop across windows, and power states | extensibility | partial | [A4c multi-window](audit-capabilities-platform.md#multi-window): `open_window` (`window.rs:966`), `spawn_window` (`:999`); no position API, no arbitrary child windows; [A4c DnD](audit-capabilities-platform.md#drag-and-drop): Windows has no OS DnD | DEFER | New work per backend with no requirement behind it yet. The typed cross-window drag is the part G-043 needs. | maybe | G-120 | 6 |
| G-122 | I-30 — Feature matrix and exclusion guarantees: unused features cost nothing at run time or in the artifact | extensibility | partial | [A1 features](audit-dependencies.md#features-and-optional-dependencies); `Cargo.toml` features per crate | EXTEND | Features exist; the guarantee and its per-configuration test do not. Account for Cargo's additive unification. | maybe | G-118 | 5 |
| G-123 | I-31 — Build-time specialisation and AOT: static style resolution, preconstructed subtrees, shader precompilation, LTO, PGO | extensibility | absent | [A4b renderer](audit-capabilities-rendering.md#code-against-the-design-documents): `shader_cache.rs` precompiles on DX12 only | DEFER | Statically decidable work moving to build time is a design change with no measurement yet. Uses the P4 build-time spike. | no | G-122 | 4 |
| G-124 | I-33 — External asset and tool integration contracts: styles and tokens, primitives, states, events, accessibility, motion through public APIs | extensibility | partial | [A8 design documents](audit-design-docs.md#open-items-in-07-roadmapmd); extension crates `anti-webui-code`, `anti-webui-markdown`, `anti-webui-pdf` exist | EXTEND | Extension crates exist and use public APIs; a contract that generated code and kits can rely on does not. | no | G-118, G-119 | 6 |

## Merges and shared contracts

Seven sources were merged into a row that owns the whole contract. Each merge is a decision for the maintainer to check, not a silent reduction.

| Row | Merged sources | Why one row |
|---|---|---|
| G-050 | L2-C01, L8-C03, I-07 | A byte budget without a class model cannot be tested, and the literature candidate, the L8 candidate, and the intake row ask for the same accounting. Maintainer review C03 already folds L8-C03 into L2-C01. |
| G-045 | I-45, L1-C07 | "Create nodes on demand" and "virtualize lists, grids, and trees" are one engine with one item-provider contract. Splitting them would duplicate the acceptance criteria. |
| G-075 | L2-C02, I-26 | Retention on spill, sharing across windows, paging, and R8 coverage are one capacity policy. Two rows would set two budgets for one atlas. |
| G-070 | L6-C01, I-29 | One native bridge. I-29's other half (accessibility on by default) is a constitution clause and routes to R5, so it is not in this row. |
| G-100 | L4-C09, L8-C07 | Maintainer review C07 names L4-C09 as the decision row for the `content-visibility` measurement. |
| G-099 | L4-C04, I-19 | Layout boundaries and static-subtree fast paths are one declaration with one invalidation rule. |
| G-041 | L8-C06 alone | No merge: the measurement is kept and the handler-table replacement is deferred inside the same row, per C06. |

Two rows deliberately keep separate halves of one topic, because the decisions are independent:

- **G-008 and G-050**: what a layer may retain (policy) and how many bytes everything may use (accounting). A budget cannot be set before the policy exists, and the policy is testable without a total.
- **G-045 and G-100**: the engine's provider contract and the layout decision whether to participate in virtualization at all. The decision can be "no" while the engine still serves lists.
- **G-053 and G-054**: the lifetime-based allocation design and the allocator comparison. The comparison is deferred; the design is not.

## Crosswalk

Every source candidate resolves to exactly one row. A row whose Candidate cell lists more than one source is a merge from the [merge list](#merges-and-shared-contracts).

### R1 candidates

| Source | Row | Source | Row | Source | Row |
|---|---|---|---|---|---|
| L1-C01 | G-001 | L1-C02 | G-033 | L1-C03 | G-090 |
| L1-C04 | G-046 | L1-C05 | G-047 | L1-C06 | G-048 |
| L1-C07 | G-045 | L1-C08 | G-113 | L1-C09 | G-114 |
| L1-C10 | G-115 | L1-C11 | G-008 | L1-C12 | G-049 |
| L1-C13 | G-034 | L1-C14 | G-091 | L1-C15 | G-116 |
| L1-C16 | G-117 | L1-C17 | G-092 | L2-C01 | G-050 |
| L2-C02 | G-075 | L2-C03 | G-022 | L2-C04 | G-023 |
| L2-C05 | G-005 | L2-C06 | G-024 | L2-C07 | G-103 |
| L2-C08 | G-104 | L2-C09 | G-051 | L2-C10 | G-025 |
| L2-C11 | G-105 | L2-C12 | G-076 | L2-C13 | G-106 |
| L2-C14 | G-107 | L2-C15 | G-108 | L3-C01 | G-093 |
| L3-C02 | G-066 | L3-C03 | G-094 | L3-C04 | G-095 |
| L3-C05 | G-096 | L3-C06 | G-026 | L3-C07 | G-027 |
| L4-C01 | G-097 | L4-C02 | G-098 | L4-C03 | G-028 |
| L4-C04 | G-099 | L4-C05 | G-073 | L4-C06 | G-029 |
| L4-C07 | G-030 | L4-C08 | G-031 | L4-C09 | G-100 |
| L4-C10 | G-032 | L5-C01 | G-036 | L5-C02 | G-037 |
| L5-C03 | G-109 | L5-C04 | G-079 | L5-C05 | G-080 |
| L5-C06 | G-081 | L5-C07 | G-038 | L5-C08 | G-082 |
| L5-C09 | G-083 | L5-C10 | G-084 | L5-C11 | G-085 |
| L6-C01 | G-070 | L6-C02 | G-071 | L6-C03 | G-035 |
| L6-C04 | G-101 | L6-C05 | G-102 | L6-C06 | G-072 |
| L7-C01 | G-039 | L7-C02 | G-067 | L7-C03 | G-040 |
| L7-C04 | G-068 | L8-C01 | G-064 | L8-C02 | G-065 |
| L8-C03 | G-050 | L8-C04 | G-086 | L8-C05 | G-088 |
| L8-C06 | G-041 | L8-C07 | G-100 | L8-C08 | G-089 |

### Blueprint intake rows

| Source | Row | Source | Row | Source | Row |
|---|---|---|---|---|---|
| I-01 | G-003 | I-02 | G-004 | I-03 | G-006 |
| I-04 | G-007 | I-05 | G-010 | I-06 | G-011 |
| I-07 | G-050 | I-08 | G-052 | I-09 | G-053 |
| I-10 | G-054 | I-11 | G-055 | I-12 | G-056 |
| I-13 | G-057 | I-14 | G-077 | I-15 | G-058 |
| I-16 | G-002 | I-17 | G-118 | I-18 | G-119 |
| I-19 | G-099 | I-20 | G-042 | I-21 | G-043 |
| I-22 | G-044 | I-23 | G-059 | I-24 | G-069 |
| I-25 | G-078 | I-26 | G-075 | I-27 | G-120 |
| I-28 | G-121 | I-29 | G-070 | I-30 | G-122 |
| I-31 | G-123 | I-32 | G-074 | I-33 | G-124 |
| I-34 | G-009 | I-35 | G-012 | I-36 | G-014 |
| I-37 | G-015 | I-38 | G-016 | I-39 | G-017 |
| I-40 | G-018 | I-41 | G-019 | I-42 | G-020 |
| I-43 | G-021 | I-44 | G-013 | I-45 | G-045 |
| I-46 | G-060 | I-47 | G-061 | I-48 | G-062 |
| I-49 | G-063 | I-50 | G-110 | I-51 | G-111 |
| I-52 | G-112 | — | — | — | — |

The remaining intake rows create no product candidate, by design: `R5:*` clauses, `R6:NG-01`–`NG-20`, `P3:*`, `P4:*`, `P5:*`, `ADR:*`, and the `ROADMAP:blueprint` mapping are homes for the same sources, not new behaviours. Their routing stays in the [intake](blueprint-intake.md#8-mapping); this file records only that the behaviour half of each is here or in the companion.

A blueprint section number resolves in two hops: the intake's [mapping](blueprint-intake.md#8-mapping) gives the section's `I` rows, and the table above gives each `I` row its `G` row. Sections that create no `I` row are the process and scope ones named in the paragraph above.

## REPLACE and DROP decisions

No row is classified REPLACE or DROP, and no new ADR is proposed by this file.

- **No REPLACE.** Reuse Before Rewrite requires evidence for every rewrite, and no audit shows an upstream mechanism failing in a way that a rewrite would fix. The rejected replacements are already non-goals: a Zig port (R6:NG-08), an allocator or hash function from scratch (R6:NG-09), one cache algorithm for everything (R6:NG-10), a retained texture per node (R6:NG-11), a general-purpose GPU abstraction (R6:NG-09). Replacing decoders or GPU APIs by library name is R6:NG-17.
- **No DROP.** Every source candidate either states a contract worth having or routes to a non-goal. Several rows look like exclusions but are not: G-073 (no visual-only `order`) adds a test and a guard, G-027, G-032, and G-084 keep what exists, and G-029 and G-030 defer a decision rather than decline it.
- **Deferred replacements.** Two rows contain a replacement that is deliberately not proposed yet: G-041's typed handler table (per maintainer review C06) and G-010's renderer boundary (conditional on G-009, with completion rules from G-063). If either becomes a replacement rather than an extension, it takes an ADR with the measurement that justifies it.

A future REPLACE or DROP needs an ADR in [the decision log](../decisions/README.md); the template's rule is not waived here.

## Decisions applied

| Decision | Source | How this file applies it |
|---|---|---|
| L8 dispositions C01–C08 | [Maintainer review of R2 options](literature-performance.md#maintainer-review-of-r2-options), Proposed 2026-12-01; selection pending | C01 → G-064 (OPTIMIZE, fields first). C02 → G-065 (EXTEND, counters shared with G-098). C03 → G-050 (one budget row). C04 → G-086 (reuse tails, add allocation and idle). C05 → G-088 (separate criterion). C06 → G-041 (measure; handler table deferred). C07 → G-100 (L4-C09 is the decision row). C08 → G-089 (share with G-065; persisted replay deferred). |
| Persisted replay is settled separately | Handoff, 2026-12-01 | G-089 is EXTEND for the shared harness and DEFER for persisted replay; the inputs it would need are named in [Unresolved choices](#unresolved-choices), item 3. |
| taffy is a differential-testing oracle, never the layout engine | [Decision log](../decisions/README.md#decisions-awaiting-confirmation), maintainer 2026-11-25 | G-030's grid spike and G-097's harness use the fixtures as oracles only; no row proposes taffy as an engine. |
| Pull requests upstream need approval, and whether to send any is open | [Decision log](../decisions/README.md#decisions-awaiting-confirmation) | The Upstreamable column says what could be offered, never that it will be; `no` marks fork-only work. |
| Editing upstream-owned files is undecided | [Decision log](../decisions/README.md#decisions-awaiting-confirmation) | Almost every EXTEND and OPTIMIZE row acts on upstream-owned `src/`, tests included. [Unresolved choices](#unresolved-choices), item 11, names this as the gate on the whole set. |
| Officially supported platforms are Windows, macOS, and Linux as equals; the order of manual verification is open | [Decision log](../decisions/README.md#decisions-awaiting-confirmation) | G-094, G-101, G-096 need a real device per platform and are marked accordingly. |
| Quint Connect is not used | [Decision log](../decisions/README.md#decisions-awaiting-confirmation), [evaluation](candidate-test-oracles-and-model-checking.md) | G-110 names Kani, Miri, property tests, Loom, or Shuttle and state-machine models, not Quint Connect. |
| Blueprint S/A/B labels are priority only | [Intake](blueprint-intake.md#2-item-model) | No class, phase, or dependency is taken from a label. |
| The blueprint's upstream figures are not specifications | [Intake](blueprint-intake.md#8-mapping) | Evidence cites the audits at the pinned SHA, not §3's reported figures; where a figure mattered (startup, binary size, build time) the A9 baseline is cited. |
| R1 files are accepted topic by topic | [Plan](phase-2-plan.md#exit-criteria-for-r1) | All eight reviews still say "ready for maintainer review", so every class here is Proposed. See [Unresolved choices](#unresolved-choices), item 1. |

## Carried in from Phase 1

The [plan](phase-2-plan.md#carried-in-from-phase-1) carried three items into R2:

- **Oracle-first verification** (Kuniwak): routed to R5 as a constitution clause with a check, and to the OpenSpec change workflow. The tool-level checks are Phase 4 spikes named in the [oracle evaluation](candidate-test-oracles-and-model-checking.md), with the change-level obligation recorded in G-148.
- **Officially supported platforms**: G-149 was settled in R4 ([P1–P10](#supported-platforms-2026-12-02)) and goes to R5, per the plan. This file only marks the rows that need a device (G-094, G-096, G-101).
- **A true idle measurement**: recorded as G-087, a precondition for G-086's idle-wakeup budget.

## R3 evidence for open choices

The following checks are Proposed. The linked comparisons trace the mechanisms at pinned revisions. Performance and device acceptance require fork measurements.

| Existing candidates | Evidence and proposed acceptance check |
|---|---|
| G-045, G-100 | Count row construction, mounting, reuse, layout and painting independently. Scroll a focused field and a selection endpoint outside the viewport and back. Record overscan and recycling settings. [Rune](competitor-rune.md), [Makepad](competitor-makepad.md), [Slint](competitor-slint.md), [Xilem](competitor-xilem.md) |
| G-001, G-002, G-046, G-065 | Change an explicit cache version, a tracked state value and a context input separately. Check which subtree rebuilds and compare its output with a fresh render. [Rune](competitor-rune.md), [GPUI](competitor-gpui.md) |
| G-027, G-087 | Submit an earlier deadline during a pending wait, then a later deadline. Record OS wakeups, frame requests and actual draws per backend, including an idle window. [Iced](competitor-iced.md), [GPUI](competitor-gpui.md) |
| G-042, G-094 | Record the scale received from the host, application zoom, input coordinates and physical paint bounds on a fractional-scale display. [egui](competitor-egui.md), [Slint](competitor-slint.md) |
| G-070, G-101, G-102 | Check build defaults, tree creation on client activation, action delivery and deactivation separately on each supported desktop. [Xilem](competitor-xilem.md), [Rune](competitor-rune.md), [Slint](competitor-slint.md) |

## R4 decisions

Each subsection records one R4 session. The maintainer made every decision listed. Each decision that draws on another framework names the source file's licence class from [ADR-0008](../decisions/0008-licence-classes-for-ideas-and-code-from-other-frameworks.md).

### Virtualization (2026-12-02)

Settles [unresolved choice 8](#unresolved-choices) for G-045 and narrows G-100.

| # | Decision | Informed by (class) |
|---|---|---|
| V1 | Lists, table rows, trees as flattened rows, and uniform grids do not materialize rows outside the kept range. This is required for G-045. Long documents keep upstream `content-visibility` (G-100), and G-100's measurement decides whether that is enough. Masonry is DEFER. | Xilem `VirtualScroll` (B), Slint `update_visible_instances` (C), Makepad `PortalList` (A), Rune `virtual_rows` (A) |
| V2 | Rows that contain the focus, either selection endpoint, an IME composition, or a pointer capture or drag stay materialized when scrolled out. They are not painted and not hit-tested, and they stay in the accessibility tree. Their number is the upper bound on rows kept outside the window. | Rune builds such rows without mounting them (A); upstream treats the same set as relevant ([A4b](audit-capabilities-rendering.md#content-visibility)) |
| V3 | Transient row state, such as a nested scroll offset or an unsent text draft, lives in a store keyed by the row key and is restored when the row is rebuilt, not kept alive by keeping the row. | — |
| V4 | The application supplies a stable key per row. An index alone does not identify a row. | Xilem routes messages by index and notes that this is not generation-safe (B) |
| V5 | Recycling is not required. It is a DEFER optimization that waits for a measurement showing construction cost matters. | Makepad's opt-in pool (A) |
| V6 | Unmaterialized rows are estimated from measured rows, and replacing an estimate keeps the visible place through upstream's `anchor_in` mechanism. No second anchoring mechanism is added. | Upstream `visibility.rs`; Xilem and Slint estimate from measured extents (B, C) |
| V7 | Overscan is a configurable value recorded with every measurement. Its default matches upstream's relevance box: half the viewport on each side. | Upstream `visibility.rs` |
| V8 | Assistive technology receives the total row count and each row's position, unmaterialized rows included. A request to scroll to a row materializes it. | Xilem leaves virtual-list accessibility undesigned (B) |
| V9 | The provider is synchronous: count, key, and a row builder. Asynchronous loading is expressed by the application returning keyed placeholder rows. No framework fetch protocol is added until a user needs one. | Xilem's single in-flight fetch (B) |
| V10 | Acceptance for G-045 and G-100: on the 20,000-row scene, count row construction, mounting, layout and painting separately, and scroll a focused field and a selection endpoint out of the viewport and back with their state kept. Record overscan and recycling settings with the result. R6 takes this as a scenario. | Proposed check in [R3 evidence](#r3-evidence-for-open-choices) |

### Effect scheduling (2026-12-02)

Settles G-046. [ADR-0009](../decisions/0009-signal-writes-only-mark-and-effects-run-at-the-frame-update.md) records the choice and its alternatives.

| # | Decision | Informed by (class) |
|---|---|---|
| E1 | A signal write only marks. Every effect, whether it updates the document or reaches outside it, runs in one queue at the start of `Ui::update`, in upstream's depth order and without glitches. | L1-C04; GPUI flushes effects after `App::update` (B) |
| E2 | No public synchronous flush. Imperative requests that depend on a fresh write, such as `scroll_into_view` and focus moves, are queued and applied in the update after the drain, as upstream already does for focus and accessibility actions. Tests advance by calling `update`. | Upstream `apply_pending_focus`, `do_access_actions` |
| E3 | Effects run before layout. Work that reads layout goes in post-layout reports such as `on_resized` and `on_scrolled`. Writes made there are drained in the same update within upstream's four-round bound, so no frame shows stale state. | Upstream `update_layout_and_reports` (`ui.rs:347`) |
| E4 | A write wakes an idle window only when it marks the window's first effect, a clean-to-dirty change. Further writes before that frame, writes during the drain, and writes with no observer do not wake it. | GPUI's wake hook (B) |
| E5 | Writes inside an effect are drained in the same pass, in depth order, until it settles. The iteration bound stays. What happens at the bound belongs to G-047, and detecting a write to a value an earlier stage read belongs to G-090. | Upstream `flush` |
| E6 | A thread with no window drains its effects when the outermost runtime call returns, as `batch` does now. | Upstream `batch` |
| E7 | Acceptance: N writes between frames run each affected effect once at the next update; no effect runs inside a write, counted in debug builds; the outcomes of upstream's ten reactive tests hold when checked after `update`; an idle window wakes once per clean-to-dirty change; a write from a post-layout report shows in the same frame; and a channel-burst workload records effect runs and time per frame before and after. The first five become tests; the last goes to R6 and a Phase 4 measurement. | — |

### Supported platforms (2026-12-02)

Settles G-149 for R5. The maintainer's devices are one Windows 11 laptop and WSL2 on it, with limited storage. No Mac and no native Linux machine are available.

| # | Decision |
|---|---|
| P1 | Support has two tiers. Tier 1: CI builds and tests with a software GPU, and a fixed real-device check at each phase completion and before each release. Tier 2: CI only. Windows, macOS and Linux all aim at Tier 1, and each platform's current tier is recorded. |
| P2 | Current tiers: Windows can reach Tier 1 on the maintainer's laptop. macOS and Linux are Tier 2 until a device is available ([unresolved choice 16](#unresolved-choices)). |
| P3 | Linux Tier 1 targets, once a device exists: Wayland on GNOME (Mutter), KDE (KWin) and one wlroots compositor (Sway), and plain Xorg. XWayland and other compositors are Tier 2. |
| P4 | WSLg runs are recorded as smoke checks and never count as Linux Tier 1 evidence: they have no `/dev/dri`, so the dmabuf path and real compositors are not exercised ([A5](audit-platform-matrix.md#the-matrix)). Heavy matrix checks run in CI, not in local WSL. |
| P5 | Tier 2 includes running upstream's harness-free real-window programs on GitHub runners in Phase 5: `macos` and `macos_spawn` on macOS, `windows` on Windows. Whether a runner session can open windows is Unverified until the first job. This does not replace Tier 1: no real display, trackpad or Japanese input is exercised. |
| P6 | Minimums: Windows 11 only, x86_64 Tier 1 and aarch64 Tier 2. macOS, the latest three major versions on Apple Silicon only. Linux, x86_64 Tier 1 and aarch64 Tier 2, from a stated glibc version chosen in Phase 5 from the CI image. |
| P7 | Releases before 1.0 and phase boundaries are not blocked by a missing Tier 1 check. Release notes state each platform's verification level instead. 1.0 ships only when all three platforms are Tier 1. |
| P8 | The Windows real-device check: run `cargo test -p anti-webui-app --test windows` and open `showcase` with `ANTIWEBUI_PERF_OVERLAY=1`, recording the adapter, the display scale and the presenter. G-094's resize check and G-101's accessibility check join the list when they exist. |
| P9 | `anti-webui-wayland-shell` is a by-product. It is outside the support promise, the fork adds no requirements or tests for it, and CI only keeps it building. |
| P10 | iOS, Android and the web (wasm) are out of scope. R6 records them as non-goals. |

### Writing direction (2026-12-02)

Settles [unresolved choice 5](#unresolved-choices) and separates G-080 from G-029. Upstream already names alignment logically (`JustifyContent` and `AlignItems` use `Start` and `End`, and `TextAlign` has both `Start`/`End` and `Left`/`Right`); only box sides are physical (`Edges<T>` in `src/anti-webui-style/src/types.rs:50`; Confirmed).

| # | Decision |
|---|---|
| W1 | The fork's contracts and public layout API use logical names (start and end) from the start, and only left-to-right is implemented for now. Right-to-left layout is added later as implementation, without breaking the API. How the fork renames or aliases upstream's physical names is decided in the Phase 3 API design. |
| W2 | Logical names cover box sides (margin, padding, border, inset), the flex row direction, alignment, the default text alignment, and the scroll origin. Coordinates, transforms, pointer positions, shadow offsets and window edges stay physical, as in G-042. |
| W3 | Physical side names stay available next to the logical ones, as `TextAlign::Left` and `Right` do, for parts that must not mirror, such as a playback scrubber or a chart axis. The logical names are the default. |
| W4 | No `direction` setting exists until right-to-left is implemented. A setting that accepts only `ltr` is not added. |
| W5 | Vertical writing (`writing-mode: vertical-rl`) is out of scope before 1.0 and DEFER, not DROP. Whether parley supports vertical text is Unverified and becomes a Phase 4 check. |
| W6 | Paragraph base direction (G-080) is required regardless of layout direction: a style field with `auto`, `ltr` and `rtl`, defaulting to `auto`, so right-to-left text displays correctly in a left-to-right UI. Parley's missing UAX #9 rule L1 is recorded as a known limitation. |
| W7 | Acceptance. G-029: the Phase 3 API review checks that fork-public layout API names box sides and axes logically, replaced by a machine check on public names once the API exists. G-080: a subset of UAX #9's `BidiCharacterTest.txt` passes with base direction `auto`, `ltr` and `rtl`, and cases that fail because of L1 are listed as known failures. The 51 `direction` taffy fixtures stay the acceptance for right-to-left layout when it is implemented. |

### Fonts (2026-12-02)

Settles the size-budget half of [unresolved choice 6](#unresolved-choices) and records CJK as a requirement. Whether the framework ships an official font stays open as [unresolved choice 17](#unresolved-choices). Upstream state, Confirmed: `anti-webui-core` embeds no font and uses system fonts through fontique, with metric stand-ins (`STAND_INS`, `src/anti-webui-core/src/text/mod.rs:39`) and per-script fallback (`prepare_fallbacks`); `anti-webui-md3e` embeds RobotoFlex (1.7 MB, OFL-1.1) behind its default feature `bundled-fonts`; `anti-webui-math` embeds KaTeX fonts (532 KB); `anti-webui-symbols-outlined` holds 18 MB of per-symbol font files in source; `showcase` is 27.1 MB ([A9](../performance/2026-11-26-upstream-baseline.md#binary-size)).

| # | Decision | Informed by (class) |
|---|---|---|
| F1 | `anti-webui-core` and `anti-webui-app` embed no font and use the system's fonts. This records the current state as provisional; F8 decides whether the framework ships a font. | Upstream; Makepad's bundled font sets are not adopted by default ([R3](competitor-makepad.md)) (A) |
| F2 | Fonts are embedded only by a design kit or a dedicated crate, behind a Cargo feature. A kit whose look depends on its font may enable the feature by default; md3e's `bundled-fonts` stays on by default. | Upstream md3e; egui's separate `epaint_default_fonts` crate (A) |
| F3 | When the system has no font for a script, the framework does not fill the gap with an embedded font, provisionally until F8. The missing-glyph behaviour is documented and tested under G-083, and applications are told to add fonts with `register_font`. | — |
| F4 | Layout and image-comparison tests register pinned fixture fonts and never take expected results from system fonts. Fixture fonts are test-only and outside the size budget. | Upstream tests already load RobotoFlex with `include_bytes!`; GPUI's pinned font fixture note ([R3](competitor-gpui.md)) (B) |
| F5 | Fonts add zero bytes to core and app. A pull request that adds a font-embedding feature or crate records the binary-size delta it causes, with and without the feature, under G-088. The absolute budget in MB is set in Phase 5 with G-086 from those deltas. | — |
| F6 | Every embedded font has its licence text beside the file and a compound SPDX expression in its crate's manifest, such as `(MIT OR Apache-2.0) AND OFL-1.1`. md3e and math currently declare `MIT OR Apache-2.0` only (G-127). Collecting notices for distributed apps stays G-125. | egui `epaint_default_fonts` manifest (A) |
| F7 | The UI behaves as intended with whatever font the application chooses. Neither the framework nor a design kit assumes one font's metrics. | — |
| F8 | Whether the framework ships an official font, and in which crate, is [unresolved choice 17](#unresolved-choices). One candidate is to make the F4 fixture font the official font, so that the font the tests check is the font that ships. | — |
| F9 | CJK is supported natively: on Tier 1 platforms, Chinese, Japanese and Korean text displays, edits and composes through the IME correctly with system fonts alone, and Han glyphs are chosen by the run's language (ja, zh, ko) through G-081's language half. Default UAX #14 line breaking applies to CJK; the configurable policy surface stays G-079. Vertical writing stays W5. | — |
| F10 | Phase 4 checks whether `anti-webui-symbols-outlined` drops unused symbols at link time, by measuring an example that uses one symbol against one that uses none. If it does not, that is a G-088 finding. | — |
| F11 | Acceptance. Machine check: core and app contain no font files and no `include_bytes!` of a font outside tests. Layout and image tests run on pinned fonts only. Layout invariants (no overflow, no clipping, aligned baselines) hold with two pinned fonts of different metrics, one of them a CJK font, likely a subset to keep the repository small; image expectations use one font. A pull request that adds an embedded font records its size delta and its licence and SPDX. The first three become R6 scenarios; the last two are pull-request review checks. | — |

### Image I/O and external frames (2026-12-02)

Settles [unresolved choice 10](#unresolved-choices) for G-018, G-013 and G-126, and draws the framework's responsibility boundary for media. Upstream state, Confirmed: the facade `anti-webui` enables `video`, `pdf`, `markdown`, `math` and `code` as features over separate crates; core always compiles `image` with PNG, JPEG, GIF and WebP (`Cargo.toml:74`), while SVG sits behind the default features `svg` and `svg-text`; `ImageSource::Pixels` accepts RGBA from the application; `VideoFrame`, `VideoStream` and `VideoBackend` live in core, but `set_video_backend` is `#[doc(hidden)]` and holds one URL-and-MIME backend per thread, so no public path exists for external frames; FFmpeg loading defaults to `VideoLibraries::Any` (`src/anti-webui-core/src/video.rs:43`). The pdf, markdown, math and code crates depend on `anti-webui-core` only, and md3e on the facade (Confirmed).

| # | Decision |
|---|---|
| I1 | Three layers. The framework (core, renderer, app) owns the display layer: display-size decode (G-018), atlases and tiling (G-020), pools and asynchronous upload (G-021), budgets (G-050), glyph and shaping caches (G-075, G-078), damage (G-003), virtualization (G-045), and zero-copy frame import. First-party components (video, pdf, markdown, math, code, md3e) are applications of the framework shipped as optional crates. Applications use both. The framework does not own the production layer: decoding, typesetting, parsing, recording or transmitting content. |
| I2 | Types and contracts (input limits, frame timing, traits) live in core. Decoders and frame sources that pull in large dependencies live in separate crates, enabled through facade features. |
| I3 | Raster formats become one feature each (such as `image-png`), all four on by default, so an application can drop formats it does not use. The size saved is measured in Phase 4 under [F5](#fonts-2026-12-02). Editing the manifests waits for [unresolved choice 11](#unresolved-choices). |
| I4 | Formats beyond PNG, JPEG, GIF and WebP (AVIF, HEIC, JPEG XL, TIFF) are not added in-tree. Applications decode them and pass `ImageSource::Pixels`. No public decoder registry is added until a second user needs one. |
| I5 | G-013's external frame entry becomes a public core API on top of `VideoFrame`: per-frame presentation time, a latest-wins rule that drops late frames, a bounded queue, and cancellation. Audio–video sync, playback buffering, seeking and recording stay outside it. The FFmpeg path in `anti-webui-video` is rebuilt as the entry's first user, replacing the hidden backend hook. |
| I6 | The fork builds no camera or screen-capture crate before 1.0; R6 records them as non-goals. The entry (I5) is the promise; sources belong to applications or other crates. |
| I7 | Limits on untrusted image input (dimensions, pixel count, concurrent decodes) are a core contract that applies whichever crate decodes, on by default, and an application may relax them. |
| I8 | FFmpeg loading defaults to `VideoLibraries::LgplOnly`. Accepting a GPL build (`Any`) is an explicit application choice. This settles G-126's default. |
| I9 | First-party components get no new production-layer features from the fork (no new formats, no PDF editing features). They must reach the screen only through the framework's public API and display-layer mechanisms, so every budget, cache, tile and virtualization rule covers them. Whether they become R6 non-goals stays [unresolved choice 12](#unresolved-choices). |
| I10 | Acceptance. A machine check runs `cargo tree` on core, app and the facade with default features off and finds no decoder or frame-source dependency. Disabling a format feature makes that format fail with a defined error. Images over the dimension or pixel limit are refused before decoding, tested per format with synthetic input. Synthetic frames through the I5 entry show late frames dropped and the queue never above its bound. Default settings never load a GPL FFmpeg. Opening a large PDF and a long Markdown document reports their images, textures and shaping results in the G-050 budget, and the gap between the budget and process memory is explained. The first check becomes an R6 scenario; the rest are tests from Phase 4, the last one after G-050's shape exists in Phase 3. |

G-020 and G-021 are renderer internals with no distribution choice, so this session does not change them.

### Commands and key bindings (2026-12-03)

Settles [unresolved choice 7](#unresolved-choices) for G-117. The evidence is the "Commands and key bindings" section added to each competitor report: [GPUI](competitor-gpui.md#commands-and-key-bindings), [Slint](competitor-slint.md#commands-and-key-bindings), [Iced](competitor-iced.md#commands-and-key-bindings), [egui](competitor-egui.md#commands-and-key-bindings), [Xilem](competitor-xilem.md#commands-and-key-bindings), [Makepad](competitor-makepad.md#commands-and-key-bindings), [Rune](competitor-rune.md#commands-and-key-bindings). Across the seven, the framework nearly always owns the primary modifier, native shortcut text, focus-path key dispatch and enabled state on menu items, and nearly always leaves undo history, remapping, command palettes and command registries to the application. Upstream is retained mode: key listeners sit on nodes and run from the focused node outwards, skipping disabled nodes (`src/anti-webui-core/src/ui.rs:1807`; Confirmed). Every decision below assumes that model.

| # | Decision | Informed by (class) |
|---|---|---|
| C1 | G-117 splits in two: key bindings with enabled state belong to the framework; undo history does not. | — |
| C2 | No general undo manager. Text editing keeps its history inside core and the PDF component keeps its own; grouping edits into one undo step follows the application's data (G-116), so undo is the application's responsibility. No row is added for it. | Six of seven frameworks have none; egui's `Undoer` snapshots whole states, an immediate-mode design (A) |
| C3 | The framework owns a shortcut value type: written with the primary modifier, rendered as each platform's text (`Ctrl+S`, `⌘S`), and parsed from a settings string such as `mod+shift+p`. A key binding is attached to a node and holds keys, an enabled state held in a signal, and a handler. No named action type and no application-wide registry are added. | Slint `KeyBinding` (C, ideas only); Rune `Keybind` (A) |
| C4 | Menu items, tooltips and the shortcut text exposed to assistive technology are derived from the same binding value, never a separate string. A menu item refers to the binding's value and enabled state. | GPUI menus look shortcuts up from the keymap (B); Makepad documents the string split as a problem (A); Rune `shortcut_hint` (A) |
| C5 | Remapping shortcuts and command palettes are the application's. The framework stops at C3's parsing and rendering and ships no recorder or palette component. | Only Makepad ships them, as opt-in widgets (A) |
| C6 | Key capture from the outside in is DEFER until a user needs it. Bubbling lets the innermost node win, which already gives a focused text field its own `Ctrl+Z`. | GPUI, Slint and Rune have capture (B, C, A) |
| C7 | A native macOS application menu bar is the framework's responsibility, built once macOS reaches Tier 1 ([P2](#supported-platforms-2026-12-02)). C4's shape lets menus be added later without rework. | GPUI, Slint, Makepad and Rune have one (B, C, A, A) |
| C8 | Overlapping bindings: between different nodes the one nearer the focus wins, as bubbling does today. Two enabled bindings with the same keys on one node are reported as an error in debug builds; release builds use the first. Keys the OS reserves (`⌘Q`, `Alt+F4`) are documented, not blocked. A cross-scope conflict report needs a registry, so it stays with applications that build one (C5). | Slint rejects duplicates per scope at compile time (C); Makepad `conflicts` (A) |
| C9 | Enabled-state changes travel as signal writes under [E1](#effect-scheduling-2026-12-02): the next update disables the binding, greys the menu item and hides the action from assistive technology together. | — |
| C10 | Acceptance. One binding value yields the same text in a menu item, a tooltip and the accessibility tree: `Ctrl+S` on Linux and Windows, `⌘S` on macOS. Toggling the enabled signal makes the binding inert, greys the menu item and removes the action from assistive technology at the next update. With the focus in a text field, `Ctrl+Z` undoes the field and an outer binding on the same keys does not run; with the same keys on an inner and an outer node, only the inner one runs. Two enabled bindings with the same keys on one node are reported in a debug build. A shortcut parsed from its settings string and rendered back round-trips. The first four become R6 scenarios; the last two are unit tests. | — |

## Unresolved choices

Each item needs a decision this file cannot make. The owner is the workstream or session that settles it.

| # | Choice | Owner | Effect if unresolved |
|---|---|---|---|
| 1 | Whether the R1 reviews are accepted as written. All eight still say "ready for maintainer review" | Maintainer, R1 exit criteria | Every class here stays Proposed, and R5/R6 cannot use the rows as accepted requirements. |
| 2 | The L6–L8 disposition tables. L8 has one; L6 and L7 have candidates but no disposition table, and L4–L8 maintainer review is pending | Maintainer, R2 intake step 1 | Classes for 32 rows (L4–L8) could change; the L8 part is applied here as the recorded proposal only. |
| 3 | Whether persisted replay becomes a requirement. It needs a concrete reproduction case, the recorded inputs, the clock, and a definition of scene equality | R4, with G-065 | G-089 stays EXTEND for the shared harness; the W19-style replay test is not written. |
| 4 | Grid: implement behind a feature gate or record a decision not to | R4 after the Phase 4 spike | G-030 stays DEFER, and 628 taffy fixtures stay unusable. |
| 5 | ~~Writing modes and base direction: logical axes or a recorded left-to-right limitation~~ Settled by R4 on 2026-12-02 ([R4 decisions](#writing-direction-2026-12-02)) | R4 | — |
| 6 | ~~Whether a font set is bundled, and the binary-size budget it must fit~~ Size rules settled by R4 on 2026-12-02 ([R4 decisions](#fonts-2026-12-02)); whether to ship a font moved to item 17 | R4 | — |
| 7 | ~~Whether command objects get a second real user~~ Settled by R4 on 2026-12-03 ([R4 decisions](#commands-and-key-bindings-2026-12-03)) | R4 | — |
| 8 | ~~Whether `content-visibility` estimation is enough, or layout must build only visible children~~ Settled by R4 on 2026-12-02 for G-045; G-100's measurement still decides long documents ([R4 decisions](#virtualization-2026-12-02)) | R4 | — |
| 9 | Accessibility default-on: constitution clause, desktop-profile requirement, or both | R5, then R6 | G-070's bridge is unaffected; the obligation is not written anywhere until R5 decides. |
| 10 | ~~Image I/O and external frames: in-tree optional features or separate extension crates~~ Settled by R4 on 2026-12-02 ([R4 decisions](#image-io-and-external-frames-2026-12-02)) | R4 | — |
| 11 | Whether fork work may edit upstream-owned files | Phase 4 decision in the [decision log](../decisions/README.md#decisions-awaiting-confirmation) | Most EXTEND and OPTIMIZE rows act on upstream-owned `src/`; until it is settled they cannot be scheduled. |
| 12 | Whether the §16 out-of-scope rows become R6 non-goals verbatim, or only the responsibility clause does | R6 | The scope boundary exists in prose only. |
| 13 | Whether the §20.3 workload list is a required benchmark menu or a candidate set | R6, with G-111 | Workload IDs W01–W20 stay proposals in the intake. |
| 14 | Whether the machine-readable API requirement covers internal crates or public crates only | R5, with G-118 | G-119's scope is unknown. |
| 15 | Which PC-01–PC-22 contracts become Phase 5 gates and which stay R6 scenarios | R6, then Phase 5 | G-086's budget set is undefined. |
| 16 | Which platform and HDR capabilities can be verified on real hardware, and by whom. Only Windows has a device ([P2](#supported-platforms-2026-12-02)); a Mac and a native Linux machine would move those platforms to Tier 1 | Maintainer, when a device is available | G-014, G-016, G-094, G-096, G-101 stay Unverified beyond software rendering. |
| 17 | Whether the framework ships an official font, and in which crate; candidate: the pinned test fixture font ([F8](#fonts-2026-12-02)) | R4 or Phase 4, after G-081's fallback measurement | F1 and F3 stay provisional; core embeds no font. |

## Summary

Across both tables there are 163 distinct candidates (90 EXTEND, 35 NEW, 23 DEFER, 9 OPTIMIZE, 6 REUSE). The breakdown below covers G-001 through G-124.

| Class | Rows |
|---|---:|
| REUSE | 3 |
| EXTEND | 74 |
| OPTIMIZE | 9 |
| NEW | 26 |
| DEFER | 12 |
| REPLACE | 0 |
| DROP | 0 |
| **Total** | **124** |

Source coverage: 78 of 78 R1 candidates and 52 of 52 blueprint-intake rows resolve to a row above, seven of them as merges. One further row (G-087) comes from the plan's carried-in list and has no source candidate. The [crosswalk](#crosswalk) is the check.

| Area | Rows | of which NEW | of which DEFER |
|---|---:|---:|---:|
| rendering | 32 | 8 | 5 |
| spatial and input | 13 | 0 | 1 |
| lifecycle and resources | 20 | 7 | 1 |
| motion | 4 | 1 | 0 |
| headless UI and accessibility | 5 | 2 | 0 |
| typography and effects | 11 | 0 | 1 |
| testing and performance | 27 | 4 | 2 |
| extensibility | 12 | 4 | 2 |

### What the counts mean

EXTEND dominates because upstream is a working framework: 62 of the 78 R1 candidates report "partial", and most of them add a contract, a verifier, or a policy to a mechanism that exists. That is the shape Reuse Before Rewrite predicts, and it is why no row is REPLACE.

The 26 NEW rows fall into four groups: 14 contracts the fork would own and upstream does not (G-010, G-014, G-016, G-053, G-055, G-059, G-062, G-063, G-069, G-074, G-117, G-118, G-119, G-120), verification infrastructure (G-087, G-090, G-104, G-111), the accessibility bridge (G-070), and seven behaviours that are genuinely absent (G-013, G-020, G-021, G-025, G-028, G-046, G-056).

The 12 DEFER rows are not rejections. Six wait for a measured comparison (G-015, G-017, G-019, G-044, G-054, G-112), three wait for a product decision (G-029, G-030, G-079), two wait for a contract (G-110 on G-063, G-121 on G-120), and one waits on the R4 grilling (G-123).

### Rows that block the master architecture

The Phase 3 rows that carry the most dependency are the ones whose absence would force rework later. In dependency order:

1. **G-042** coordinates and clipping, **G-003** the damage model, and **G-009**/**G-010** surface and device ownership. Everything in rendering, input, and the OS backends sits on these.
2. **G-046** effect scheduling and **G-061** revisions. They decide where invalidation happens, which G-001, G-002, and G-033 assume and G-045 inherits.
3. **G-050** the budget model, **G-053** allocation by lifetime, **G-055** the shared cache policy, and **G-052** the reclaim policy. They decide where bytes live and who may reclaim them, which G-008, G-020, G-021, G-051, G-056, G-063, and G-075 depend on.
4. **G-059** lifecycle states, **G-062** async identity, **G-063** completion and retirement, and **G-069** the scheduler. These decide when work may run and when a resource is free.
5. **G-070** the accessibility bridge and **G-118** API tiers, with **G-120** capabilities. They decide the public surface the design kits will be built against.

G-005, G-008, G-014, G-016, and G-114 are contracts too, but each refines one of these five groups rather than adding a new dependency. The three REUSE rows, G-027, G-032, and G-084, are guarantees to record rather than work to schedule: the architecture must not break the pacing path, the layout invariants, or the text stack.

If any of 1–5 is left to Phase 6, the rows that depend on it become rewrites instead of extensions, which is the outcome Reuse Before Rewrite exists to prevent.
