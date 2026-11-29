# Literature review: motion

- Date: 2026-11-29
- Topic: [L7, motion](phase-2-plan.md#l7-motion)
- Upstream commit: `6908e3119db4ecf7080f57de59870e083f2cbc98`
- Reviewer: Codex, GPT-6.2 Astra
- Status: proposed synthesis for independent review.

## Sources

Confirmed: the inventories record both reader passes, the original file hashes and the blind-section omissions.

| ID and inventory | Source and role | Version | Markdown SHA-256 | Readers |
|---|---|---|---|---|
| [A, L7-01](literature/L7-01.md) | Apple, Designing fluid interfaces, practitioners describing their team's work | WWDC 2018, session 803 | `6c9cf0e09ea065bbd0663624af2a5ff45e3f3bf2bd782ada2277af28ebc842df` | DeepSeek / Hy4 |
| [M, L7-02](literature/L7-02.md) | Google, Motion physics system, official Material design guidance | Carbon snapshot 2026-11-19 | `9480c8824971162c607057c7efedf9154ea8b6b380daca8486ac5f8d728a21ef` | DeepSeek / Hy4 |

## Glossary

| Term | Source | Confirmed meaning |
|---|---|---|
| Response | A #39, #215 | Prompt feedback to input in the first passage. Speed of approach to a spring target in the second. |
| Projection | A #248–259 | Estimate where motion would end after release to choose a destination. |
| Scheme | M #34–38 | Product-level choice that supplies values for named motion roles. |

## Ideas

Confirmed source claims and upstream observations below are linked through the two inventories, the [core audit](audit-capabilities-core.md), the [rendering audit](audit-capabilities-rendering.md) and the [Material presets](../../../src/anti-webui-md3e/src/motion.rs). Verdicts are Proposed.

| No. | Idea and rows | Kind | Upstream today and evidence | Verdict |
|---|---|---|---|---|
| 1 | Give immediate feedback while leaving the person free to interrupt and redirect an interaction (A #39, #50–72, #83). | design rule | Partial. Core audit, gesture state machine, documents press and cancellation. Rendering audit describes transition redirection. | Adapt |
| 2 | Preserve motion through a change of target. Spring response and damping govern approach and bounce, while incoming velocity belongs to the running interaction (A #182–204, #215–226, M #23, #61). | fact and design rule | Partial. Core's Animated::spring_to preserves running velocity. The rendering audit distinguishes springs on animated values from style transitions. | Adapt |
| 3 | Use recent motion when choosing a destination after release. Nearest-position selection can miss a fast flick (A #248–259). | example and design rule | Partial. Core audit, scrolling, documents VelocityTracker and Fling. Whether a component can reuse that velocity for snap selection is unverified. | Adapt |
| 4 | Resolve named roles at product level. Spatial movement may bounce, while color and opacity should stay within bounds. Use default speed for most elements (M #34–46, #65–66). | fact and design rule | Partial. The Material crate supplies fast, default and slow presets for both roles in its Expressive scheme. | Adapt |
| 5 | Feedback and commitment have different timing. Swipe recognition needs a movement threshold, and a competing double tap can delay a single tap (A #279–282, #292, #298–304). | fact and design rule | Partial. Core audit, gesture state machine, documents a drag threshold and platform click count. | Adapt |
| 6 | Spatial consistency, directional hints, resistance at a boundary and selective amplification can clarify movement. Stretch between frames is one visual treatment (A #94–106, #113–116, #127–149). | design rule and opinion | Application choice. Core audit covers scrolling and coordinate transforms. No framework-wide visual treatment was verified. | Not applicable as a universal style |
| 7 | Cohesive behavior can teach through interaction. Try prototypes with people and adjust the cues (A #237, #314–325). | design rule | Application design practice. No runtime capability follows directly. | Not applicable |
| 8 | Preserve timed easing where it serves transitions. Material retains it as a fallback alongside springs (M #8, #63–64). | fact | Present. Rendering audit, animation, documents both eased transitions and spring-driven values. | Adopt |

## Discussion

Proposed: ideas 1, 2 and 5 serve Reuse Before Rewrite. Exercise the existing gesture and animation paths together. The cost lies in replaying input and sampling motion at controlled times. The core audit records direct clock reads in both systems. Immediate visual feedback can coexist with a delayed semantic action when recognizers compete (A #298–304).

Proposed: idea 3 belongs in a component with discrete destinations. Compare a slow release and a fast flick from the same position before designing a shared helper. For ideas 4 and 8, keep role selection in the design kit and exercise both a spatial and an effects consumer. Changing scheme should preserve component assignments. Cost includes checking bounds after a reversal. Material's two-value composite describes configuration while its three spring attributes also include velocity (M #23, #61).

## Conflicts with principles

Proposed: requiring pressure-sensitive activation everywhere would conflict with Cross-platform First. Apple's Flashlight example uses pressure for feedback (A #229, #292). C01 therefore calls for equivalent deliberate activation on a device without pressure. A shared projection API with only one consumer would conflict with Minimal Abstraction. C03 leaves API ownership open pending a second use case. [Provisional principles](../principles.md)

## Balance

Confirmed: Apple presents design judgments and product demonstrations. Material documents its own system. Neither inventory supplies a controlled latency or usability comparison, or a reduced-motion policy. The Apple timing and distance examples describe particular interactions. Material's embedded tables were unavailable in the converted text, so numerical equivalence to upstream presets is unverified. Neither source independently evaluates the other's approach. [Apple inventory](literature/L7-01.md) · [Material inventory](literature/L7-02.md)

## Candidates for gap analysis

All candidates and acceptance cases are Proposed.

| ID | Candidate and observable acceptance case | Area | From ideas | Upstream status |
|---|---|---|---|---|
| L7-C01 | Separate press feedback from activation. Replay tap, drag, cancellation and competing double tap. Check immediate visible feedback and exactly one intended action, including deliberate activation without pressure. | spatial and input | 1, 5 | Partial |
| L7-C02 | Redirect a moving value twice before it settles. Sample position and velocity around each handoff, check continuity and verify frame requests cease at rest. Retain a timed transition case alongside the spring case. | motion | 1, 2, 8 | Partial |
| L7-C03 | Compare snap destinations for slow and fast releases at the same coordinate. Exercise opposite directions, bounds and interruption during settling. | spatial and input | 3 | Partial |
| L7-C04 | Switch product motion scheme while preserving component role assignments. Sample a size and an opacity transition, including after a reversal, and check that opacity stays in range. | motion | 4 | Partial |

## Open questions

- Unverified: can two components reuse release-velocity data without taking ownership of scrolling internals? Trace a snapping panel and a draggable item before proposing an API.
- Unverified: what reduced-motion behavior should each platform expose? Check native preferences and accessibility evidence before specifying an alternative.
- Unverified: how consistently does a redirected spring settle across frame rates? Replay the same input trace with controlled clocks and compare trajectories and final idle state.
