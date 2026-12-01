---
title: Haptics and sensory feedback
applies_when:
  - Adding SwiftUI sensoryFeedback to an iOS action or selection
  - Choosing UIKit or Expo haptics for a confirmed iOS state change
---

# Haptics and sensory feedback

Use feedback for a meaningful detent, selection change, or confirmed result.
Use SwiftUI `.sensoryFeedback` with a trigger representing the semantic event.
Avoid feedback on every drag frame or repeated feedback from rerendering.
Keep a visible or spoken confirmation for important outcomes. Verify the
intended feel and cadence on a physical supported device.

[Apple HIG: Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)
[SwiftUI SensoryFeedback](https://developer.apple.com/documentation/swiftui/sensoryfeedback)
