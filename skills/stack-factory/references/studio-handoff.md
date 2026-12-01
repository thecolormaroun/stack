# Design Studio graduation

Use the selected live view as the source. Record its repository, view path,
revision, and the human decision that selected it. Bring approved adjustments
into source before packaging or publishing.

## Persist the direction

- In Studio, use one owner per `.tsx` view. With `@module/dialkit`, use
  **Save to code** and verify the saved literals after a fresh reload.
  With `@module/design-workbench`, resolve the Agentation notes and
  `_design/state.json` into those source literals before closeout. Remove the
  alternate mount if both are present.
- For a native SwiftUI take, write approved `MotionTuningSheet` values back
  into `MotionTokens` and compile out the sheet and entry points outside
  `DEBUG`.
- For Paper or Figma, turn the approved node IDs and captures into a
  `## Canvas Delta` in `DESIGN.md`. Include the source links, intent, and
  affected components or states.

## Deliver a Studio preview

Commit the selected view and its supporting changes in Studio. Verify
`pnpm build`, run the web candidate gates, and open the built preview. An
external Studio publication requires the user to select that destination.
Record the preview URL and verified Studio revision.

## Adapt into a product repository

Assemble a **Studio Handoff Packet** with:

- Resolved view `.tsx` source and dependencies, with the saved DialKit
  defaults in code or the equivalent literals from the selected owner.
- `DESIGN.md` tokens, hierarchy, and decisions, including any Canvas Delta.
- Interaction states, gesture and spring parameters, cancellation,
  keyboard, and reduced-motion behavior.
- `1440px` and `390px` captures of the approved view.
- Adaptation notes mapping each component and key interaction to its
  destination. For SwiftUI or Expo include native navigation, touch
  behavior, springs, typography, and accessibility equivalents.

In the destination web, native iOS/SwiftUI, or Expo repository, resolve the
matching packs, run `ce-plan`, and make the clean pre-build commit. Invoke
`ce-work mode:return-to-caller <plan>`, run `$stack-polish`, and apply the
candidate review, animation, and platform QA gates to the destination SHA.
Deliver the working destination preview or Simulator run.
