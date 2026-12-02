---
name: explore-directions
description: Build and compare two to nine structurally distinct design directions using live studies at equivalent screen sizes.
---

# Explore Directions

Start with the product task, the decision to make, and a shared set of content,
states, input methods, and screen sizes. When a real-app flow or reference MCP
(such as Mobbin, Paper, or Figma) or custom moodboard skill is available, pull
category and adjacent flow comparables first, then pair them with `$blank-page`
analogous references outside the product category so directions stay original.
Name what each source contributes to the study. Use `$cdo` and
`packs/design-craft/` to turn those observations into a visual and interaction
direction. Add `packs/ios-craft/` for iOS and Expo.

Build two to nine editable studies. Distinguish them by layout model,
interaction metaphor, information hierarchy, and motion posture. Give each
the same representative task, including its completion and reversal states.
A palette, typography, or radius swap alone does not make a new direction.

Choose the surface that makes the decision easiest to inspect. See
[canvas surfaces](references/canvas-surfaces.md) for the authoring and handoff
steps.

| Surface | Use it to compare |
| --- | --- |
| Design Studio Canvas | Live React views at Desktop (1440) and Phone (390), embedded side by side at matched scale |
| Paper MCP or Figma | Spatial artboards, direct visual edits, and node-level change capture |
| `$micro-branch` | Changes inside the real web app, using a local three-column board and separate Git worktrees |
| Native iOS or macOS | Platform controls and gestures in SwiftUI previews or simulator/device snapshot strips |

Present the task, behavior, and trade-off beside each study. Keep all sources
available for edits. Record the selected direction, exact artifact or commit,
and accepted edits in `DESIGN.md` once the person chooses or delegates the
choice.
