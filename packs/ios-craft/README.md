# iOS craft

Put short, actionable rules at the pack root. Each `applies_when` trigger
names its native surface, such as iOS, SwiftUI, UIKit, or Expo. Start with
native behavior and verify the device interaction before adopting a custom
one. Use native points, Dynamic Type, and reduced-motion conventions.

Store references and examples in `resources/<slug>/REFERENCE.md`. Rename
imported skill entrypoints to `REFERENCE.md` and use pack-root-relative
`resources/` links. These files consume zero idle context tokens and load
when a rule or task calls for them.

Capture verified native implementation lessons with `ce-compound` and use
`$emil-learn-taste` to capture approved interaction judgments. Turn recurring
situations into rules and keep device-specific evidence in resources.
