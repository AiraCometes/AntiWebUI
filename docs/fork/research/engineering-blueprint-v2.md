# AntiWebUI Fork — Comprehensive Engineering Design and Performance Optimization Roadmap

> Revised: 2026-11-30 / Revision 2 / Document status: Design proposal and pre-implementation audit / Scope: AntiWebUI soft fork

## 0. Purpose and How to Read This Document

This document is a self-contained framework design guide integrating AntiWebUI's existing functionality, additional features, and performance optimizations. It covers rendering, graphics fidelity, GPU interoperability, virtualization, allocation, RAM/VRAM caching, hashing, generation and lifetime management, APIs, data-oriented design, reactivity, scheduling, text, modularity, and quality assurance.

The goal is **a common foundation that enables fast, memory-efficient, low-overhead, low-latency, and high-fidelity native GUIs simply by using the ordinary APIs**. Target platforms are Windows / macOS / Linux (Wayland and X11). No specific application, independent external project, particular media engine, or UI compiler is assumed to exist.

The Core remains a pure UI framework, providing general-purpose graphics capabilities and safe extension contracts. Image loading for display and external frame integration are optional extensions; media libraries, audio processing, playback engines, and similar functionality are outside the development scope.

- The requirements in this document are objectives, not an inventory of functionality already implemented upstream or in the current fork. Reuse existing functionality and add only what is missing.
- Statements about the upstream implementation include provisional findings from earlier investigations. Confirm them through a current code audit at a pinned commit, integration tests, and measurements on actual hardware.
- `S` = foundational requirement or priority audit, `A` = promising improvement candidate, `B` = optional depending on use case and measurements. Priority does not unconditionally mandate new implementation.
- API names shown are design examples. Even where a name matches an existing API, its current existence or signature is not guaranteed.

## Table of Contents (Major Sections)

- 1–3: Fundamental principles, separation of responsibilities, and upstream audit
- 4–9: Renderer, allocation, APIs, caching/hashing, data layout, and reactivity
- 10–16: Layout, input, scheduling, text, platforms, modularity, design systems, and responsibility boundaries
- 17–19: Graphics fidelity/GPU interoperability, virtualization, and generation/lifetime management
- 20–25: Quality assurance, roadmap, upstream synchronization, audit, technology candidates, and objectives

## 1. Fundamental Principles

| ID | Principle | Intended Property |
|---|---|---|
| P01 | Change-driven | Process only the parts that have changed. |
| P02 | Demand-driven | Do not initialize, compute, or load until needed. |
| P03 | Work-proportional | Aim for work proportional to changes and their dependency scope rather than total system size. |
| P04 | Allocation-aware | Avoid unnecessary allocation, copying, and deallocation; choose allocation strategies suited to lifetimes. |
| P05 | Data-oriented | Arrange data according to access patterns. |
| P06 | Budget-aware | Control CPU and GPU resource retention and cache capacity. |
| P07 | Deadline-aware | Prioritize input responsiveness and rendering deadlines, and regulate background processing. |
| P08 | Platform-aware | Leverage OS/GPU-specific capabilities behind common APIs. |
| P09 | Pay for what you use | Eliminate the cost of unused features. |
| P10 | Compile-time optimized | Move statically determinable work to build time. |
| P11 | Correctness first | Do not compromise rendering, input, Unicode, accessibility, or safety for performance. |
| P12 | Measured performance | Demonstrate performance improvements through measurement and reproducible verification. |
| P13 | Upstream-friendly | Continuously incorporate upstream improvements and minimize fork-specific differences. |
| P14 | Progressive disclosure | Keep ordinary APIs concise and progressively expose lower-level APIs for advanced use cases. |
| P15 | Fidelity-aware | Preserve the accuracy of color, luminance, coordinates, and sampling through explicit contracts. |
| P16 | Lifetime-aware | Treat ID validity, change revisions, asynchronous completion, and actual resource lifetimes separately. |
| P17 | Cache-aware | Evaluate regeneration cost, retained capacity, and lookup cost together; avoid unnecessary caches. |
| P18 | Responsibility-first | Separate UI and rendering responsibilities from other data processing, playback, and business logic. |

Do not pursue high cache hit rates or high FPS as ends in themselves. Evaluate trade-offs among CPU, RAM, GPU, VRAM, power, response time, correctness, and maintainability, with particular emphasis on reducing resident memory and idle overhead.

## 2. Architecture and Separation of Responsibilities

```mermaid
flowchart TD
    Caller[Public API Consumers] --> API[Public API / Facade]
    API --> Core[UI Core / Reactive / Layout / Input]
    API --> Ext[Optional Graphics and Widget Extensions]
    Ext --> IR[Render Contract / Display List / Damage]
    Core --> IR
    IR --> Renderer[Rendering Engine / GPU Interop]
    Renderer --> GPU[wgpu / Platform Backends]
    GPU --> OS[Windows / macOS / Linux]
    Mem[Memory / Cache / Resource Budget] --- Core
    Mem --- Renderer
    Gen[Identity / Revision / Lifetime] --- Core
    Gen --- Renderer
    Sched[Scheduler / Lifecycle] --- Core
    Sched --- Renderer
    QA[Diagnostics / Testing / Contracts] -.-> Core
    QA -.-> Renderer
```

The diagram represents logical dependencies and coordination; it does not imply that each box must become a separate crate.

| Layer | Responsibility |
|---|---|
| Facade / Public API | Declarative Builder, Signal, and standard window APIs |
| UI Core | UI tree, styles, state, input, lifecycle, layout, and general-purpose virtualization contracts |
| Render Contract | Drawing commands, damage regions, typed resource handles, coordinates, time, and image Surface contracts |
| Renderer | Batching, clipping, partial rendering, compositing, text, GPU resources, and basic color management and sampling |
| Platform | OS windows, Surface / Present, IME, input, DPI, color output, and accessibility integration |
| Cross-cutting infrastructure | Memory, caching, generations and lifetimes, resource budgets, scheduling, and instrumentation |
| Optional extensions | Custom Canvas, Motion, virtualization widgets, images, SVG, high-precision color management, external frame adapters, Headless Primitives, etc. |

Dependencies point from extensions toward common infrastructure. The Core does not depend on extensions, decoders, or external tools. Public boundaries provide safe handles, borrowing, and explicit contracts. Separate features according to responsibilities and the dependency graph; avoid excessive fragmentation and monolithic abstraction dispatchers. External data sources are optional, and all framework functionality must be verifiable using test providers alone.

### 2.1 Rust / Zig Policy

The current fork continues to use Rust. Performance improvements from simply porting to Zig remain unproven; consider integration with wgpu, memory safety, and the cost of upstream synchronization. Adopt the ideas behind Zig's explicit allocators, arenas, data-oriented design, and compile-time specialization in Rust. Decouple the renderer, but do not require a C ABI or Zig support at this stage. If needed in the future, decide whether to adopt them through prototyping and comparison under equivalent conditions.

## 3. Initial Upstream Audit Hypotheses

Re-audit findings from previous investigations. Distinguish specification, implementation, testing, and actual-hardware verification, and record the commit SHA and supporting file paths.

| Area | Initial Hypothesis Based on Earlier Investigations | Audit and Improvement Candidates |
|---|---|---|
| UI model | Rust Builder / Retained Mode / fine-grained Signal | Dependency tracking, invalidation, node layout in memory |
| Renderer | Custom wgpu renderer, GPU Canvas, event-driven operation, partial rendering | Adaptive strategies, Damage propagation within Canvas, OS-specific implementation |
| Memory | Standard allocator, SlotMap, Vec, Rc/RefCell, etc. | Allocation profiling, reuse, shrinking and reclamation |
| Hash | Primarily std HashMap and purpose-specific IDs | Distinguish internal and external keys; direct access |
| Glyph | Shelf Packing, RGBA8 Atlas | Paging, budgets, R8/RGBA8 separation, feasibility of sharing |
| Image | `Bitmap`, asynchronous loading, resizing according to display size, MipMap, LRU-style eviction, CPU pixel release for regenerable still images | Peak decoding memory, separate CPU/GPU budgets, eviction complexity, actual retained bytes |
| Image textures | Individual textures per Bitmap ID, Glyph Atlas for text | Need for image-specific Atlas / Texture Array / tiling |
| Virtualization | `content_visibility_auto`, skipping off-screen layout/rendering, scroll anchoring | Avoiding node creation itself; presence of true virtual List/Grid/Masonry |
| Generations | UI/Reactive SlotMap, Dirty Flag, Canvas version, Bitmap ID | Typed IDs, dependency revisions, asynchronous result validity, GPU completion contracts |
| Media graphics | Optional video extension, GPU color conversion and external Surface integration on some OSes | Current backend capabilities, pure rendering contracts, color fidelity, feature separation |
| API metadata | Primarily public Rust APIs; no OpenAPI dependency identified within the investigation scope | Rustdoc JSON / machine-readable specifications of types, Features, and capabilities |
| Shader | DX12 disk cache implementation had been reported | Stable keys, compatibility, corruption handling, OS differences |
| API | Facade, Builder, extension and customization paths | Public boundaries, semantic compatibility, low-cost extension APIs |
| Features | Some feature selection through Cargo Features | Effective exclusion of unnecessary dependencies and unused features |

