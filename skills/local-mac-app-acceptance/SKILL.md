---
name: local-mac-app-acceptance
description: "Package, smoke-test, install, and close out a local Mac app build with isolated data, code-signing proof, UI smoke, source-boundary checks, and an acceptance receipt. Use when Maroun asks to deliver or verify a local desktop app, Electron/Tauri/native shell, or installable Mac build."
---

# Local Mac App Acceptance

Use this skill after implementation is ready and the deliverable is an
installable Mac app. The goal is not just a build artifact; it is an acceptance
receipt proving the packaged app launches, respects local data boundaries, and
matches the source state being delivered.

## Source Order

1. Read the repo instructions, package scripts, build docs, and current git
   state.
2. Identify the exact app shell and package output path.
3. Prefer an isolated synthetic workspace or profile before touching Maroun's
   normal local data.
4. Record the source revision or build identifier used for the package.
5. Preserve dirty user work and never reset the checkout to force a clean build.

## Acceptance Flow

- Run the project-native tests, typecheck, build, and dependency/security checks
  proportionate to the app.
- Package the app from the verified source state.
- Verify code signing with the platform-native command.
- Inspect the package for accidental bundled raw personal records, secrets, or
  source material that should remain outside the app.
- Launch the packaged app against isolated synthetic data and exercise the core
  workflow.
- Reopen the app to confirm local persistence when persistence is part of the
  promise.
- Install to `~/Applications` only when the request clearly implies
  delivery or Maroun explicitly asks.
- Launch the installed app and confirm the critical path still works.
- For native wrappers that launch a separate helper, verify the running helper's
  app/bundle identity before UI attachment; the outer wrapper's plist alone does
  not prove the helper is targetable. Record unsupported attachment as an open
  UI gate, without changing trust settings or relaunching beyond authorization.
- Exercise normal window close or quit and verify owned child processes and
  listeners exit. API tests and forced cleanup do not prove native controls or
  normal quit work; report these acceptance results separately.
- When normal-profile data is needed, perform read-only checks first and clearly
  separate verified behavior from unverified integrations.

## Verification Gates

The closeout should include:

- Test, typecheck, build, package, audit, and code-signing receipts.
- The packaged app path and installed app path when installed.
- Isolated-data launch and reopen result.
- UI smoke evidence such as a screenshot, accessibility snapshot, or stable app
  state read.
- Source-boundary result for sensitive inputs.
- Any integrations intentionally left unverified, such as sign-in-gated AI or
  live account responses.

## Hard Stops

- Do not mutate personal finance/source data, secrets, credentials, production
  state, or external accounts as part of acceptance.
- Do not claim live AI/advisor behavior without a real sign-in and response
  receipt.
- Do not claim parity with a larger product from a subset of checked workflows.
- Do not leave debug listeners, temporary profiles, or synthetic data wired into
  the installed app.
