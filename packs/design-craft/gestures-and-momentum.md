---
title: Gestures and momentum
applies_when:
  - Designing drag, swipe, scroll-linked, or snap-point interactions
  - Choosing release behavior for a touch-driven or pointer-driven surface
---

# Gestures and momentum

Track the gesture directly while it is active. Establish axis intent before
capturing input from a competing scroll surface. Keep motion within meaningful
bounds, with resistance only when it communicates a limit.

On release, consider both traveled distance and projected endpoint. Keep the
release continuous with the last frame and offer an accessible action for every
essential gesture. Test a slow drag, a fast flick, a reversal, and cancellation.
See [interaction references](resources/userinterface-wiki/).
