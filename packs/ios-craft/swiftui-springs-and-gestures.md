---
title: SwiftUI springs and gestures
applies_when:
  - Tuning SwiftUI motion after an interactive iOS drag or sheet gesture
  - Converting UIKit gesture release velocity into a native iOS transition
---

# SwiftUI springs and gestures

Keep direct manipulation tied to gesture state and settle the committed value
with a spring. In SwiftUI use `Spring(duration:bounce:)` to model the response
and `.spring(duration:bounce:)` when choosing an animation. For explicit
velocity handoff, project the end or pass normalized velocity to the animation
API that accepts it. Preserve the direction and account for the distance to
the destination. At zero remaining distance, settle immediately.

Test re-grab and reversal while moving, then a slow release and a fast release.
Track tuned values in [the SwiftUI tuning reference](resources/swiftui-tuning-reference.md).

[SwiftUI Spring](https://developer.apple.com/documentation/swiftui/spring)
