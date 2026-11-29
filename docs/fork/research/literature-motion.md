# Literature review: motion

- Date: 2026-11-29
- Topic: [L7, motion](phase-2-plan.md#l7-motion)
- Upstream commit: `6908e3119db4ecf7080f57de59870e083f2cbc98`
- Reviewer: Codex, GPT-6.2 Astra
- Status: ready for maintainer review after reconciliation of the independent topic review. All four candidates remain Proposed.

## Sources

Confirmed: the inventories record both reader passes, the original file hashes and the blind-section omissions.

| ID | Citation | Version | Author’s role | Original SHA-256 | Inventory | Readers |
|---|---|---|---|---|---|---|
| A | Apple, [Designing fluid interfaces](https://developer.apple.com/videos/play/wwdc2018/803/) | WWDC 2018 | Practitioners describing their team's work | `cf9cfcb9ee9282ac04664d47d834e2250b0801223c092b24340ed940997a1dba` | [L7-01](literature/L7-01.md) | DeepSeek V4.1 Flash / Hy4 Flash Free |
| M | Google, [Motion physics system](https://m3.material.io/styles/motion/overview) | Page dated May 2025, Carbon snapshot 2026-11-19 | Role unstated | `cb87e986c66c98c6463baa850cc579f754a99859273b3777ff07f81a9b8742db` | [L7-02](literature/L7-02.md) | DeepSeek V4.1 Flash / Hy4 Flash Free |

## Glossary

| Term | Source | Meaning there |
|---|---|---|
| Response to input | A #37–43 | Confirmed: how promptly the interface reacts. |
| Spring response | A #213–215 | Confirmed: how quickly the value approaches its target. |
| Projection | A #256–262 | Confirmed: estimating an endpoint from velocity and deceleration. |
| Scheme | M #9–11, #21, #37–38 | Confirmed: a product-level choice supplying values for named motion roles. |

## Ideas

Core and rendering evidence below refers to the [core audit](audit-capabilities-core.md) and [rendering audit](audit-capabilities-rendering.md). Source labels refer to what the authors report. All verdicts are Proposed.

| No. | Idea | Inventory rows | Kind | Upstream today | Upstream evidence | Verdict | Label |
|---|---|---|---|---|---|---|---|
| 1 | Respond during interaction and allow the user to interrupt and redirect it. | A #50–72, #83, #272–276, #291–297 | fact, opinion, design rule | Partial | Core, State machines, press and cancellation. Rendering, Animation, RunningTransition::redirect. | Adapt | Confirmed |
| 2 | Retarget a spring in motion. Apple recommends starting without overshoot and introducing bounce when gesture momentum warrants it. Material includes initial velocity in spring behavior and combines stiffness and damping in the reusable token. | A #182–204, #215–227, #256–261, M #23, #29, #61 | fact, opinion, design rule | Partial | [Animated::spring_to](../../../src/anti-webui-core/src/animation.rs#L490) carries Run::velocity. Rendering, Animation, distinguishes springs on animated values from style transitions. | Adapt | Confirmed |
| 3 | Consider projected motion when choosing a release destination. The nearest endpoint can miss a fast flick. Apple also considers projecting scale and rotation. | A #248–264, #268 | fact, opinion, design rule | Partial | Core, Scrolling, VelocityTracker and Fling. The [sheet and drawer](../../../src/anti-webui-md3e/src/components/modal.rs#L273) use release-velocity thresholds. The [carousel](../../../src/anti-webui-md3e/src/components/carousel.rs#L183) rounds its current position to a bounded step. | Adapt | Confirmed |
| 4 | Choose expressive, standard or custom schemes by context. Resolve roles at product level with local overrides. Spatial movement may bounce. Effects should stay in bounds. Most motion uses default speed, while element size can justify fast or slow and exact values vary by device. | M #9–21, #34–47, #48–50, #56–57, #65–66 | fact, opinion, design rule | Partial | [Material motion presets](../../../src/anti-webui-md3e/src/motion.rs) supply six Expressive springs. This module exposes no scheme selector. | Adapt | Confirmed |
| 5 | Highlight on press, cancel outside the target and restore feedback on re-entry. Track motion continuously while swipe and tap recognition remain undecided. A competing double tap can delay single-tap confirmation. | A #229–230, #272–282, #286–304 | fact, design rule | Partial | Core, State machines, tracks press and drag thresholds. Input records platform click counts. | Adapt | Confirmed |
| 6 | Spatial consistency, hints, amplification and boundary resistance communicate direction or limits. At high speeds, frame rate alone can be insufficient. Blur or stretch can communicate motion between samples. | A #94–106, #113–116, #127–149 | fact, opinion, design rule | Partial | Core, Scrolling and coordinate transforms, provides underlying capabilities. Applicability of a particular visual treatment depends on the component. | Not applicable | Confirmed mechanisms, Inferred scope |
| 7 | Reinforce behavior people discover while playing with a prototype through cues, motion or explanation. | A #237, #309–310, #314–325 | design rule | Outside runtime scope | Evaluation practice for product teams. | Not applicable | Inferred scope |
| 8 | Keep timed easing available for transitions while using dynamic behavior where the person can change course. | A #150–154, #167–173, M #8, #62–64 | fact, opinion, design rule | Present | Rendering, Animation, documents timed transitions and spring-driven values. | Adopt | Confirmed |

## Discussion

Confirmed: gesture and animation starts read clocks internally (core audit, State machines and Redraw scheduler, rendering audit, Animation). Proposed: ideas 1, 2 and 5 should exercise existing paths together under controlled time. Inferred from A #272–276 and #299–303: press feedback can begin while recognizers compete, provided the losing interaction can cancel. A double-tap competitor can still delay the single-tap action.

Proposed: for idea 3 compare the existing threshold and nearest-position policies with a projected endpoint on recorded releases. A difference is worth adopting only when the component's intended destination and bounds justify it. For idea 4 first exercise two consumers of the existing presets. Product-level selection would require a way to supply the scheme to those consumers. The Compose override in M #57 is one platform's implementation.

Confirmed: Apple's objection concerns a timed sequence taking control until it finishes during direct manipulation (A #150–154, #167–173). Material describes a migration to physics but still uses timed easing for transitions (M #8, #62–64). Proposed: retain that fallback under idea 8 and test interruptions on gesture-driven paths separately.

## Conflicts with principles

| Idea | Principle | Conflict |
|---|---|---|
| 2, 8 | [Zero Idle Rendering](../principles.md) | Inferred: a literal implementation of Apple's always-active behavior (A #173, #217) as periodic frame requests at rest would violate the idle guarantee. Proposed: keep the behavior ready for input and stop scheduling at rest. |

## Balance

Confirmed: Apple presents design judgments and product demonstrations. Material documents its own system. Neither inventory supplies a controlled latency or usability comparison, or a reduced-motion policy. Apple’s usual swipe threshold and double-tap delay describe particular interactions (A #280, #303). Material reports its own component adoption (M #48). The two positions on timed easing apply under the conditions in Discussion. Material's embedded tables were unavailable in the converted text, so numerical equivalence to upstream presets is unverified. Neither source independently evaluates the other's approach. [Apple inventory](literature/L7-01.md) · [Material inventory](literature/L7-02.md)

## Candidates for gap analysis

All candidates and acceptance cases are Proposed. A candidate is partial if any required behavior is partial. C02’s idle check derives from Zero Idle Rendering and the core audit’s Redraw scheduler.

| ID | Candidate | Area | From ideas | Upstream status |
|---|---|---|---|---|
| L7-C01 | Separate press feedback from activation. Replay tap, drag, cancellation and competing double tap. Check immediate visible feedback and zero actions on cancellation and exactly one on commitment, including deliberate activation without pressure. | spatial and input | 1, 5 | Partial |
| L7-C02 | Redirect a moving value twice before it settles. Sample position and velocity around each handoff, check continuity and verify frame requests cease at rest. Retain a timed transition case alongside the spring case. | motion | 1, 2, 8 | Partial |
| L7-C03 | Compare snap destinations for slow and fast releases at the same coordinate. Exercise opposite directions, bounds and interruption during settling. | spatial and input | 3 | Partial |
| L7-C04 | Exercise fast, default and slow preset selection for spatial and effects roles. Evaluate product-level scheme selection as a proposed extension using two component consumers. Sample a size and an opacity transition, including after a reversal, and check that opacity stays in range. | motion | 4 | Partial |

## Open questions

- Unverified: does projecting a destination improve on the sheet and drawer thresholds or the carousel’s nearest step? Replay matched release traces before proposing a shared API.
- Unverified: what reduced-motion behavior should each platform expose? Check native preferences and accessibility evidence before specifying an alternative.
- Unverified: how consistently does a redirected spring settle across frame rates? Replay the same input trace with controlled clocks and compare trajectories and final idle state.
