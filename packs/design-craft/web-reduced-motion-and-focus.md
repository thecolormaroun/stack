---
title: Web reduced motion and focus
applies_when:
  - Adding CSS or React motion to keyboard-operable web controls
  - Testing browser focus order and CSS prefers-reduced-motion
---

# Web reduced motion and focus

Keep focus visible with `:focus-visible` and maintain semantic DOM order.
When a modal opens, move focus into it and restore focus to its trigger on
close. Exercise those paths via keyboard while animations are active.

Respect `prefers-reduced-motion: reduce` in CSS and in JavaScript-driven
animation. Cut large translation, scale, parallax, and auto-scrolling under
reduced motion. Preserve state feedback through an immediate update or subtle
opacity change. Use [transition references](resources/transitions-dev-motion/)
when comparing timing and handoff.
