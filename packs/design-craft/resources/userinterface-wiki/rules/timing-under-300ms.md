## User Animations Under 300ms

User-initiated animations must complete within 300ms.

**Incorrect (exceeds 300ms limit):**

```css
.button { transition: transform 400ms; }
```

**Correct (within 300ms):**

```css
.button { transition: transform 200ms; }
```
