# Reader instructions

Instructions given to the subagents of the R1 [reading method](../../../docs/fork/research/phase-2-plan.md#reading-method). Each task names one of these files and adds what is specific to it: the topic scope, the source file and its line range, the header lines, the inventory or output path, the blind section, and notes on the conversion.

| File | Role |
|---|---|
| [`first-reader.md`](first-reader.md) | Builds the inventory of one source (step 7) |
| [`second-reader.md`](second-reader.md) | Checks every row of an inventory and builds a blind list of one section (steps 10 and 11) |
| [`digest.md`](digest.md) | Gathers a topic's ideas from inventories only, for the topic review |
| [`topic-review.md`](topic-review.md) | Checks a finished topic review against its inventories, the audits, and the code, from a model of another family |
| [`converted-pages.md`](converted-pages.md) | Notes for sources converted from HTML or slides, added to a task when they apply |

Topic scopes:

- L1: UI framework architecture, reactivity, and invalidation (how a UI framework turns application state into a UI and updates it incrementally; trees, diffing, identity, push and pull, incremental computation, event flow, the rendering pipeline, and the language and platform constraints that shape these).
- L2: rendering and compositing (how a UI framework, browser engine, or OS turns a description of the UI into pixels on the screen; the stages after layout: paint, display lists and scene encodings, raster, compositing, and present; layers, layer trees, property trees, and when content gets its own layer; compositors inside the app and in the OS, and their threads and processes; CPU and GPU rasterisation of 2D vector graphics, paths, glyphs, and images; drawing primitives such as rectangles, rounded rectangles, borders, shadows, blurs, clips, opacity, blend modes, and transforms; batching, culling, tiling, damage, caching, and invalidation of rendered output; shader compilation; latency, jank, memory, and power as costs of rendering; and the platform composition APIs that these rely on).
- L3: frame pacing and scheduling (how event loops, animation updates, rendering, swapchains, and display refresh interact; timing, buffering, latency, smoothness, resize, idle work, and platform constraints).
- L4: layout (how containers measure, size, and position children, including flex and grid algorithms, intrinsic sizing, constraints, incremental layout, and the visual grouping and alignment that layout serves).
- L5: text and input methods (shaping, font fallback, glyph rendering, line breaking, segmentation, bidirectional text, cursor movement, selection, input method composition, typography, and localisation).
- L6: accessibility and headless UI (how widgets expose names, roles, states, values, relationships, focus, and actions independently of their visual presentation; keyboard interaction patterns, accessibility trees and updates, assistive technology, native platform mappings, and toolkit support for authors).
