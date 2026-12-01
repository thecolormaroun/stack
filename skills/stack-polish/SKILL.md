---
name: stack-polish
description: Finish a selected interface using Emil Kowalski's interaction skills, platform craft rules, and source-backed tuning.
---

# Stack Polish

Open the working reference state and the selected direction. Identify concrete
friction in the task, layout, feedback, or interruption. Apply the smallest
changes that improve those moments and preserve the core interaction.

## Web, React, and Design Studio

Apply `packs/design-craft/`. Start with `$emil-design-eng` and
`$emil-animate`, then consult `$emil-choreograph` for related motion and
`$emil-gestures` for direct manipulation and release. Use
`$emil-improve-animations` to audit existing motion, with
`$fixing-motion-performance`, `$fixing-accessibility`, `$deslop`, and `$rams`
for the corresponding finishing checks.

Enforce the single-module Studio invariant for each `.tsx` view. Use
`@module/dialkit` with `useDialKit` and **Save to code** for live parameters.
Use `@module/design-workbench` for spatial Agentation notes when the work is
about placement and content. Mount one of these modules per view. See the
[web DialKit contract](references/web-dialkit-contract.md) for source writeback
and fresh-context verification.

## iOS, SwiftUI, and Expo

Apply `packs/ios-craft/`. Use `$emil-apple-design` for native controls and
structure and `$emil-write-swift` for SwiftUI state and code. Use
`$emil-mobile-native` to check touch behavior and mobile ergonomics, and
`$emil-animate-expo` for Expo animation implementation.

For SwiftUI, use a [debug tuning sheet](references/ios-debug-tuning-sheet.md)
to evaluate spring duration and bounce, projected gesture velocity, spacing,
concentric corners, and haptic feedback. Copy approved values back to
production motion constants. In Expo, use the same local-value workflow with
the native animation runtime and an existing development-only control surface.

## Verification

Use the [motion tuning checklist](references/motion-parameter-studio.md) and
`$review-animations`. Exercise repeated input, interrupted motion, and gesture
cancellation at normal speed. Run the same task with
`prefers-reduced-motion` or `accessibilityReduceMotion`. On web, verify
keyboard order, visible focus, and equivalent actions. On iOS, check large
Dynamic Type and VoiceOver with the device or Simulator. Verify saved values
in a new browser context or fresh launch, and bind the evidence to the
tested commit and platform.
