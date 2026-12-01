---
title: Apple HIG navigation and sheets
applies_when:
  - Choosing iOS navigation, a SwiftUI sheet, or UIKit modal presentation
  - Designing detents or a temporary task in an Expo iOS app
---

# Apple HIG navigation and sheets

Use native push navigation for hierarchy and a tab bar for persistent peer
destinations. Present a sheet for a short task with a clear completion or
dismissal path. Choose detents based on what the task requires and keep primary
actions reachable when the keyboard appears. Preserve standard interactive
dismissal unless a real data-loss risk requires confirmation.

Check back navigation, VoiceOver focus after dismissal, scrolling at each
detent, and the return to the parent task.

[Apple HIG: Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets)
