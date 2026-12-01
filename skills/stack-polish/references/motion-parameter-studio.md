# Motion Parameter Studio

Use this skill when a visual direction is close enough to tune, but still needs
an interactive local surface before it becomes product work. The goal is a
small studio: named controls, saved versions, repeatable timing behavior, and
desktop/mobile receipts that make the choice inspectable.

## Source Order

1. Read the request, current design direction, and any existing prototype route.
2. Inspect the app's package and component conventions before adding libraries.
3. Reuse the existing design system, rendering stack, and route structure.
4. Preserve earlier studies or variants so the selected direction remains
   reversible.
5. Treat external image/video generation, deployment, and production promotion
   as separate explicit decisions.

## Studio Shape

- Put motion math, timing curves, seeds, and sequencing in a stable model module.
- Expose named controls for timing, stagger, easing, speed, density, stroke,
  scale, contrast, and reduced-motion behavior when relevant.
- Keep the controls compact and useful for repeated tuning; avoid explanatory
  panels that compete with the work.
- Persist named versions in a small local config file or project-native data
  structure.
- Make the default state load a known version, not an accidental workbench state.
- Keep renderer code separate from control state and persistence code.

## Parameter schema

Use a stable identifier and a label for each control. Record its units, default,
and accepted range. Give sliders a step that produces a perceptible change.
Group controls by the event or surface they affect.

| Control | Unit and range | Evidence |
| --- | --- | --- |
| Timing and stagger | Milliseconds or seconds with units named in the schema | Measure a full sequence and interrupt it midway |
| Spring response | Duration plus bounce, or stiffness and damping from one engine | Compare release and reversal at the same position |
| Geometry and density | Project pixels or points, with bounded scale | Check the smallest screen at practical content sizes |
| Reduced-motion treatment | Immediate, opacity, or a platform-provided alternative | Reach the same result and verify focus |

Persist only accepted values and the schema version. Keep temporary slider
state with the control surface. Apply chosen values at the component or shared
token owner, then reload and compare against the saved variant.

## Verification

Run the narrowest project-native checks that prove the studio is usable:

- Typecheck and lint the touched files.
- Add or run focused tests for deterministic motion model behavior.
- Use `agent-browser` for desktop and mobile screenshots.
- Check for horizontal overflow, clipped controls, console errors, reload
  stability, and reduced-motion behavior.
- Record the tested route, viewport sizes, command receipts, and artifact paths
  in the closeout.

## Hard Stops

- Do not deploy, replace a homepage, select the winning direction, or publish
  generated media unless Maroun explicitly asks.
- Do not spend credits or install global tools without approval.
- Do not bury product/design decisions inside code defaults; name the choice and
  leave the decision visible in the closeout.
