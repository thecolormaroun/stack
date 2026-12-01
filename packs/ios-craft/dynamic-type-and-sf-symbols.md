---
title: Dynamic Type and SF Symbols
applies_when:
  - Designing SwiftUI or UIKit type roles and SF Symbols on iOS
  - Checking an Expo iOS interface with larger accessibility text sizes
---

# Dynamic Type and SF Symbols

Use semantic Dynamic Type styles and `@ScaledMetric(relativeTo:)` for a
small number of dimensions tied to text. Reflow rows into vertical layouts
when space becomes limited. Leave essential labels and actions reachable at
the largest supported text size.

Choose SF Symbols rendering mode deliberately. Use monochrome for clear
control labels, hierarchical when depth communicates structure, and palette
or multicolor only where color carries a meaningful visual role. Supply an
accessibility label for icon-only controls and hide decorative duplicates.

[Apple HIG: Typography](https://developer.apple.com/design/human-interface-guidelines/typography)
[Apple HIG: SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols)
