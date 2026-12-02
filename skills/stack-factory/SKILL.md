---
name: stack-factory
description: Run a local-first web, iOS, Expo, or macOS product build, delegate a single stage, or ship a selected design from an app repository or Design Studio.
---

# Stack Factory

Record the brief, destination repository, platform, acceptance task, and any
authorized external target. Infer the platform from the brief or project.
Default to a web preview, iOS or Expo Simulator, or packaged local Mac app.
Read [CE stage contracts](references/ce-stage-contracts.md) and the matching
[platform profile](references/platform-profiles.md) before UI planning.

## Full

For `stack-factory full "<brief>"`, run the complete sequence unattended:

1. Frame the user and outcome with `$cpo`. Gather real-app flow comparables
   from any connected UI reference MCP or custom moodboard skill (such as
   Mobbin) when available, pair with `$blank-page` for outside-category
   analogous references, and use `$cdo` to select a direction. Capture the
   direction, tokens, interaction, accessibility, and acceptance criteria in
   `DESIGN.md`.
2. Run `ce-plan` and commit the design and plan before calling
   `ce-work mode:return-to-caller <plan>`.
3. Once work returns, run mandatory Emil-led `$stack-polish` on the working
   feature. Commit the polished result and record `candidate_commit_sha`.
4. Review and verify that exact candidate using the CE stage contracts. Open
   the verified local deliverable. Proceed to a PR, deployment, or TestFlight
   only when the user authorized that destination for this run.

## Modular workstreams

For `research` or `moodboard`, give parallel read-only subagents distinct
questions or reference domains. Collect source-attributed findings,
captures, or studies as isolated artifacts and use one composer to assemble
the requested brief or canvas. For `polish` or `verify`, delegate independent
inspection of the selected surface or candidate. One composer owns edits
during polish and reconciles the receipts during verification. Follow the
host's delegation policy and work serially if subagents are unavailable.
Stop at the requested stage and leave downstream stages for their own invocation.

## Send to Ship

Resolve the human-selected take, its saved parameters, and the destination.

- **In-repo app.** Run `mb.py pick <take> --into feat/<slug>` for a
  micro-branch take. Work from the resulting feature branch, including an
  existing feature branch when selected. Apply and reload the persisted
  parameters described in the platform and Studio references. Create a clean
  `candidate_commit_sha` with a nonempty `main...HEAD` diff, then run review,
  animation verification, platform QA, and authorized delivery.
- **Design Studio.** Follow [Studio graduation](references/studio-handoff.md)
  to deliver a built preview or adapt a handoff packet into a web, native
  iOS/SwiftUI, or Expo product repository.