Previously reported figures such as a 256 MiB image cache, an initial Atlas size of 1024×1024, and an initial GPU buffer size of 4 KiB reflect investigations at specific points in time and are not fixed specifications of this document. Verify the state of OS-specific partial Present and custom wgpu extensions for each target commit as well.

Starting points for the additional audit (upstream `main` as referenced in earlier conversations; these do not establish the state of the fork or future HEAD):

- [Image design document](https://github.com/bea4dev/AntiWebUI/blob/main/docs/design/22-images.md), [Visibility control design document](https://github.com/bea4dev/AntiWebUI/blob/main/docs/design/29-content-visibility.md), [Video design document](https://github.com/bea4dev/AntiWebUI/blob/main/docs/design/24-video.md).
- [Image Store](https://github.com/bea4dev/AntiWebUI/blob/main/src/anti-webui-core/src/images/mod.rs), [GPU Renderer](https://github.com/bea4dev/AntiWebUI/blob/main/src/anti-webui-wgpu/src/renderer.rs), [Glyph Cache](https://github.com/bea4dev/AntiWebUI/blob/main/src/anti-webui-wgpu/src/glyph_cache.rs).
- [UI Tree](https://github.com/bea4dev/AntiWebUI/blob/main/src/anti-webui-core/src/tree.rs), [Reactive](https://github.com/bea4dev/AntiWebUI/blob/main/src/anti-webui-core/src/reactive.rs), [Canvas](https://github.com/bea4dev/AntiWebUI/blob/main/src/anti-webui-core/src/canvas.rs).

An image-specific Atlas, true virtual grids, independent RAM/VRAM budgets, and cross-cutting Revision management were not identified in the earlier limited audit. This is not proof of absence. Recheck at a pinned target SHA and avoid duplicating existing functionality.

## 4. Rendering Engine (S)

### 4.1 Adaptive Dirty Region Rendering

- [ ] Classify node invalidation into Clean / PaintDirty / LayoutDirty, etc., and limit processing to what is needed. Verify the need for additional categories such as structural, compositing, and text changes.
- [ ] Allow arbitrary rectangular invalidation from external data and Custom Canvas, not only Signal updates.
- [ ] Include both previous and new drawing bounds in Damage; correctly track the effects of movement, deletion, clipping, shadows, translucent compositing, scaling, etc.
- [ ] Dynamically select individual rectangles, merging adjacent rectangles, row/tile/viewport-level updates, or full redraws.
- [ ] Base selection on area, rectangle count, overlap, Draw Calls, GPU transfers, computation cost, and OS/GPU capabilities. Tune fixed thresholds through benchmarks.
- [ ] Skip new rendering when there is no Damage, handling OS repaint requests and similar cases separately.
- [ ] Combine Display List and Render Layer reuse, drawing batches, and partial updates to necessary resources.
- [ ] Correctly handle Occlusion Culling, Viewport Culling, Nested Scissor, and Z-order. Distinguish opaque and translucent content.
- [ ] Evaluate reuse of existing pixels through Scroll Blitting and updating only newly exposed areas. Fall back to redraw when transformations, scaling, or compositing make reuse invalid.
- [ ] Provide a contract to propagate Damage within Custom Canvas through the parent compositor to OS Present. Select a correct full update when the backend lacks support.

Custom Canvas permits cell-, row-, and tile-level updates. For general GUIs, use natural units such as widgets, text ranges, images, and rectangles. The smallest rectangle is not always the fastest option. Account for the bounds of complex glyphs, combining characters, full-width characters, ligatures, cursors, and decorations.

### 4.2 GPU and Custom Canvas

- [ ] Share GPU Context / Device / Queue where possible, and prohibit resource sharing across incompatible devices.
- [ ] Provide CustomCanvas / GPU Canvas, custom shaders, Render Viewport, and render pass control as optional features.
- [ ] Enable preservation of existing target contents, partial buffer updates, and staging buffer reuse.
- [ ] Pursue instanced drawing, batching, pipeline reuse, and reduction of unnecessary CPU↔GPU transfers.
- [ ] Implement or audit adaptive GPU buffer growth and shrinkage, safe reclamation following GPU completion notifications, and reconstruction after device loss.
- [ ] Do not unconditionally retain off-screen layers for every widget. Measure the value of additional VRAM.
- [ ] Evaluate renderer replaceability through internal contracts first. Expose a general-purpose Render IR progressively after confirming its necessity and stability.

## 5. Memory and Allocation (S)

Adopt Lifetime-aware Allocation suited to each use and lifetime, rather than replacing everything with a single fast allocator. Do not impose a global allocator on consumers.

| Target | Candidates | Considerations |
|---|---|---|
| UI nodes and dependency graph | Compact SlotMap / Slab / generational IDs | Prevent stale handle access; reclaim capacity |
| Signals and events | Type-specific Storage / Pool / compact representations | Decide whether to reduce Rc / Box usage after measurement |
| Frame-local temporary data | Frame Arena / bumpalo | Account for values requiring Drop and asynchronous GPU lifetimes |
| Layout and rendering preparation | Scratch Buffer / Vec reuse | Monitor retained peak capacity |
| Small sets of rectangles and events | SmallVec / ArrayVec / Ring Buffer | Measure struct growth due to inline capacity |
| Drawing commands | Contiguous buffers, reuse, Arena | Specify borrowing periods and ownership |
| GPU, images, and fonts | Budgeted Resource Pool | GPU fences, pinning, shared resources |
| General-purpose heap | Compare System / mimalloc, etc. | Measure for each OS and actual workload |

### 5.1 Adaptive Memory Management

- [ ] Measure usage, retained capacity, peaks, allocation counts, and reclamation counts for CPU/GPU/caches separately.
- [ ] Introduce Lazy Allocation / On-demand Initialization / Resource Pooling.
- [ ] Avoid additional heap allocations wherever possible on ordinary steady-state hot paths.
- [ ] Define the meaning of soft and hard memory budgets. Handle unreclaimable in-use resources, fallback, and errors when limits are exceeded.
- [ ] Prevent high-water-mark retention by adaptively shrinking and reclaiming memory during idle periods, reduced load, or memory pressure.
- [ ] Balance fast resumption and resident footprint using grace periods, hysteresis, and regeneration cost.
- [ ] Expose budget and statistics APIs, but do not confuse framework budgets with whole-process RSS, OS memory, or GPU driver memory.
- [ ] Handle recoverable allocation failures appropriately using mechanisms such as `try_reserve`. Resetting an Arena or releasing a Pool does not necessarily return physical pages to the OS.
- [ ] Document and test the ownership, lifetime, bounds, and concurrency safety conditions for unsafe optimizations.

## 6. API Design and Execution Paths (S)

Preserve the usability and compatibility of existing Builder / Signal APIs in principle. Employ Fast Paths and advance classification of work, without extrapolating performance multipliers from different domains to Rust GUIs.

| Tier | Contents |
|---|---|
| High-level | Widgets, Builder, Theme, Signal, Animation, Window |
| Extension | Primitives, Canvas, Style, Input, Lifecycle, Accessibility |
| Low-level | Damage, Render Contract, Resource, Memory Policy, Text, Scheduler |
| Private | Replaceable internal data structures and optimization algorithms |

- [ ] Adopt Zero-copy / Borrowed Data / Handle-based APIs where needed. Clarify ownership and lifetimes.
- [ ] Consolidate notifications, validation, and processing through Batch APIs, In-place Updates, and Transactional Updates.
- [ ] Perform No-op Detection and skip processing only when the contract establishes that setting an identical value has no observable side effects.
- [ ] Classify updates as Paint-only / Composite-only / Text / Layout / Structural Update, etc., and select the smallest safe execution path.
- [ ] Resolve statically classifiable processing using types, flags, and compile-time specialization; limit dynamic decisions to necessary locations.
- [ ] Reduce unnecessary Clone operations, heap allocations, locks, indirect calls, and generic processing on hot paths.
- [ ] Choose between Static Dispatch and Dynamic Dispatch by comparing speed, code size, and maintainability. Use lock-free approaches only when measurements establish the need.
- [ ] Provide Capability Detection, fallible APIs, explicit thread constraints, cancellation, and error propagation.
- [ ] Document Public / Experimental / Internal stability categories, SemVer, and deprecation procedures. Do not treat `doc(hidden)` as a mechanism that enforces privacy.
- [ ] Provide API examples, type information, and feature/capability metadata so external consumers and tools can use them accurately.

Illustrative proposed API (not an implemented API):

```rust
// Values are illustrative and are not default budgets.
let policy = MemoryPolicy::default()
    .cpu_budget(MiB(128))
    .gpu_budget(MiB(64))
    .reclaim(ReclaimPolicy::Adaptive);

// Intended to batch notifications and register localized changes.
renderer.update_batch(&updates);
canvas.invalidate_rect(rect);
```

Creating a large, standalone API Execution Engine is not an objective in itself. Low-cost execution paths may reside in their respective modules.

### 6.1 Machine-readable API Specification (S/A)

- [ ] Treat Rustdoc / doctest as the source of truth for public Rust APIs, and verify changes with `cargo-public-api` and `cargo-semver-checks`.
- [ ] Use Rustdoc JSON (verify the stability and reproducibility of the required toolchain) or a narrowly scoped generator to export public components, properties, types, defaults, events, Features, capabilities, stability, and deprecation information in machine-readable form.
- [ ] Define versioned JSON Schema / IR only when public data contracts for UI structure, styles, tokens, etc. are needed. Explicitly describe semantics that Rust type information alone cannot express.
- [ ] Detect discrepancies between generated artifacts and actual APIs in CI, preserving public, experimental, and internal boundaries. Do not make the generator a runtime dependency.
- [ ] Do not introduce OpenAPI / Swagger into a Core that does not provide HTTP APIs. Implementing or operating an external compiler or a particular tool is not a requirement of this document.

## 7. Cache and Hashing Strategy (S)

### 7.1 Cache Policy

**The goal is not to maximize the hit rate, but to minimize recomputation and regeneration costs within the memory budget.** Also compare against memory savings achievable without caching.

| Target | Recommended Candidates | Policy |
|---|---|---|
| Frame-local temporary data | Frame-local | Discard or reuse at frame boundaries |
| Style / Layout / Memo | Generation- and version-based | Local invalidation of dependency scopes |
| Display List / Layer | Generational / cost-aware | Compare redraw cost against VRAM usage |
| Glyph Atlas | Paged, SLRU / CLOCK, etc. | Retain frequently used glyphs; low-cost reclamation |
| Font / Shaping | Budgeted LRU, etc. | Include font changes, DPI, and text conditions in keys |
| RAM-resident Bitmap / SVG / shared resources | Compare LRU, TinyLFU + LRU (Moka), SLRU, quick_cache, etc. | Scan resistance, concurrent access, and capacity management |
| GPU Texture / Atlas | Specialized management, CLOCK, etc. | Visibility, actual GPU completion, page-level reclamation |
| ICC / Geometry / Hit-test | Local caches, direct access, or budgeted caches | Input dependency revisions and regeneration cost |
| Reactive derived values | Memoization / dependency-aware | Semantic correctness and avoidance of unnecessary reevaluation |
| Shader / Asset | Persistent cache | Validate format, version, environment, and corruption |

- [ ] Compare Adaptive Caching, Cost-aware Eviction, and Scan-resistant Caching according to the workload.
- [ ] Consider byte size, regeneration time, frequency, recency, and pinning state. Measure the computational cost of eviction itself.
- [ ] Provide RAM/VRAM/disk tiering, retention policies for CPU decoding results and GPU images, and Budget-aware Prefetching.
- [ ] Evaluate deduplication of identical images, fonts, and styles, and String / Style Interning. Consider reclamation and input limits for interned data as well.
- [ ] Apply hysteresis to cache growth and shrinkage to prevent oscillation between reclamation and regeneration.
- [ ] Implement Zero-allocation Lookup, reduce rehashing and growth operations, and optimize metadata size.
- [ ] Manage persistent cache locations, capacity, expiration, compatibility, atomic updates, and regeneration after corruption. Isolate caches across applications and sensitive data.

### 7.2 Hash Function Selection

| Key / Use Case | Candidates |
|---|---|
| Untrusted external input | Collision resistance appropriate to the threat model, such as std HashMap RandomState |
| Internal integers and small composite keys | Compare FxHash / AHash / standard hashing |
| Dense integers and generational IDs | Vec / SlotMap / direct indexing (no hashing) |
| Integers with guaranteed distribution | Evaluate Identity Hash in limited cases |
| Non-cryptographic fingerprints of large data | XXH3, etc. (compare actual data where necessary) |
| Content identification and persistent keys | A hash with a stable specification such as BLAKE3 + format version |

Current implementation details of the standard HashMap (SipHash 1-3, etc.) may change in the future. Do not make `DefaultHasher` output a permanent compatibility specification. Assess potential attacks originating from external input even for internal keys. Do not treat AHash or similar functions as cryptographic hashes.

- [ ] Do not establish identity solely from hash equality where incorrect rendering could result. Perform full key comparisons and consistency checks where needed.
- [ ] Include information affecting rasterization in GlyphKey, such as font, size, DPI, subpixel position, variable font settings, and decorations.
- [ ] Do not rely solely on hash recomputation for cache invalidation; use versions, generations, and dependencies.
- [ ] Do not develop a custom hash function or uniformly replace all HashMaps. Measure actual key distributions, lookups, insertions, deletions, and memory usage.

### 7.3 Cache Evaluation Metrics

Measure Hit Rate, Lookup Latency, Miss Penalty, Eviction Cost, Invalidation Cost, Metadata Bytes, CPU/GPU Resident Bytes, Churn, regeneration count, and P95/P99. Compare Benefit per Byte (processing time saved, etc. / average retained bytes) on the same workload so that a policy can be selected even with a slightly lower hit rate if it improves memory efficiency and responsiveness.

### 7.4 Cross-cutting RAM Caching and Coordinated Budgets (S)

Do not limit RAM caching to images and video. Apply it to styles, layout, derived values, fonts and shaping, SVG parsing, ICC transforms, geometry, Display Lists, spatial indexes, and derived accessibility representations, among others. However, results and state machines held directly by UI nodes need not be moved into generic eviction caches. Prefer recomputation for inexpensive operations.

- [ ] Distinguish frame-local, node-local, shared RAM, GPU resources, and persistent caches (only regenerable framework assets), selecting data structures appropriate to each use.
- [ ] For shared RAM caches, compare Moka's synchronous variant (default TinyLFU admission + LRU eviction), lightweight single-threaded approaches, quick_cache, and the existing LRU under equivalent conditions. Moka is a promising candidate, not a mandatory dependency. Do not unconditionally layer redundant frequency management on top of TinyLFU.
- [ ] Define weighted capacity, request coalescing (single-flight), backpressure, deadlines and priorities, and retry policies for errors and cancellation.
- [ ] Moka's capacity is best-effort; separately measure external Arc references, actual heap usage, management metadata, and GPU usage. Do not assume entry weight alone determines eviction priority.
- [ ] Distinguish live payload / cache-owned / pinned or in-flight / allocator reserved / staging / GPU allocated / pending retirement. Avoid double-counting physical memory where RAM and VRAM are shared or in UMA. Distinguish estimates from measurements.
- [ ] Control RAM and GPU budgets independently while reallocating from an overall budget. Decide whether to release CPU-side pixels after GPU upload of regenerable images based on resumption cost, visibility, multiple devices, and reacquisition feasibility.
- [ ] Include transient peaks from large images, animations, and parallel decoding in the budget and limit them through advance reservations. Do not forcibly reclaim in-use resources; restrict new loads or fail explicitly.
- [ ] Accurately exclude invalid entries and released pixels from actual usage, and measure logical cache capacity separately from allocator-retained capacity.
- [ ] Separate the Cache Manager (what to retain), Allocation Manager (how to allocate and release regions), and Resource Manager (ownership and lifetime), coordinating them through memory-pressure notifications and common budgets.
- [ ] Measure CPU overhead and regeneration oscillation caused by reclamation, compression, and shrinking. Do not unconditionally retain images in both RAM and GPU memory. Use compressed caches only when measurements demonstrate benefit.

Comparison metrics include hit rates at equal byte budgets, hot-data survival after scans, hit-time P99, regeneration cost, metadata, peak RSS, usage after reclamation, and input responsiveness. The objective is not to unify policies, but to maximize overall cost-effectiveness.

## 8. Data-oriented Design (S)

- [ ] Separate hot and cold attributes, measuring average node size and the number of indirect accesses.
- [ ] Compare AoS / SoA / AoSoA, contiguous memory, Compact Handles, and Bit Packing for each access pattern.
- [ ] Consider contiguous layout for data processed in batches, such as layout coordinates, Dirty flags, and drawing instances.
- [ ] Adopt SIMD on hot paths such as rectangle intersection and merging, hit testing, color, and coordinates when benefits are confirmed.
- [ ] Reduce pointer chasing, unnecessary allocations, CPU L1/L2/L3 cache misses, and memory bandwidth consumption.
- [ ] Verify the validity of generational IDs, bit-width limits, overflow, and reference consistency when data moves.

Measure cache locality and software cache hit rates as distinct metrics. Do not convert all data to SoA or apply bit compression unconditionally.

## 9. Reactive System (S)

- [ ] Audit the existing semantics of Fine-grained Dependency Tracking, Memo, and Effect.
- [ ] Introduce Version-based Change Detection, Batched Reactivity, Push/Pull Hybrid, and Incremental Computation as needed.
- [ ] Do not process nodes outside the affected scope. When a derived value does not change, skip downstream notifications under an appropriate contract.
- [ ] Correctly re-register dynamic dependencies, compact the dependency graph, and release unnecessary subscriptions.
- [ ] Consider suspending unobserved derived computations. Do not unconditionally suspend Effects that have external side effects.
- [ ] Clarify the semantics of Glitch-free Updates, update ordering, reentrancy, cyclic dependencies, node destruction, and reads during batches.

## 10. Layout, Spatial Operations, and Input (S)

### 10.1 Adaptive Incremental Layout

- [ ] Dirty Layout Tracking, separation of Measure / Paint, Layout Boundary, and Constraint / Layout Result Cache.
- [ ] Fast Paths for fixed-size and static subtrees, with fallbacks that correctly propagate changes to dependent parents and siblings.
- [ ] Virtual List / Grid / Masonry / Table / Tree, Viewport Virtualization, and reusable items. Refer to the virtualization engine section for details and avoid materializing all off-screen elements.
- [ ] Separate logical coordinates, physical coordinates, World, Local, and Screen. Preserve Fractional Scaling, consistent rounding to physical pixels, and existing DPI / IME behavior.

### 10.2 Spatial / Transform

- [ ] Transform Container, 2D affine transforms, panning and zooming, and hit testing using inverse transforms.
- [ ] Use the same coordinate transforms, clipping, and Z-order for rendering and input.
- [ ] Nested Scissor / Clip, dynamic Z, multiple layers, and out-of-view culling.
- [ ] Define behavior for degenerate transforms, singular matrices, negative scales, and boundary values; test rounding errors.

### 10.3 Event / Input Engine

- [ ] Pointer Capture, Focus / Focus Traversal, event propagation, and Gesture Recognition.
- [ ] Key combinations, key repeat, long press, drag thresholds, click detection, wheel, touch, and trackpad.
- [ ] Compare Spatial Index / Incremental Hit Testing approaches according to node count and update frequency.
- [ ] Event Queue reuse and safe Event Coalescing. Do not lose key presses/releases, IME events, pointer state transitions, or similar events.
- [ ] Measure Input-to-present latency; define contracts for focus loss, window destruction, and Pointer Capture release.

## 11. Scheduler, Dynamic FPS, and Lifecycle (S)

- [ ] Event-driven waiting, redraw requests only when needed, and deadline-based wakeups.
- [ ] Adaptive Frame Pacing: distinguish stopping new rendering while idle, responding to interaction, continuous animation, and throttling when inactive, minimized, or hidden.
- [ ] Account for refresh rate, VSync, variable refresh rate, and backend capabilities. Do not confuse the physical refresh of the display panel with the application's newly rendered FPS.
- [ ] Deadline-aware Scheduling / Frame Budgeting / Backpressure / cancellation / adaptive parallel processing.
- [ ] Prioritize input and IME while giving rendering, layout, ordinary updates, background loading, and idle reclamation appropriate execution opportunities. Prevent starvation.
- [ ] Clarify the meaning of Mount / Active / Hidden / Suspended / Resume / Unmount and associated resource lifetimes.
- [ ] Stop rendering hidden tabs and windows. Safely reclaim GPU targets when appropriate and reconstruct them on resumption.
- [ ] Do not equate suspension of UI rendering with stopping external data providers. Provide visibility and load notifications; leave control of external processing to the provider.
- [ ] Provide Spring Animation / Motion as optional features and verify time-dependent processing with VirtualClock.

## 12. Text, Typography, and Glyph Atlas (S)

- [ ] Font enumeration, fallback, lazy loading, Shaping Cache, and reuse of measurement results and text layouts.
- [ ] Limit ASCII / Monospace Fast Paths to cases where shaping, character widths, ligatures, and other semantics can be preserved.
- [ ] Share the Glyph Atlas across multiple windows on the same GPU device where feasible. Evaluate safe access contracts for external Canvas use.
- [ ] Design dynamic page management, capacity, maximum size, reclamation, and repacking so that Atlas updates do not break existing rendering.
- [ ] Compare separating R8 (monochrome coverage) and RGBA8 (color emoji, etc.). R8 requires one-quarter of the raw texture capacity for the same pixel count, but verify shaders, color representation, and quality.
- [ ] Correctly handle Unicode, grapheme clusters, combining characters, BiDi, full-width and complex characters, font fallback, variable fonts, and color emoji.
- [ ] Integrate IME composition, selection ranges, caret, editing and clipboard, and accessibility.
- [ ] Leverage existing Parley / Swash and similar libraries; avoid implementing general-purpose shaping from scratch unless the need is demonstrated.

## 13. Platforms and Accessibility (S)

| Target | Capabilities to Leverage and Verify |
|---|---|
| Windows | DXGI Present1 / Dirty Rects, DirectComposition, etc., DPI, IME, and GPU device recovery |
| macOS | Metal, Core Animation / IOSurface, etc., Retina, memory-pressure notifications, and IME |
| Wayland | DMA-BUF, damage_buffer, frame callback, Fractional Scaling, input and IME |
| X11 | DRI3 / Present, scaling, input, and fallback |
| Common | Multi-window, Embedding, multi-monitor, clipboard, D&D, color management, and power states |

These are candidates whose availability must be verified; they are not necessarily all implemented at present. Expose partial rendering and Present support as capabilities, falling back to correct rendering when unavailable.

- [ ] Establish accessibility infrastructure and a semantic tree using AccessKit.
- [ ] Use ARIA APG as a reference for Headless UI interaction design and map it to native OS accessibility contracts.
- [ ] Verify roles, names, states, keyboard interaction, focus, screen readers, high contrast, and Reduced Motion.
- [ ] Recommend enabling accessibility by default in standard desktop configurations. For explicit exclusion in specialized use cases, state consumer requirements and functional limitations.

## 14. Modularity and Build-time Optimization (S/A)

- [ ] Use Cargo Features and independent crates to make optional widgets, Motion, SVG, PDF rendering, images, external frame adapters, advanced color management, and their dependencies selectable. Do not introduce audio playback or media decoding dependencies into the Core.
- [ ] Verify the feature matrix for minimal, standard Desktop, GPU Canvas-oriented, high-precision Graphics, optional image adapter, external Surface integration, and similar configurations. Separate OS-specific dependencies with target cfg.
- [ ] Eliminate runtime allocation, initialization, background threads, and unnecessary dependencies for unused features. Account for Cargo's additive feature unification.
- [ ] Evaluate AOT UI generation, static Style / Design Token resolution, and preconstruction of static subtrees.
- [ ] Leverage Asset Preprocessing, Shader Precompilation (verify supported scope), LTO, PGO, Dead Code Elimination, and code-size analysis.
- [ ] Separate build-time dependencies from runtime dependencies; do not burden consumers unnecessarily with JS / CSS parsers and similar components.
- [ ] Verify feature exclusion and lazy initialization as distinct guarantees.

## 15. Headless UI, Design Kits, and General-purpose UI Compilers

### 15.1 Framework Responsibilities (S/A)

Rigorously separate appearance from behavior. Audit and strengthen extension paths that allow consumers to use existing widget themes, part styles, or behavior alone.

- [ ] Button / Input / Checkbox / Radio / Switch / Slider
- [ ] Tabs / Menu / Tree / Accordion / Navigation
- [ ] Dialog / Popover / Tooltip / Drawer / Toast
- [ ] Select / Combobox / Listbox / Command Palette
- [ ] Add Table / Calendar / Virtual List and similar components as needed.

Implement common state machines, focus, keyboard interaction, events, and accessibility natively. Refer to APIs and semantics from Radix UI / Base UI / React Aria / Ark UI / Zag.js, etc., but do not reimplement the browser DOM. Handle differences in behavior between design kits through adapters; do not forcibly unify semantics that are not equivalent.

### 15.2 Integration Contracts for External Assets and Tools (A)

- [ ] Enable composition of styles and tokens, primitives, states and events, accessibility, and Motion through public APIs.
- [ ] Provide machine-readable API specifications and minimal structured data contracts so that statically generated code can use ordinary Rust APIs.
- [ ] Enable diagnostics for unsupported styles and capabilities; do not require implementation of or compatibility with the Web DOM, JS runtime, arbitrary external UI compilers, or specific design kits.

## 16. Responsibility Boundaries (Normative)

| Area | Framework Responsibilities | Out of Scope |
|---|---|---|
| UI | Widgets, input, state, layout, virtualization, and accessibility | Business logic, application-specific data models, search and classification |
| Graphics | Accurate rendering of images, vectors, and external frames; compositing, transforms, color management, and GPU resources | Image editing workflows, file management, persistent media libraries |
| Image I/O | General-purpose loading and decoding for display as optional extensions; accepting existing buffers | Persistent thumbnail generation and management, encoding and conversion services, archive compression |
| Timed frames | External Surface, presentation deadlines, presentation timestamps, and presentation feedback | Demux, video/audio playback engines, ownership of playback clocks, A/V synchronization policies |
| Audio | Visualization of data supplied for input and rendering, general-purpose time synchronization APIs | Audio decoding, playback, mixing, DSP, device management, audio processing crates |
| Data / Cache | Caching, budgets, and reclamation for regenerable resources needed by UI and rendering | Application persistent caches, databases, storage, network synchronization |
| Integration | General-purpose providers, Capability, extension APIs, machine-readable specifications | Specific applications, independent compilers, implementation and roadmaps of other projects |

Do not immediately remove existing optional video extensions, in order to preserve compatibility. Position them as adapters independent of the Core, enabling them to use general-purpose Frame Source / External Surface contracts. Do not exclude existing FFmpeg usage solely because of the library name, but development of decoders themselves and expansion of playback engines are outside this document's scope. Do not add audio processing.

## 17. Graphics Fidelity & GPU Interoperability (S)

### 17.1 Common Surface Contract and GPU Interoperability

- [ ] Represent owned or borrowed CPU pixel buffers, GPU textures, multi-plane external surfaces, and tile providers. Specify width and height, plane, stride, format, bit depth, alpha, gamut, transfer function, matrix, range, chroma siting, orientation, lifetime, and device identity.
- [ ] Prefer paths requiring no copies, but fall back to safe copy and conversion paths when devices, formats, synchronization, or permissions do not match. Measure zero-copy separately in terms of CPU readback, CPU/GPU upload, and internal GPU copies.
- [ ] Define contracts for GPU context / queue / device compatibility and ownership, external memory retain/release, synchronization fences, GPU submission completion, and device loss and reconstruction. Do not return external Surfaces before rendering completes.
- [ ] Consider shared D3D11/D3D12 Surfaces on Windows, IOSurface/Metal on macOS, and DMA-BUF/Vulkan on Linux; verify actual support in wgpu and native backends. Provide safe low-level extensions without adding direct calls to particular decoders to the Core.
- [ ] Evaluate paths that convert and composite multi-plane formats such as NV12/P010 on the GPU while preserving those formats. Fall back to correct software/upload paths for unsupported formats.
- [ ] Invalidate only necessary drawing regions when external frames update; do not unconditionally rerun UI layout. Make visibility, deadlines, and frame acceptance notifications general-purpose contracts.

### 17.2 High-precision Color Management, Compositing, and Output

| Target | Requirements |
|---|---|
| Input | ICC, sRGB, Display P3, Adobe RGB, Rec.601/709/2020, PQ/HLG, full/limited range, and explicit defaults when color metadata is missing |
| Internal representation | Preserve color spaces and bit depth, linear-light resampling/compositing, correct premultiplied alpha, and FP16/FP32 as needed |
| Conversion | ICC conversion, gamut conversion, Chroma Reconstruction, tone mapping, gamut mapping, GPU LUT, dithering (verify quality and speed) |
| Output | SDR / wide gamut / HDR, display profiles, OS compositor contracts, and accurate SDR fallback when HDR is unsupported |
| Responding to changes | Update Revisions for DPI, monitor movement, output profiles, and HDR state; invalidate relevant LUTs and rendering results |

- [ ] Prevent double application of color transforms, and do not silently misrepresent unsupported profiles or HDR capabilities. Select high-precision intermediate Surfaces only for regions and features that need them.
- [ ] Start with existing moxcms and verify ICC conversion accuracy and memory consumption through comparisons or reference implementations such as qcms / Little CMS. Do not add all of them as dependencies simultaneously.
- [ ] Detect capabilities on actual hardware before using DXGI Advanced Color, Metal EDR, Wayland color management, and similar features. Verify mixed HDR and SDR, luminance and alpha compositing, and output quantization.

### 17.3 High-quality Sampling and Adaptive Control

- [ ] Evaluate native-size pixel alignment, selection among nearest / bilinear / bicubic / Mitchell-Netravali / area / Lanczos, etc., and EWA, anisotropic filtering, and anti-ringing as needed.
- [ ] Define linear-light and alpha handling; verify bleeding at transparent boundaries, aliasing during strong downscaling, tile boundaries, aspect ratios, EXIF orientation, and Fractional DPI.
- [ ] Provide quality policies such as Interactive / Balanced / High Quality / Reference / Power Saving. Select quality according to deadlines during interaction and redraw after settling only when necessary. Respect fixed quality settings and do not compromise color semantics or orientation.
- [ ] Choose between CPU and GPU based on measurements that account for transfers, allocation, existing Surfaces, image size, quality, and power. As a rule, do not read back GPU-resident data to the CPU for resizing.
- [ ] Compare `fast_image_resize` with existing paths as a promising candidate for CPU-side SIMD downscaling. Implement accurate linear color space, alpha, and color-depth handling separately; do not introduce unconditional conversions or dependencies.

### 17.4 General-purpose Image Loading and Display Extensions (Optional)

- [ ] Maintain and audit existing configurations such as `image` and `resvg`, and provide input buffer borrowing or ownership transfer, display size requests, metadata retrieval, priority, cancellation, and request coalescing.
- [ ] Evaluate scaled decoding according to display size (for supported formats), reusable buffers, avoidance of unnecessary RGBA expansion, and preservation of color depth. Verify codec support for JPEG DCT downscaling. Make explicit that formats without partial decoding require full CPU-side expansion.
- [ ] For `zune-image` / individual zune codecs, avoid duplication through the existing `image` dependency and choose based on measurements with identical images, quality, and parallelism. Use `zune-core` directly only when a directly needed API exists. Start with existing `image-webp` for WebP; compare the optional `image` Feature or a dedicated crate for QOI.
- [ ] Exclude OxideAV from adoption candidates (the selection policy for this revision). JPEG encoders, image export and conversion, and persistent thumbnail generation are out of scope. Retain FFmpeg in existing optional adapters if needed, and do not link or initialize it in configurations that do not need it.
- [ ] Cache SVG parsing and rasterization results separately according to DPI, requested size, theme, color space, fonts, etc., and compare GPU vector rendering paths if necessary.
- [ ] Limit and validate dimensions, pixel count, frame count, decoded size, concurrency, processing deadlines, and integer overflow for untrusted image inputs. Prevent panics, unbounded allocations, and UI stalls caused by malformed images.

### 17.5 Adaptive Texture Management (S)

| Target | Management Policy |
|---|---|
| Glyphs | Extend existing Glyph Atlas, R8/RGBA8, per-page budgets |
| Small images and icons | Dynamic Image Texture Atlas (compatible groups of formats, color spaces, and samplers) |
| Images of identical size and format | Texture Array / batched drawing |
| Large images | Standalone Texture, appropriate MipMap, partial transfers |
| Extremely large images | Tiled Texture / Virtual Texturing, residency limited to necessary regions |
| External frames | External Surface, bounded pool, return after completion notification |

- [ ] Select individual textures versus dynamic Atlas / Array according to workload. Consider `etagere` / `guillotiere`, etc., and compare including management, fragmentation, and update costs.
- [ ] Manage per-page capacity, free regions, fragmentation, and generational region IDs; verify padding/gutter, color bleeding at MipMap boundaries, UV updates, and reference consistency when relocating regions.
- [ ] Repack the Atlas and reclaim pages only after confirming GPU completion; implement Batch / Instancing / binding reduction without breaking drawing order or translucent compositing. Treat Bindless as an optional fast path based on capability and measurements.
- [ ] Evaluate Texture Pool, Staging Buffer Pool, asynchronous uploads, partial updates, and GPU-side MipMap and format conversion. Use frame deadlines as well as byte budgets to avoid obstructing input processing.
- [ ] For large images, use the viewport, level of detail, requested tiles, and limited prefetching of nearby tiles. Correctly handle duplicate requests, cancellation, priority, tile boundaries, and replacement from lower to higher resolution.
- [ ] Verify device support, use cases, and image quality for GPU compression formats; do not force lossy compression for accurate pixel display or Reference mode.

### 17.6 Presentation of Timestamped External Frames (S)

- [ ] Provide External Frame Source, mapping to a monotonic clock, presentation timestamp/deadline, presentation completion feedback (distinguish measurements and estimates), backpressure, visibility, and cancellation.
- [ ] Separate ordinary UI and external frame update requests while coordinating multiple update frequencies. Account for VSync / VRR / display refresh capabilities and avoid redrawing identical content.
- [ ] Handle slow providers and queue overflow through explicit contracts (prefer latest frame, preserve specified order, etc.); the rendering side does not own playback or audio clocks. Separate stopping rendering while hidden from notifying the provider.
- [ ] Enable deterministic verification of presentation order, latency, queue limits, time discontinuities, cancellation, GPU release, and color conversion using synthetic frames without an external provider.

## 18. Virtualization Engine (S)

`content-visibility` skips processing of existing nodes, whereas true virtualization materializes only the visible region and necessary surroundings. Use both as complementary mechanisms.

- [ ] Start with fixed-size Virtual List / Grid and progressively add variable-size List / Grid, Masonry, Table, and Tree. Base all of them on general-purpose item provider / item key / measure contracts.
- [ ] Compute the visible range directly for fixed sizes; for variable sizes, compare position lookup and partial update methods such as prefix sums / Fenwick trees. Verify the correctness of Masonry column assignment, height estimation, and repositioning.
- [ ] Bring the creation of nodes, Signals, Effects, styles, and rendering resources close to the visible range + bounded overscan. Explicitly identify position and key information that must scale with total item count; do not claim that everything is O(visible).
- [ ] Separate stable item identity from reusable slot IDs. When recycling widgets, rebind subscriptions, input state, and asynchronous requests so that old item state or images are not incorrectly displayed.
- [ ] Preserve Adaptive Overscan (scroll speed, direction, loading latency, and budget), scroll anchoring, jump-to-index, resizing, insertion, deletion, reordering, selection, focus, and accessibility.
- [ ] Request resources according to visibility and frame budgets, cancel when hidden, and reclaim memory. Implementation of external data retrieval and paging is out of scope; provide only notification and request APIs.
- [ ] Measure initial materialization count, node and Signal counts, RAM/VRAM, scroll P99, and correctness of resumption and reuse with 10,000, 100,000, and 1,000,000 synthetic items. Aim to make materialized resource counts approach the visible count.

## 19. Generation & Lifetime Architecture (S)

Generation management is not a single mechanism. Leverage existing SlotMap, Dirty Flag, Canvas version, and RAII, applying generation management only where necessary. Do not introduce generational GC or a single enormous global counter.

| Mechanism | Meaning | Applications |
|---|---|---|
| Handle generation | Identity when reusing slots | UI/Signal, Texture/Atlas/Layer/Task where needed, etc. |
| Revision | Changes to content and dependency conditions | Style, Layout, Text, Paint, Transform, Color, Source |
| Request generation | Validity of asynchronous requests | Image loading, asynchronous computation, widget rebinding |
| Frame epoch | Lifetime of CPU working areas and snapshots | Frame Arena, scratch, rendering preparation |
| GPU submission / device generation | Execution completion and device recreation | External Surface, GPU Pool, Atlas retirement |
| Cache aging | Retention decisions based on reuse frequency and recency | Purpose-specific caches (avoid duplication with TinyLFU, etc.) |

### 19.1 Typed Handles and Revisions

- [ ] Use type-specific and owner-specific handles; reject stale references using slot index + generation. Retain existing SlotMap and do not replace monotonic IDs or RAII where they suffice.
- [ ] Define misuse across owners and devices, generation wraparound, ABA, reuse, destruction, and invalid-handle errors. When reusing slots, choose a design that does not inadvertently revalidate stale references.
- [ ] Distinguish Dirty Flag (need for processing) from Revision (the state to which a result corresponds). Retain necessary Revisions for dependency units such as content, constraints, fonts, DPI, theme, transforms, and GPU device.
- [ ] Verify identical-value updates, batches, parent/child dependencies, cycles and ordering, and missed change notifications. Do not uniformly add many u64 / Atomic fields to all nodes; compare local counters, sparse metadata, and existing flags.

### 19.2 Cache Invalidation and Asynchronous Results

- [ ] Include output-determining dependency conditions and Revisions in keys; separate logical invalidation from physical reclamation. Even when a scope-level Revision update can invalidate entries in bulk, reclaim old entries within the budget.
- [ ] Attach target handle, source revision, request token, and necessary capability / device generation to asynchronous requests; compare against the current request on completion.
- [ ] Do not commit stale results to the current UI or upload them to the GPU. If the same result is usable by other valid requests, decide independently whether to admit it to the shared cache. Preserve correctness when cancellation races with completion.
- [ ] Distinguish pinned, in-flight, retired, and reclaimable states. Use promotion and demotion by frequency or elapsed time only where beneficial for specialized resource caches. Do not duplicate such mechanisms in Moka.

### 19.3 CPU/GPU Lifetime Management

- [ ] Use Frame/Task Arena, Node Slab, and Buffer Pool according to lifetime. Safely handle values requiring Rust Drop and references escaping the frame.
- [ ] Do not decide GPU reuse or destruction from CPU frame numbers alone; verify actual submission completion, fences, and ownership. Bound the retirement queue and apply backpressure during delays.
- [ ] Update generations on device loss / window destruction / external surface release / atlas region reuse to prevent reuse of stale resources and double frees.
- [ ] Consider epoch-based reclamation and similar techniques only where concurrent access is genuinely needed. Do not build generic lock-free infrastructure first.
- [ ] Verify stale handles, wraparound, reversed completion order, and release conditions with Kani / Miri / property tests / Loom when needed or state machine models. Supplement with actual-hardware testing for GPU execution itself.

## 20. Performance and Correctness Verification Infrastructure (S, Highest Priority and Ongoing)

### 20.1 Measurement Metrics

| Category | Metrics |
|---|---|
| Startup | Cold / Warm startup, first window presentation, time to first interaction |
| CPU | CPU time and utilization, instruction count, cache misses, context switches, wakeup count |
| Memory | Resident footprint, peak, live heap, retained capacity, allocation and deallocation counts, estimated memory fragmentation |
| GPU | GPU time, Draw Calls, transfer volume, Present, utilization where measurable |
| VRAM | Estimated and measured usage per resource, peaks, capacity after reclamation |
| Responsiveness | Input-to-present, frame time P50/P95/P99, deadline misses, input waiting time |
| Updates | Dirty area and rectangle count, layout recomputation count, Signal reevaluation count, batch count |
| Cache | Hits, misses, eviction and regeneration time, metadata, Benefit per Byte |
| Power | Idle and interactive power consumption, energy where measurable |
| Distribution | Binary size, dependency count, runtime overhead of minimal configurations |
| Long-running behavior | Reclamation after high load, memory growth trends, device recovery and repeated interactions |
| Graphics fidelity | Pixel diff, PSNR/SSIM (supplementary metrics), ΔE2000 (SDR), HDR luminance and color difference, alpha and coordinate accuracy |
| Image / Frame | First image/frame latency, upload bytes/copies, presentation lateness, drop, queue depth, GPU completion wait |
| Virtualization | Materialized node and Signal counts, overscan, position lookup cost, reuse count, scroll P99, Atlas occupancy |
| Lifetime | Stale result rejection, invalid handles, retirement queue, pinned/retired bytes, Revision management overhead |

OSes differ in the meanings of RSS, working set, private bytes, and similar metrics. Specify the metrics for each OS and compare under equivalent conditions. VRAM depends on drivers, UMA, and other factors, so distinguish estimated values from measured values.

### 20.2 Performance Contracts

The following are examples of target contracts that can be verified. Define the target operation, warm-up, cache state, device, external factors, and exceptions before turning them into tests.

| ID | Contract | Verification Method |
|---|---|---|
| PC-01 | Do not generate unnecessary rendering or periodic wakeups while idle | Virtual time and actual-hardware measurement. Distinguish scheduled events such as caret blinking |
| PC-02 | Do not perform unnecessary layout recomputation for a simple color change | Node processing counters |
| PC-03 | Do not perform unnecessary updates when setting an identical value that has no side effects under the contract | Signal / invalidation counters |
| PC-04 | Be able to achieve zero additional heap allocations on specified warmed-up hot paths | Allocation count with fixed scope and conditions |
| PC-05 | Small localized updates do not cause recomputation of unrelated UI | Inspect dependency graphs and affected regions |
| PC-06 | Partial rendering produces results equivalent to reference full rendering | Pixel differences; specify tolerances if needed |
| PC-07 | Unused resources exceeding the budget can be reclaimed | Resource usage, regeneration and resumption after reclamation |
| PC-08 | Rendering stops for hidden UI, and unnecessary rendering resources are not retained | Verify state transitions and reclamation after GPU completion |
| PC-09 | Unused optional features are not linked or initialized in minimal configurations | Feature matrix, dependency and symbol inspection, runtime observation |
| PC-10 | No loss of key input, IME, or important events | Deterministic input replay |
| PC-11 | Cache invalidation and hash collisions do not cause incorrect resources to be used | Property tests, collision injection |
| PC-12 | Upstream updates and added features do not cause performance regressions outside acceptable bounds | Comparison with baseline commit, dedicated actual-hardware gates |
| PC-13 | Stale handles cannot access reused slots | Model verification of wraparound, deletion, reuse, and owner mismatch |
| PC-14 | Asynchronous results are reflected in the UI only when they match the current request and dependency Revisions | Deterministic tests for reversed completion order, cancellation, and rebinding |
| PC-15 | Do not reallocate or return regions still in use by the GPU | Submission/fence model, actual-hardware load, device loss |
| PC-16 | Virtualization makes materialized node counts approach the visible range + bounded overscan, etc. | Materialization counts, RAM, and P99 with 10,000–1,000,000 synthetic items; specify exceptions |
| PC-17 | Fixed-quality image rendering meets defined error bounds for color, coordinates, alpha, and sampling | CPU reference images, ICC fixtures, actual HDR/SDR hardware; define tolerances first |
| PC-18 | Specified paths for compatible external GPU Surfaces do not perform unnecessary CPU readback or re-upload | Transfer counters, GPU profiler, verification of fallback for incompatibility |
| PC-19 | Restrict new work when budgets are exceeded and reclaim reclaimable RAM/VRAM | Distinguish live/pinned/retired/reserved, UMA, and resumption cost |
| PC-20 | Timestamped external frames satisfy defined presentation/drop policies and queue limits | Synthetic frames, VirtualClock, present feedback, actual-hardware measurement |
| PC-21 | Atlas, tiled, and standalone Texture results match reference rendering and are not displayed incorrectly on reuse | Tests for UVs, boundaries, MipMap, relocation, translucency, and stale IDs |
| PC-22 | Machine-readable specifications match public APIs and Features, and optional extensions can be excluded | Generated artifact diffs, feature matrix, compilation and dependency verification |

Do not make unconditional guarantees regarding memory growth under high load, completely allocation-free operation on every platform, or a strict RAM limit that includes resources outside the framework.

### 20.3 Representative Workloads

| ID | Scenario | Primary Evaluation Targets |
|---|---|---|
| W01 | Cold startup and idle state of a minimal application | Startup time, resident RAM, wakeups, idle power |
| W02 | Updating or hovering over a single element in a large UI | Dependency tracking, API, Dirty, allocation |
| W03 | Scrolling back and forth through tens of thousands of virtualized image items | Image cache, virtualization, prefetching, VRAM, P99 |
| W04 | Editing ASCII / Japanese / emoji / BiDi text | Shaping, Atlas, IME, text correctness |
| W05 | Single-cell changes, consecutive row updates, and large amounts of text in a synthetic cell Canvas | Batch, Dirty Cell/Row, transfers, input responsiveness |
| W06 | Switching, hiding, and destroying many tabs | GPU resource reclamation, lifecycle, resumption time |
| W07 | Window resizing, DPI changes, multiple windows | Full updates, layout, OS-specific processing |
| W08 | Input and animation during background loading | Scheduler, Backpressure, P95/P99 |
| W09 | Idle after large allocations, memory pressure, long-running operation | Reclamation, memory high-water marks, regeneration cost |
| W10 | High change rates, many small rectangles, full-screen changes | Switching between partial and full rendering, correctness |
| W11 | Hash collisions and large cache scans | Identity, eviction policies, resilience, metadata |
| W12 | GPU device loss, resume from suspension, abnormal input | Recovery, lifetime management, safety |
| W13 | Large and extremely large synthetic images, pan, zoom, level of detail switching | Tiles, sampling, peak RAM/VRAM, boundaries |
| W14 | Mixed presentation of sRGB/P3/ICC/HDR, transparent images, and different DPIs | Color difference, luminance, alpha, output changes and invalidation |
| W15 | Synthetic 1080p/4K/8K timestamped frames (within supported capabilities) | External Surface, transfers, presentation latency, drop, low overhead |
| W16 | Fast back-and-forth scrolling, jumping, and reordering in fixed and variable Grid / Masonry | Virtualization, anchoring, rebinding, reversed asynchronous completion order |
| W17 | Hot set + large volumes of one-time loads and repeated reclamation | TinyLFU/LRU comparison, hits, Benefit per Byte, metadata |
| W18 | Atlas fragmentation, repacking, and resource reuse during GPU delays | Page reclamation, generational IDs, Fence, rendering equivalence |
| W19 | Theme / DPI / Source / device changes and delayed task completion | Revision, invalidation scope, stale rejection, reclamation |
| W20 | Comparison of minimal, image, external Surface, and high-precision configurations | Effective Feature exclusion, startup, dependencies, binary, idle overhead |

Record identical hardware, OS, GPU driver, Rust build configuration, feature set, input seed, window size, DPI, and cache state. Account for repetitions, warm-up, variance, outliers, and measurement error. Verify the overhead of instrumentation itself during performance measurement.

### 20.4 Quality Gates and Tool Candidates

| Gate | Tools and Verification Candidates |
|---|---|
| Correctness | Unit / integration / property tests, headless rendering and snapshots, investigation of kittest applicability |
| Determinism | VirtualClock, fixed seeds, input replay, instrumentation guards such as AllocGuard |
| Performance | Criterion / Divan, Gungraun (supported environments), OS/GPU profilers |
| Allocation | dhat, stats_alloc, custom allocation counters |
| Code size | cargo-bloat, cargo-llvm-lines, machine-code inspection tools |
| API | cargo-semver-checks, cargo-public-api, trybuild, Rustdoc / doctest, generated machine-readable specification diffs |
| Feature | cargo-hack, build and run minimal configurations, individual features, and representative combinations |
| Safety | Miri, Kani, Sanitizers such as ASan, property tests, TLA+ state machine models as needed |
| Test quality | cargo-mutants, cargo-llvm-cov |
| Dependency | cargo-shear, dependency, license, and vulnerability checks |
| CI / repository | actionlint, zizmor, pinact, typos, taplo, existing Rust quality infrastructure |
| Platform | Actual-hardware and supported-GPU verification for Windows / macOS / Linux (Wayland / X11) |
| Graphics fidelity | Reference CPU renderer, ICC/alpha/HDR test patterns, color differences and pixel diff, actual-hardware output capability matrix |
| Lifetime | Kani / Miri / property tests, Loom when needed, synthetic GPU submission models and actual-hardware reclamation tests |
| Image input | Malformed input fixtures, fuzzing, boundary verification for dimensions, memory budgets, and cancellation |

These tools are current candidates; verify their versions, supported OSes, and scope of applicability. Do not consider Kani / Miri / TLA+ alone proof of the safety or performance of the entire GUI.

### 20.5 Quality Assurance Operations

- Follow the policy of using mise as the task execution entry point and hk for deterministic local hooks. Respect project-specific constraints and consolidate redundant tools.
- Place lightweight, reproducible checks in ordinary hooks; separate actual-GPU, long-running, and statistical performance measurements into dedicated jobs.
- Define measured performance regression baselines and noise margins first. Earlier provisional proposals (memory +3–5%, startup/frame/input within +5%) are starting points, not finalized acceptance thresholds. Judge important optimizations using both absolute and relative values.
- Do not break correctness, accessibility, or API contracts solely for performance. Record ADRs and supporting rationale for intentional trade-offs.

## 21. Development Roadmap and Parallel Tracks

Define Phases 0–7 as a self-contained framework development plan. Separately reconcile their correspondence with existing Issues and completion status to avoid duplicate implementation.

### 21.1 Correspondence with Existing Phases 0–7

| Phase | Theme | Integrated Design and Optimizations |
|---|---|---|
| 0 | Upstream audit | Pin commits, inventory current functionality, measure baselines, define performance contracts, audit APIs / Features / dependencies |
| 1 | Runtime / GPU | Typed IDs, generations, Revisions, ownership, separate CPU/GPU budgets, GPU Context, external Surface contracts, scheduler, suspension and resumption |
| 2 | Renderer | CustomCanvas, Render Contract, Damage, buffer reuse, image Atlas / RAM-GPU cache, color, sampling, and external frame infrastructure |
| 3 | Spatial / Input | Transform, Scissor, Z-order, Pointer Capture, incremental layout, coordinates, hit testing, fixed-size virtual List/Grid |
| 4 | Motion | Spring, Frame Budget, dynamic FPS, VirtualClock, steady-state hot paths |
| 5 | Headless UI | Primitives, reactive updates, accessibility, extension APIs, variable-size and Masonry virtualization, etc. |
| 6 | Design System / API | Typography, Style / Token API, general-purpose extension boundaries, machine-readable API specifications, Feature exclusion |
| 7 | Performance and stabilization | Thorough measurement-driven optimization, SIMD, data layout, comparisons of hash and reclamation policies, PGO, platform verification |

### 21.2 Cross-cutting Tracks

| Track | Theme | Start and Continuation |
|---|---|---|
| A | Feature Development | Continue according to Phases 0–7 of this document |
| B | Architecture / API / Modularity | Design first, in parallel with feature development |
| C | Memory / Data / RAM-GPU Cache / Hash | Start with instrumentation, contracts, and lifetime design; improve incrementally |
| D | Reactivity / Layout / Text / Rendering / Scheduling | Implement foundations alongside corresponding features |
| E | Performance / Correctness / Safety | Continuously from Phase 0 |
| F | Upstream Synchronization | Continuously from Phase 0 |
| G | Design System / Machine-readable API | Only framework extension boundaries and specification generation |
| H | Graphics Fidelity / GPU Interoperability | Define Surface, color, and synchronization contracts first; implement and verify on hardware from Phase 2 onward |
| I | Virtualization / Adaptive Texture Management | Depends on Phase 1 lifetimes and budgets; introduce progressively in Phases 2–5 |
| J | Generation & Lifetime Architecture | Establish semantics in Phases 0–1; apply and verify across all tracks |

### 21.2.1 Priority Implementation Sequence Based on Dependencies

| Stage | Prerequisite Deliverables | Subsequent Deliverables |
|---|---|---|
| F0 | Current-state audit, baselines, responsibility boundaries | Elimination of duplicate implementation, ADRs for each contract |
| F1 | Typed handles / Revision / Request token / Submission completion | Cache invalidation, reuse, safe reclamation |
| F2 | RAM/VRAM budgets, Surface contracts, transfer and buffer management | Image loading improvements, external Surface, GPU cache |
| F3 | Color, pixel format, and sampling contracts | High-quality rendering, LUT, HDR, color and image-quality regression tests |
| F4 | Visible ranges, stable IDs, scroll anchors | True virtualization, request cancellation and prioritization, Atlas / Array |
| F5 | level of detail, tile providers, GPU retirement | Huge image display, multiple frame providers, adaptive quality |
| F6 | Representative workloads and comparison results | Selection and tuning of Moka/TinyLFU, CPU resizing, hashes, SoA, Atlas, and quality policies |

The sequence represents logical dependencies; independent work can proceed in parallel. Do not retrofit high-precision color management contracts afterward. Do not assume that existing image, video, or virtualization functionality must be reimplemented.

### 21.3 Implementation Order Principles

**Design and instrumentation come first; shared foundations are implemented alongside features; thorough measurement-dependent optimization comes later.**

| Design and Establish Now | Implement Alongside Corresponding Features | Refine After Measurement |
|---|---|---|
| Public/internal APIs, IDs, ownership, lifecycle, Render Contract, Feature boundaries, performance baselines | Damage, GPU resources, reusable buffers, cache keys, invalidation, events, layout, budget APIs | Large-scale SoA/AoSoA changes, SIMD, specialized Pools, wider Arena use, allocator comparisons, hash function changes, PGO, threshold tuning |

If actual bottlenecks are identified during feature development, address them without waiting for later phases. Even across independent tracks, define work scopes and dependency order so multiple agents do not modify the same module simultaneously.

### 21.4 Common Definition of Done for Each Issue / PR

1. Review the corresponding upstream functionality, implementation, and existing tests to decide whether any duplicate implementation is necessary.
2. Define public contracts, ownership, coordinate/time/thread semantics, failure behavior, and Feature configurations.
3. Select target workloads, performance contracts, and comparison baselines.
4. Implement with minimal changes and verify correctness, safety, and compatibility.
5. Measure performance and memory, and improve to the extent necessary.
6. Add regression-detection tests, documentation, and measurement results; record the impact on upstream synchronization.
7. Explicitly state before-and-after measurement conditions, unverified platforms, and remaining risks in the PR.

## 22. Soft Fork and Upstream Synchronization Strategy

- Synchronize code with **AntiWebUI as the primary upstream**. Treat Masonry / Xilem as secondary upstreams and design references, without assuming direct automatic merges. Selectively port useful implementations such as Inspector, UI testing, invalidation, and accessibility.
- Use existing extension points to the fullest extent for custom functionality, adding only minimal extension points when needed. Extract functionality that can be used without a fork into separate crates.
- Do not treat fork-specific differences as valuable in themselves. Make it possible to replace custom implementations when equivalent or better functionality arrives upstream.
- Consider opening PRs for general-purpose fixes suitable for contributing upstream. Manage dependencies on internal APIs and differences in custom wgpu extensions.
- Decide whether to adopt the earlier branch and tracking proposals (`upstream/*`, `sync/antiwebui/*`, `port/masonry/*`, `feature/*`, `ports.toml`) in light of the existing repository structure.
- Run feature, API, Feature, safety, and performance gates during automatic synchronization. If conflicts or regressions occur, do not merge automatically; record and resolve the reasons.
- In principle, use LTS development tools or stable releases where no LTS exists, respecting project-specific constraints. Distinguish tool updates and benchmark environment changes from performance changes.

## 23. Priority Audit Checklist

Review in the following order. For each item, record `implemented / partial / missing / not applicable / unverified` and associate supporting files, upstream SHA, fork SHA, verification results, and additional Issues.

| Priority | Audit Area | Initial Deliverables |
|---:|---|---|
| 1 | Instrumentation and quality infrastructure | Benchmarks, performance contracts, comparison baselines |
| 2 | API, dependency boundaries, ownership | ADRs, public API inventory, Feature matrix |
| 3 | Memory and resource management | Allocation profile, cache budgets, reclamation lifecycle |
| 4 | Renderer / Damage | Full/partial rendering comparison, OS-specific capability matrix, Canvas integration contract |
| 5 | Data layout, reactivity, layout | Node size, dependency processing counts, scaling with change volume |
| 6 | Cache / Hash / Glyph | Hit rate, regeneration cost, key audit, memory efficiency |
| 7 | Scheduler / Input / Lifecycle | Input latency, wakeups, rendering and reclamation while hidden |
| 8 | Text / OS / Accessibility | Unicode, IME, coordinate and platform conformance |
| 9 | Modularity / AOT / Machine-readable API | Minimal builds, extension APIs, consistency between generated specifications and public APIs |
| 10 | Generation / Lifetime | ID/Revision/Request/Submission contracts, race and wraparound tests |
| 11 | Graphics Fidelity / GPU Interop | Surface capability matrix, color references, transfer, presentation deadline and synchronization measurements |
| 12 | Virtualization / Texture Management | Materialization counts, Atlas occupancy, RAM/VRAM budgets, scroll P99 |

### 23.1 Items Not Adopted or Deferred

- Porting the entire Rust renderer to Zig without performance evidence.
- Building a custom general-purpose allocator, custom hash function, or an entire GPU API abstraction layer from scratch.
- Replacing all caches with a uniform algorithm or hash function.
- Unconditionally retaining a rendered texture for every UI node.
- Adding a large generic abstraction layer before excluding unused features.
- Making complete compatibility with the Web runtime, DOM, and arbitrary JavaScript a framework Core objective.
- Making implementation of specific applications, external UI compilers, or independent design kits a completion criterion.
- Audio decoding, playback, DSP, media library management, persistent thumbnails, encoding, and custom development of Demux and playback engines.
- Adoption of OxideAV, unnecessary HTTP/OpenAPI infrastructure, custom generational GC, and uniform addition of generation metadata to all nodes.
- Replacing decoders or GPU APIs based solely on their names. Evaluate existing optional adapters that use FFmpeg based on measurements and dependency boundaries.
- Guaranteeing unmeasured speedup multipliers or RAM reduction rates as specifications.
- Sacrificing events, Unicode, accessibility, or memory safety for performance.

## 24. Reference Projects and Investigation Targets

The following reference candidates appeared in previous discussions; their latest commits were not re-investigated when preparing this document. Verify versions, licenses, APIs, security, and maintainability before adoption.

| Target | Reference Area |
|---|---|
| [AntiWebUI](https://github.com/bea4dev/AntiWebUI) | Primary upstream, Core, styles, GPU Canvas, partial rendering, backends |
| [Xilem / Masonry](https://github.com/linebender/xilem) | Retained UI, invalidation and state management, testing, accessibility |
| [wgpu](https://github.com/gfx-rs/wgpu) | GPU abstraction and resource management |
| [bumpalo](https://github.com/fitzgen/bumpalo) / [allocator-api2](https://github.com/zakarumych/allocator-api2) / [mimalloc](https://github.com/microsoft/mimalloc) | Lifetime-specific allocation and global allocator comparisons |
| [slotmap](https://github.com/orlp/slotmap) / [smallvec](https://github.com/servo/rust-smallvec) / [arrayvec](https://github.com/bluss/arrayvec) | Compact storage, generational IDs, temporary data |
| [rustc-hash](https://github.com/rust-lang/rustc-hash) / [aHash](https://github.com/tkaitchuck/aHash) / [hashbrown](https://github.com/rust-lang/hashbrown) | Internal hashing and hash table comparisons |
| [xxhash-rust](https://github.com/DoumanAsh/xxhash-rust) / [BLAKE3](https://github.com/BLAKE3-team/BLAKE3) | Fingerprints and stable content identification |
| [quick_cache](https://github.com/arthurprs/quick-cache) / [moka](https://github.com/moka-rs/moka) / [etagere](https://github.com/nical/etagere) | Cache and Atlas design comparisons |
| [AccessKit](https://github.com/AccessKit/accesskit) / [ARIA APG](https://www.w3.org/WAI/ARIA/apg/) | Accessibility and interaction design |
| [Radix UI](https://www.radix-ui.com/) / [Base UI](https://base-ui.com/) / [React Aria](https://react-spectrum.adobe.com/react-aria/) / [Zag.js](https://zagjs.com/) | Headless UI and state machines |

Additional technology candidates (not mandatory dependencies):

| Target | Reference Area |
|---|---|
| [fast_image_resize](https://github.com/Cykooz/fast_image_resize) / [zune-image](https://github.com/etemesi254/zune-image) / [image](https://github.com/image-rs/image) | CPU resizing, image loading, format-specific fast paths |
| `resvg` (verify the official repository for the adopted version) | SVG rasterization and rendering caches |
| [moxcms](https://github.com/awxkee/moxcms) / [Little CMS](https://github.com/mm2/Little-CMS) | ICC conversion and accuracy verification |
| [libplacebo](https://github.com/haasn/libplacebo) | Design and algorithm reference for high-quality sampling, color management, HDR |
| [libvips](https://github.com/libvips/libvips) | Design reference for demand-driven and partial image processing (not a mandatory dependency) |
| [guillotiere](https://github.com/nical/guillotiere) | Image Atlas region allocation and reclamation |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | Reference for maintenance and interoperability of existing optional adapters. Do not introduce it into the Core |

Implementing or operating these projects or integrating external tools is not a framework completion criterion. Verify adopted versions, licenses, security, and API stability.

## 25. Final Objectives

- **Compute only what changes.** Compute only the parts affected by changes.
- **Render only what changes.** Render the optimal changed region while preserving correctness.
- **Allocate only what is needed.** Allocate only necessary memory with appropriate lifetimes.
- **Retain only what is useful.** Retain resources with high reuse value within budgets.
- **Execute only when necessary.** Execute only the work required by input, presentation, and deadlines.
- **Pay only for what you use.** Exclude unused features from distribution artifacts and runtime processing.
- **Verify every optimization.** Verify every improvement through correctness checks and measurements.
- **Preserve fidelity.** Preserve correctness of color, coordinates, luminance, time, and compositing.
- **Materialize only what is visible or needed.** Avoid unnecessary materialization through virtualization and demand-driven processing.
- **Retire safely.** Correctly handle old generations and resources still in use by the GPU, and reclaim them safely.
- **Keep the core pure.** Respect the responsibilities of rendering and general-purpose UI, without requiring a specific consumer.

The value of the fork is determined not by the size of its custom implementation, but by how well it satisfies these properties.
