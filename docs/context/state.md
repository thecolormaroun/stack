# Stack v2 state

## Gate 4 final review

- U8 covers the local `main` landing, host sync for Antigravity and Codex,
  Claude Code staging, and retirement of the Saturday job. The
  [one-page README](../../README.md) is the entry point for both operating modes.
- Host skill moves and the legacy links are recorded in the private
  `~/.local/share/stack/archive/2026-12-01-deduped-host-skills/manifest.json`.
  The pre-v2 restore archive also holds the original Saturday job TOML.
- Use the [review handoff](handoff.md) for the machine-local verification
  receipt and the checks that bind it to the landed commit.
- The Marble Habit Tracker pilot stays in `~/Projects/design-studio-gate2`.
  `~/Projects/design-studio` contains in-progress portfolio changes.

## Gate 3 evidence

- U6 defines the full factory flow, modular workstreams, and two delivery
  routes. Compound Engineering 3.40.0 resolved the exact web and iOS pack
  sets from temporary feature checkouts. A disposable Vite build served one
  HTTP 200 route. A keyboard action updated the live result and the candidate
  remained clean at the tested SHA.
- The SwiftUI tuning sheet typechecked against the iOS Simulator SDK with
  `DEBUG` on and off. Xcode returned exit 69 from
  `xcodebuild -checkFirstLaunchStatus`. Simulator launch and the complete
  native factory run still need runtime evidence.
- U7 adds proposal-only intake for GitHub repositories, trees and blobs,
  X posts, articles, and bookmark files. The offline mixed batch produced
  eight receipts, including two quarantines and one tracked duplicate. It
  routed SwiftUI resources to iOS craft, CSS guidance to design craft, and a
  GitHub link from a post to intake. The Git transfer, per-source size and
  file limits, and private receipt modes have regression coverage.
- `stack.py` is 800 lines. All 29 tests passed with
  `-W error::ResourceWarning`, including the micro-branch server lifecycle.
  Catalog refresh, validation, upstream check, sensitive-content scan, and
  Gitleaks passed.
- The existing Monday 09:00 Codex automation now has the v2 maintenance
  prompt, `gpt-6.2-sol`, and medium reasoning. TOML readback passed and the
  original is in the private archive at
  `update-last30days-skill.automation.toml.bak` (mode `0600`).
- The primary checkout was at
  `0da4f2e3c8598bbb807db2a90e014366094124eb`. Its NUL-delimited status
  matched all 399 entries in the archived baseline before cutover.

## Gate 2 evidence

- U4 extends micro-branch to nine takes, a responsive three-column board, and
  squash delivery to a feature branch. Tests cover branch creation, picking
  into an existing branch, protection of main, conflict rollback, archive tags,
  and serialized builds. The SwiftUI tuning sheet typechecked for the iOS
  Simulator with and without `DEBUG`.
- Stack validation covers 38 skills and both craft packs. The CLI is 798
  lines. All 23 stdlib tests passed in 8.938 seconds with Xcode's Git binary
  directly on PATH. The sensitive-content scan and Gitleaks passed.
- U5 lives in `~/Projects/design-studio-gate2` on `feat/marble-habit-pilot`
  at `bbffb81b1de8c32b8a8b34157c6fd37098570e6e`. Studio `pnpm check`,
  `pnpm typecheck`, and `pnpm build` passed with Node 24 and pnpm 12.16.1.
  Studio's package boundary exposes `motion/react` through Product's public
  Motion library. The existing Excalidraw patch uses `pagehide` for its
  page-exit listener to keep the Canvas console clean in current Chromium.
- The native Canvas contains six live previews at matched scale. The Open
  control enters each interactive study. Chromium verified the views at
  1440×900 and 390×844 with zero console or page errors, visible keyboard
  focus, completion and undo under both motion preferences, and touch
  drag, hold, reversal, and cancellation. DialKit saved the collector tray's
  marble scale from 78% to 81% in source and a new browser context rendered
  the saved default.
- After Gate 2, the primary Stack checkout still matched its original 399
  porcelain entries and commit `0da4f2e3c8598bbb807db2a90e014366094124eb`. The
  original Studio checkout matches its pre-U4 status and branch. The
  private snapshot is `~/.local/share/stack/archive/2026-12-01-design-studio-pre-u4/`
  with a verified checksum manifest and mode `0700`.

## Gate 1 baseline

The Gate 1 review branch is `feat/stack-v2-factory`, based on
`73136f944db1dd2a1d398a80fe10b7cacf2c6859` from `origin/main`. The primary
checkout stayed at `0da4f2e3c8598bbb807db2a90e014366094124eb`.

## Private restore evidence

The owner-local archive is `~/.local/share/stack/archive/2026-12-01-pre-v2/`
(mode `0700`). It contains a Git mirror with the local and fetched refs and
PR heads 48, 54, 55, and 56. The staged tree is
`89cd32fd7f4eb85500e107ddc455a310f7fba419`. The archive holds the raw index,
an export of staged changes, a full working-tree snapshot, and a SHA-256
manifest.

A restore to temporary directories reproduced both different versions of all
six `AM` files and matched all 399 porcelain entries (577 with untracked
directories expanded). The working snapshot covers 9,521 members, including
the ignored-file inventory. The separately restored
`~/.local/share/stack/archive/2026-12-01-host-skills.tar.gz` (mode `0600`)
covers 5,285 members and preserves symlink targets.

## Review surface

- 38 flat skills, including 20 core and 18 Emil bundles.
- Seven design rules, of which three carry explicit web triggers. Six iOS
  rules, each scoped to Apple mobile development.
- Antigravity, Codex, and optional Claude staging can be exercised with a
  temporary home. `doctor` reports host prerequisites independently of the
  staging and pack checks.
- The doctor targets are Codex CLI 0.171+ and Node 24. Use the desktop Codex
  binary and the Node 24 and pnpm 12 paths for host verification.
