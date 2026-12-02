# Stack v2

- Build with [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin) 3.39+ for planning, implementation, and review.
- Choose from [39 flat skills](skills/), with 20 core bundles and 19 Emil Kowalski web and native bundles. Impeccable is retired.
- Load [Design Craft](packs/design-craft/) for universal and web guidance and [iOS Craft](packs/ios-craft/) for SwiftUI, Apple HIG, and Expo.

## Delegated mode · Software Factory

Give your agent `stack-factory full "<brief>"` for a `web`, `ios`, `expo`, or `macos` project. Stack takes it through design, build, Emil-led polish, and platform verification. The default deliverable is a local web preview, an app running in Simulator, or a local macOS `.app`.

Use `stack-factory research`, `stack-factory moodboard`, `stack-factory polish`, or `stack-factory verify` to delegate one stage. [Factory workflow](skills/stack-factory/SKILL.md)

## Embedded mode · Driver's Seat

1. **Explore.** Ask for `explore-directions` to compare 2–9 structurally different takes. Use Design Studio Canvas at 1440px and 390px, Paper or Figma, `micro-branch --max-takes 9` inside a web app, or Xcode Previews for native work.
2. **Polish.** Choose a take and run Emil-led `stack-polish`. On web, use `@module/dialkit` and **Save to code**. In SwiftUI, tune in the `#if DEBUG` `MotionTuningSheet` and apply the chosen values to the source.
3. **Ship.** Use `stack-factory ship` to integrate the take in an existing app branch or bring a **Studio Handoff Packet** into a web, iOS, or Expo repo. Review and platform QA run against the resulting commit. Name the destination if you want external delivery.

[Explore directions](skills/explore-directions/SKILL.md) · [Polish](skills/stack-polish/SKILL.md) · [Studio handoff](skills/stack-factory/references/studio-handoff.md)

## Ingest GitHub repos and X/Twitter bookmarks

Give `stack-ingest` a single link, a pasted batch, or a bookmark file. From this checkout, run:

```sh
python3 scripts/stack.py ingest <urls-or-file...> [--track]
```

Review the proposals before applying them. Approved material becomes a runnable bundle under `skills/`, a scoped rule in `packs/design-craft/` or `packs/ios-craft/`, or a `resources/<slug>/REFERENCE.md` that uses zero idle context tokens. Add `--track` to propose following an eligible creator. [Intake workflow](skills/stack-ingest/SKILL.md)

## Monday updates

At 9:00 AM on Mondays, the **Weekly Stack maintenance** Codex job runs `python3 scripts/stack.py update --stage-pr --push` from an isolated clone. It checks `emilkowalski/skills`, `mattpocock/skills`, and approved `--track` creators for eligible changes and brand-new skills. The registry enables discovery for Emil and opted-in creators and follows Matt's explicit selection. The job refreshes the Compound Engineering pin and the Antigravity plugin when newer, and opens or updates a review PR when there are changes.

## Install and check

Sync Stack for Antigravity and Codex, then check the installed links, pack resolution, and tool versions.

```sh
python3 scripts/stack.py sync
python3 scripts/stack.py doctor
```

To include Claude Code, run `python3 scripts/stack.py sync --with-claude` (or set `{"claude": true}` in `~/.config/stack/hosts.json`). In Claude Code, run `/plugin marketplace add EveryInc/compound-engineering-plugin` and then `/plugin install compound-engineering` if needed.

## Extending Stack & Work Machine Setup

For agent operating rules, work-only branch/pack overlays, and step-by-step instructions to add custom MCP-backed skills (e.g., a Mobbin MCP moodboard skill), read [AGENTS.md](AGENTS.md) and the [Agent Customization & Work Setup Guide](docs/agent-customization-guide.md).
