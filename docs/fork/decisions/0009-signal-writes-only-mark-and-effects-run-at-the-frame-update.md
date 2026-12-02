---
status: accepted
date: 2026-12-02
decision-makers: AiraCometes (maintainer)
---

# Signal writes only mark, and effects run at the start of the frame's update

## Context and problem statement

Upstream runs every effect inside the write that marks it. `flush` drains a depth-ordered `BinaryHeap` before the write returns, and `batch` defers this to the end of the outermost call (`src/anti-webui-core/src/reactive.rs:335`–`370`; Confirmed, [A4a](../research/audit-capabilities-core.md#signals-and-reactivity)). View bindings are effects too, so a burst of writes between two frames runs the bindings once per write. TC39 Signals and React Fiber both treat the timing of effects as the framework's decision ([L1 review](../research/literature-architecture.md), idea 6; Confirmed as what the sources say). R2 records this as G-046, a row that blocks the master architecture ([gap analysis](../research/gap-analysis.md#rows-that-block-the-master-architecture)).

## Decision drivers

- Coalesce bursts of writes, including messages from other threads that each arrive as a separate event.
- Keep upstream's ordering guarantees: depth order and glitch freedom.
- Reuse Before Rewrite ([principles](../principles.md)): reuse upstream's update loop and its post-layout reports instead of adding stages.
- `reactive.rs` is upstream-owned, and whether the fork may edit it is not yet decided ([decision log](README.md#decisions-awaiting-confirmation)).

## Considered options

- (a) Writes only mark, and all effects run in one queue at the start of `Ui::update`.
- (b) Wrap each event's handling in the existing `batch`.
- (c) Keep upstream's synchronous effects.

## Decision outcome

Chosen option: (a). The detailed decisions are E1–E7 in [R4 decisions](../research/gap-analysis.md#effect-scheduling-2026-12-02).

This ADR fixes the behaviour only. Whether it is built by editing `reactive.rs` or in a fork-owned layer waits for the Phase 4 decision on editing upstream-owned files ([unresolved choice 11](../research/gap-analysis.md#unresolved-choices)).

### Consequences

- Good, because N writes between two frames run each affected effect once.
- Good, because the event loop wakes only on a window's first mark, which gives G-027 and G-087 a testable rule.
- Bad, because code that writes a signal and then reads the document in the same handler sees the old document until the next update. Imperative requests stay queued and are applied after the drain.
- Bad, because upstream tests that rely on synchronous effects must call `update`. Their number is Unverified and is counted in Phase 4.

### Confirmation

The acceptance checks in E7 become tests, and the burst workload becomes an R6 scenario and a Phase 4 measurement.

## Pros and cons of the options

### (a) Mark on write, drain at the frame's update

- Good, because one drain per frame covers events from every source.
- Bad, because it changes when effects run in an upstream-owned module.

### (b) Batch per event

- Good, because it needs no change to `reactive.rs`.
- Bad, because messages that arrive as separate events still run the effects once per message (Inferred).

### (c) Keep synchronous effects

- Good, because nothing changes.
- Bad, because bursts cost one effect run per write, and the framework has no point at which to align effects with its frame.

## More information

- Related rows: G-047 decides what happens when the drain does not settle, G-090 checks one-way data flow in debug builds, and G-058 covers graph hygiene.
- Revisit if the Phase 4 measurement in E7 shows no burst cost worth removing.
