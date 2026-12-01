# Web DialKit contract

Use the Studio's `use-dialkit` skill and verify DialKit is enabled. For
parameter tuning, mount `@module/dialkit` alone in the view. For spatial
Agentation notes, mount `@module/design-workbench` alone. Read any recorded
spatial change from its owning project, then apply accepted values to the
component or token source.

Give the DialKit group a unique string literal and bind every dial to the value
the view reads. Keep defaults literal and in the same `.tsx` file so Studio can
rewrite them.

```tsx
import { useDialKit } from '@module/dialkit';

const tuning = useDialKit('Tray motion', {
  stiffness: [380, 240, 620, 10],
  damping: [30, 20, 48, 1],
});
```

1. Run the local Studio Vite dev server and open the permanent view route.
   The full view preview exposes the panel and the dev server handles source
   saves. Canvas embeds and production output use the defaults.
2. Modify a slider, observe its effect, then use **Save to code** for the
   accepted setting. Read back the exact source literal and review the diff.
3. Open the same route in a new incognito browser context. Verify the rendered
   value and panel default with fresh client state. Repeat the interaction
   with reduced motion and keyboard input.
