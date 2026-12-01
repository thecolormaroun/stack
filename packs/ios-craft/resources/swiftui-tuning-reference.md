# SwiftUI tuning reference

Record the native surface, simulator model, OS, text size, and accessibility
settings. Keep current values and a candidate next to each other.

| Parameter | Record | Verify |
| --- | --- | --- |
| Settle | Spring duration in seconds and bounce | Release at low and high velocity, then reverse during the settle |
| Geometry | Sheet detents, insets, radii, and spacing in points | Peek, full, keyboard-visible, and smallest device |
| Gesture | Axis intent, release position, and velocity source | Fling, cancel, re-grab, and VoiceOver action |
| Accessibility | Reduce Motion substitution and adjustment at larger text sizes | Same result, preserved focus, and reachable primary action |

Keep tuning controls in DEBUG builds. When applying a selected setup, move
the chosen values into the owning Swift constants and check parity after a
fresh launch. Recheck tactile feedback on a supported physical device.
