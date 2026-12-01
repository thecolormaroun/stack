---
title: Interruptible springs
applies_when:
  - Animating an interactive surface that can reopen or reverse before settling
  - Tuning transitions between direct manipulation and automatic motion
---

# Interruptible springs

Keep an interruptible interaction on one animation state. Retarget from its
current position and velocity where the runtime supports both. Give the main
surface a firm stop and limit visible overshoot to moments where elasticity
communicates the interaction. Use a short opacity change or an immediate state
change when spatial motion is unnecessary.

Verify rapid reversal and repeated input at normal speed. Watch for jumps,
queued transitions, and a final visual state that disagrees with the control.
See [the spring reference](resources/userinterface-wiki/) for motion studies.
