---
title: Safe areas and device chrome
applies_when:
  - Placing iOS content around system bars, sheet chrome, or the home indicator
  - Implementing safe-area behavior in SwiftUI, UIKit, or Expo on iOS
---

# Safe areas and device chrome

Use safe-area layout guides or insets to keep controls and text clear of system
chrome. A background can extend to the edge while its actionable content
remains within the inset. In SwiftUI let scroll containers, `.safeAreaInset`,
and native sheets own their respective boundaries.

For nested custom surfaces, align geometry with the native container and
derive matching corner radii from the actual inset where possible. Check
small and large devices, keyboard presentation, and intermediate sheet sizes
before fixing dimensions.

[Apple HIG: Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
