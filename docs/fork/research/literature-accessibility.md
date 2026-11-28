# Literature review: accessibility and headless UI

- Date: 2026-11-29
- Topic: [L6, accessibility and headless UI](phase-2-plan.md#l6-accessibility-and-headless-ui)
- Upstream commit: `6908e3119db4ecf7080f57de59870e083f2cbc98`
- Reviewer: Codex, GPT-6.2 Astra
- Status: ready for maintainer review. All eleven inventories have completed independent checking. The independent topic reviewer reported nine must-fix items, 23 suggestions and six editorial findings. This revision incorporates the citation, coverage, candidate and evidence corrections. The final synthesis checks all four Core-AAM extracts and records their platform-specific implications below. All candidates and verdicts are Proposed.

## Sources

Confirmed: each linked inventory identifies the edition, source hashes, scope and readers. APG gives web authoring guidance. Core-AAM specifies how user agents expose WAI-ARIA through platform APIs. AccessKit, Microsoft and Apple describe their own systems. The course readings illustrate user needs and toolkit responsibilities (APG keyboard #1–6, Core-AAM model #3, #19, #83, MIT #71–80, CMU #113–126).

| Inventory | Source and author’s role | Snapshot date | Markdown SHA-256 | Readers |
|---|---|---|---|---|
| [L6-01-keyboard](literature/L6-01-keyboard.md) | W3C APG, web author guidance | 2026-11-28 | `ba6d1168f357e153c7101383f6f7fc4bff46055d573fb283aacd84dfe484d7ef` | DeepSeek / Hy4 |
| [L6-01-patterns](literature/L6-01-patterns.md) | W3C APG, web author guidance | 2026-11-28 | `310a0d3f6bcc10644ecf012699bd77526f696b9728d57c2028255a7b1744fb6f` | DeepSeek / Hy4 |
| [L6-02-events](literature/L6-02-events.md) | W3C ARIA WG, user-agent mapping specification | 2026-11-28 | `228194bf0bcb45ea95983ba83715e2333645b8d23404c6a7e1fd53d948e7c4af` | DeepSeek / Hy4 |
| [L6-02-model](literature/L6-02-model.md) | W3C ARIA WG, user-agent mapping specification | 2026-11-28 | `501a66e4ace01c45de4d2efa74ac88d090749ea079d2a74ac92028dcedfb13b1` | DeepSeek / Hy4 |
| [L6-02-properties](literature/L6-02-properties.md) | W3C ARIA WG, user-agent mapping specification | 2026-11-28 | `964cea728acd191be1e0c51a60f66c9424b7315efbf80578cd413fa7ac07b016` | DeepSeek / Hy4 |
| [L6-02-roles](literature/L6-02-roles.md) | W3C ARIA WG, user-agent mapping specification | 2026-11-28 | `aac63974b9fcff207611ead61b186f047e8466a1335a4bdd48eeb41e47ee4158` | DeepSeek / Hy4 |
| [L6-03](literature/L6-03.md) | AccessKit project, toolkit infrastructure | 2026-11-28 | `f5fac0f0c356d84dcd519c099b0a329b6bfc47b85cec6f6589f9f41445392472` | DeepSeek / Hy4 |
| [L6-04-model](literature/L6-04-model.md) | Microsoft, UI Automation documentation | 2026-11-28 | `205310ef8e19ed3f9544110b1bd44fa9aa467e9e5af9b3422adbd25ade67d3c0` | DeepSeek / Hy4 |
| [L6-05-appkit](literature/L6-05-appkit.md) | Apple, AppKit documentation | 2026-11-28 | `0441f2c32dd8df6555dbcf4408b5b2cc1e208e586cfcb354e760ed9c6356605d` | DeepSeek / Hy4 |
| [L6-06-cmu](literature/L6-06-cmu.md) | Course instructors, independent teaching material | 2026-11-28 | `194c09f73f4ec243c1f38bb26c0da7491d43cb94011e1b209b3bcec35b746570` | DeepSeek / Hy4 |
| [L6-06-mit](literature/L6-06-mit.md) | Course instructors, independent teaching material | 2026-11-28 | `312bffcc5627fb118b1b2854cdd540ecc248b0bf1d965340b342e40bcee83522` | DeepSeek / Hy4 |

## Glossary

| Term | Source | Meaning in the cited source |
|---|---|---|
| Focus and selection | APG | APG distinguishes the current keyboard navigation target from a selected value. Moving through a composite can change one or both (keyboard #46–75). |
| Control pattern | Microsoft | In UI Automation a pattern exposes a capability that a client can query or invoke, such as a range value (Windows #47–49, #144). |
| View | Microsoft and Apple | UI Automation raw, control and content views filter the accessible tree for different clients (Windows #70–106). An AppKit custom element can represent a control with no corresponding native view (AppKit #10, #17–18, #64–65). |

## Ideas

Source claims are Confirmed by the inventory rows. The Label column qualifies the upstream comparison. All verdicts are Proposed. Upstream evidence for the tree, widget coverage, five queued actions and backend status is in [A4c, Accessibility API](audit-capabilities-platform.md#accessibility-api). Core symbols below are in `src/anti-webui-core/src/access.rs`. The cited row numbers refer to the inventories above.

| No. | Idea | Inventory rows | Kind | Upstream today | Upstream evidence | Verdict | Label |
|---|---|---|---|---|---|---|---|
| 1 | AccessKit accepts an initial tree and incremental provider updates. Only the adapter must retain a complete tree, and immediate-mode producers need stable identifiers | AccessKit #18–24 | fact | partial | Core already builds a window-local snapshot on demand and calls watchers when it changes. A watched change rebuilds and compares the whole tree. (watch, tell_watchers) | Adapt the existing watcher boundary for a platform adapter. | Confirmed |
| 2 | UI Automation clients obtain filtered views as needed and subscribe to events. AppKit custom elements have roles, frames, labels and parents and can post notifications | Windows #54–58, #63–106, AppKit #34–42, #64–72 | fact | partial | The platform audit found no OS consumer for the core tree. Plain layout boxes already pass their children through. (collect, Made::Through) | Adapt: test the exposed hierarchy from each OS client. | Confirmed |
| 3 | A button exposes an action, a toggle exposes its pressed state, and a tri-state checkbox can represent a group. Check a stable toggle label and expose an unavailable action as disabled | APG patterns #1–9, #34–36, #38–49 | design rule / fact | partial | Core exposes roles, checked state and click. Widgets attach semantics independently of their MD3E styling. (Role, Checked, AccessAction) | Adopt role, state and action assertions shared across skins. | Confirmed |
| 4 | A slider exposes a range and may need understandable value text. UI Automation has a range-value pattern | APG patterns #58, #65–73, #79–82, Windows #144, Core-AAM roles #86–87 | design rule / fact | partial | Core can queue increments and decrements as key events. Its action enum lacks an absolute value setter. (AccessValue, AccessAction) | Adapt: test steps and endpoints. Core-AAM requires ARIA slider Value mutation methods to return false. | Confirmed |
| 5 | Following focus can make selection efficient when activation is fast. A preloaded panel can appear immediately, while a network request or refresh per tab can penalise a screen reader user exploring the labels | APG keyboard #64–75, patterns #214–216 | design rule / fact | partial | Core tracks focused nodes, but a focus change alone does not establish the selected value or activation policy of a composite. (AccessTree.focus, build) | Adapt: exercise manual and automatic activation separately. | Inferred |
| 6 | Opening a modal moves focus inside and Tab wraps within it. Closing it can require a different return target when the invoking control disappears or the workflow advances | APG patterns #233–238, #245–269 | design rule / fact | partial | The platform audit records window modality and widget roles. Neither observation demonstrates keyboard confinement or focus recovery. (A4c multi-window and accessibility sections) | Adapt: verify both paths with the invoking control present and removed. | Inferred |
| 7 | User agents map named and unnamed forms differently. The AX role-description note applies in both cases | Core-AAM roles #27–28, #113 | design rule / fact | partial | Core derives names for certain nodes and promotes children of omitted nodes. The OS result remains unverified. (collect, make) | Adapt: test native names, roles and hierarchy with fixtures. | Confirmed |
| 8 | Focus, selection and content changes have distinct platform notifications. Android entries for some changes are unspecified | Core-AAM events #51–68 for explicit TBD cells, #72, #108–120 for document, focus and selection events | design rule / fact | partial | A core watcher supplies a changed tree. Native events require an adapter and an event target. (tell_watchers) | Adapt: verify notification target and order for a changed widget. | Inferred |
| 9 | Screen readers expose speech and braille. Keyboard commands may conflict with shortcuts already owned by assistive technology | MIT #49, #71–73, #109–115, #129, APG keyboard #200, #212–220 | design rule / fact | absent | Core tests exercise focus and actions, while the platform audit found no end-to-end assistive technology test. (A4c accessibility tests) | Adopt a keyboard-only and screen-reader acceptance scenario. | Confirmed |
| 10 | When a user agent leaves the tree intact, the IA2 and AT-SPI ownership mappings condition the forward relation on the referenced objects being in the accessibility tree | Core-AAM properties #408–412 and events #7–9 | design rule / fact | partial | Core exposes a child hierarchy and hidden subtrees. Its `AccessNode` contains no separate ownership relation. (AccessNode.children) | Adapt: verify the bridge only exposes relation targets that exist in its published tree. | Confirmed |
| 11 | A visible focus indicator must remain distinguishable from selection and from its surroundings, including under high contrast. | APG keyboard #26–30, #62–63 | design rule / fact | partial | Core exposes focus and selection separately. High-contrast visibility across skins is unverified. (AccessTree.focus, AccessNode.selected) | Adapt: inspect the focused and selected options under a high-contrast palette. | Inferred |
| 12 | A composite may move focus among items or retain container focus and expose an active descendant subject to ownership constraints. Disabled options can remain reachable for discovery at the cost of extra navigation. | APG keyboard #107–135, #140–157, patterns #149–150 | design rule / fact | partial | Core records one focused node and a disabled flag. The visible active option may require separate reporting. (AccessTree.focus, AccessNode.disabled) | Adapt: test which item a native client discovers after each arrow key. | Inferred |
| 13 | Listbox option names are flat. Interactive descendants need another pattern. Type-ahead is particularly valuable for longer lists. | APG patterns #89–104, #122–124, #157–174 | design rule / fact | partial | Core exposes role, label, multiselectable and selected fields. Keyboard search coverage is unverified. (AccessNode.label, AccessNode.selected) | Adapt: compare names, groups, selected options and keyboard search. | Inferred |
| 14 | Linux separates toolkit and AT interfaces. UIA exposes provider and client interfaces and supports capabilities that appear as needed. A browser can expose extra ARIA metadata where the platform lacks a direct mapping. | Core-AAM model #34–39, #84–89, #118–125, Windows #21–29, #122–128 | fact | partial | Core actions and metadata exist, with no desktop provider wired. (AccessAction, A4c) | Adapt: discover capabilities on the target platform and test unsupported operations. | Confirmed |
| 15 | Removal notifications may need a still-identifiable node. For UIA notifications an unrepresented target can require an ancestor or root fallback. | Core-AAM events #91–100, #135–158 | design rule / fact | partial | Core has live-region metadata and publishes snapshots. Native removal timing and fallback targets are unverified. (AccessNode.live, tell_watchers) | Adapt: observe announcements during removal and verify their targets. | Inferred |
| 16 | Course examples require programmatic labels, focus, text selection and values. Android illustrates a service that reads a hierarchy and acts on behalf of the user. | MIT #76–80, #119–120, CMU #114–126 | design rule / fact | partial | Core exposes labels and values but omits text selection ranges. (AccessNode, A4c) | Adapt: include an editable control in a native-client test and carry text-range questions to L5. | Confirmed |

## Discussion

Inferred: the smallest end-to-end bridge experiment can reuse a named button in the existing accessibility tests. A native client should find the button, invoke it and observe the resulting state after the next update. That crosses the boundary left untested by the seven core accessibility tests. Measuring the cost of one changed leaf with a watcher attached would show whether a new incremental core interface is justified. The experiment costs a platform harness and access to the target OS. [A4c](audit-capabilities-platform.md#accessibility-api)

Proposed: run the composite and modal scenarios with both the headless widget and a styled instance. Compare role, name, state, focused target and action outcome. For a delayed tab panel, arrow navigation should allow inspection of labels before Space or Enter activates the panel in the manual variant (APG patterns #196–197, #206, #214–216). For a dialog, check the next logical target when the invoker has disappeared. These scenarios require a fixture that records focus across updates and can remove the invoking element.

### Platform-specific acceptance cases

Confirmed: Core-AAM describes the AX mapping of a modal dialog by pruning background content from the accessible tree and restoring it when modality ends (properties #361, #366). Proposed for L6-C03: while the dialog is open, inspect what a native client can reach as well as where keyboard focus moves. After dismissal, verify that background controls are reachable again. This makes the observable outcome testable even when the native API has no corresponding Boolean property.

Confirmed: the announcement algorithm stops for a node excluded from the accessibility tree (events #138). UIA ancestor or root fallback applies when an included node is outside the Control and Content views (events #147–148). Proposed for L6-C04: exercise each condition separately. Assert the resulting target and announcement. Allow the platform's documented event aggregation, including MSAA's optional container event for a bulk selection (events #120).

Confirmed: group position distinguishes an unavailable or uncomputed value from an unknown set size. The mapping of an explicit set size of minus one has platform-specific behaviour (events #20–35, properties #529–533). Proposed for L6-C02: when exposing a partially materialised list, test position and total size independently. Capture what the native client reports before adopting a default for a missing total.

## Conflicts with principles

| Idea | Principle | Potential conflict (Proposed) |
|---|---|---|
| 1 | Pay for What You Use | Building accessibility snapshots every frame would charge windows with no consumer. |

Proposed: an unconditional semantic-tree rebuild on each frame would impose work on windows without an accessibility consumer. Preserve the existing on-demand behaviour and measure active-watcher costs before choosing a diff strategy. A platform bridge also carries dependency and maintenance costs. Compare a shared adapter with the work required for one direct backend before selecting an implementation. [Principles](../principles.md)

## Balance

Inferred: APG's widget guidance and Core-AAM's browser mappings answer different questions. APG describes web interactions borrowing desktop conventions (keyboard #1–6). Their use as native test cases is an inference. The latter helps identify conditional exposure and events worth comparing on a native platform. Applying every ARIA mapping as a native framework requirement would exceed the evidence. Likewise, a UIA client retrieving only part of a tree can be compatible with an adapter retaining a complete provider snapshot when the adapter derives that client view on demand (Windows #63–80, AccessKit #22–24).

## Candidates for gap analysis

| ID | Candidate | Area | From ideas | Upstream status |
|---|---|---|---|---|
| L6-C01 | Connect a window-local semantic tree to a native client and exercise a round-trip action. | headless UI and accessibility | 1, 2, 14 | partial |
| L6-C02 | Verify relation targets, role, name, state, range and supported actions across headless and styled controls and compare step, endpoint and read-only value behaviour. | headless UI and accessibility | 3, 4, 7, 10, 13 | partial |
| L6-C03 | Verify composite focus versus selection and modal focus entry, confinement and return. | spatial and input | 5, 6, 12 | partial |
| L6-C04 | Verify accessibility event targets and user-visible results with keyboard and assistive technology on a native backend. | testing and performance | 2, 8, 9, 15, 16 | absent |
| L6-C05 | Measure idle and active-watcher costs for a one-node change in a large tree. | testing and performance | 1 | partial |
| L6-C06 | Check that keyboard focus stays visible and distinct from selection across skins and in high contrast. | headless UI and accessibility | 11 | partial |

## Open questions

- Unverified: which native adapter can serve the existing event loop and thread ownership model? Run the button round-trip on each supported desktop backend.
- Proposed for R4: should a native control support an absolute setter, and through which platform contract? ARIA slider mutation restrictions apply to user agents. Verify native provider expectations separately before growing the public action enum.
- Unverified: which widget actions and text ranges are needed by real assistive clients? Capture a slider interaction and a text selection through the native API, then compare them with the current action enum and the L5 text candidates.
