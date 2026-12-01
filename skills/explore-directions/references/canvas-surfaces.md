# Comparing directions on four surfaces

Use the same data, completion task, and screen dimensions for every take.
Describe what changes about the user's task. Keep each study independently
openable so a reviewer can interact with it at full size.

## Design Studio Canvas

Use the target Studio's `build-prototype` and `use-canvas` skills. Start from
the assigned system and contributor scope. Use the Studio toolchain with
Node 24 and pnpm 12.16.1 on the isolated PATH when the repository specifies it.
Make each direction a distinct view. Verify the system declares Desktop
(1440) and Phone (390), then embed a live view at both screens using
`pnpm canvas`. Use native frames and text for labels and trade-offs, with
matching scale across views. Read back the scene and open the permanent Canvas
route to check embeds. Keep static review captures outside the scene.

## Paper MCP and Figma

Use artboards sized to the target screens. Label each by the design question
and keep the editable source. When someone changes a study in Paper or Figma,
capture the affected node IDs, before and after captures, and the interaction
intent. Record the approved changes under `## Canvas Delta` in `DESIGN.md`
with the source link, affected app views, and the verification target. Use
that record to translate spatial edits into code.

## Micro-branch

Initialize with `mb.py init --max-takes 9` when a round needs the larger
limit. Use one take worktree per structural direction. Publish each take to
the responsive three-column board and verify the full-size view. When the
person chooses, use `mb.py pick <take> --into <branch>` to squash-merge into a
delivery branch. The command starts a missing branch from trunk and preserves
the takes as archive tags.

## Native iOS and macOS

Use named SwiftUI `#Preview` variants with identical seed data and relevant
accessibility settings. Compare iOS Simulator captures at identical device
sizes, or capture macOS windows at matched bounds. Verify native gestures with
the running build. A 390 px Design Studio study can help choose a motion or
layout direction before implementing and checking it in SwiftUI or Expo.
