---
title: iOS reduced motion and VoiceOver
applies_when:
  - Auditing SwiftUI or UIKit navigation under iOS Reduce Motion and VoiceOver
  - Making an Expo iOS gesture-driven flow accessible
---

# iOS reduced motion and VoiceOver

Read `@Environment(\.accessibilityReduceMotion)` in SwiftUI and skip large
travel or zoom transitions when it is enabled. Keep an immediate state
change or a brief opacity change and maintain the same available actions.

Give controls a meaningful label, value, and action. Use native controls when
they carry the right semantics. Use a custom accessibility rotor for navigation
through meaningful groups when the native grouping falls short. Exercise focus
through sheet open, action, dismissal, and restoration in VoiceOver, and
provide an accessible action for gesture-only shortcuts.

[Apple HIG: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
[SwiftUI accessibilityReduceMotion](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion)
