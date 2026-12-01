# Platform profiles

Use the `applies_when` triggers from the resolved packs to select the rules
that match the implementation. Web CSS guidance such as rem and text measure
applies only to actual web/CSS surfaces. Native views use native points,
typography, motion, and feedback.

| Platform | Pack IDs | Default delivery |
| --- | --- | --- |
| web | design-craft | Local HTTP preview |
| ios | design-craft, ios-craft | Running iOS Simulator app |
| expo | design-craft, ios-craft | Running iOS Simulator app or configured web target |
| macos | design-craft | Packaged, launched local .app |

## web

For Vite, wire `server: { port: Number(process.env.PORT) || 5173 }` while
preserving existing server options. During `$stack-polish`, use
`$emil-design-eng`, `$emil-animate`, `$emil-choreograph`, and
`$emil-gestures` for the selected surface. Save DialKit values to the view's
`.tsx` defaults and confirm them in a fresh browser context.

Run `ce-test-browser mode:pipeline current`. Require a passing receipt
with more than zero tested routes, an HTTP 200 from the preview, and real
interaction, keyboard, and reduced-motion checks. Record the preview URL.
Run `$live-site-health-check` for an authorized deployment.

## ios

Use `$emil-apple-design`, `$emil-write-swift`, and `$emil-mobile-native` in
`$stack-polish`. Use the tuning sheet for live exploration and write approved
spring, spacing, and haptic values into production `MotionTokens`. Keep
`MotionTuningSheet` and every entry point inside `#if DEBUG`.

Run `ce-test-xcode` with the selected scheme and iOS Simulator. Capture the
build, installed launch, primary task, screenshots, and console logs.
Exercise Dynamic Type at an accessibility size and the reduced-motion path.
Build Release and verify that the tuning type and its entry points are
excluded. Record the Simulator, scheme, and build configuration.

## expo

Use `$emil-mobile-native`, `$emil-animate-expo`, and `$emil-apple-design`.
Save approved parameters into the native animation and layout definitions.
Build the configured native target and use `ce-test-xcode` on iOS Simulator.
Exercise the acceptance task, gestures, and reduced motion and retain the
launch evidence. For a configured Expo web deliverable, also apply the web
profile to that surface and run the browser gate. A web-only target can use
the browser gate on its own.

## macos

Polish native SwiftUI/AppKit or the packaged desktop experience using the
app's window, menu, keyboard, and motion conventions. Run
`$local-mac-app-acceptance` on the built `.app` with an isolated data profile.
Verify code signing, scan the bundle for secrets, and exercise fresh launch,
reopen, and clean quit. Record the artifact path and acceptance evidence.
