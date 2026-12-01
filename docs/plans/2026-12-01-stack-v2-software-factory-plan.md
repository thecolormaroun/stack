---
title: Stack v2 Personal Software Factory and Design-Build Toolkit - Plan
type: refactor
date: 2026-12-01
deepened: 2026-12-01
artifact_contract: ce-unified-plan/v1
product_contract_source: ce-brainstorm
execution: code
origin: Stack-Brainstorm-and-Exact-Planning-Inputs.md
---

# Stack v2 Personal Software Factory and Design-Build Toolkit - Plan

## Goal Capsule

- **Objective:** Maroun can understand his entire AI toolkit in two minutes, ingest saved GitHub repos and X/Twitter bookmarks (web, iOS, Expo, macOS) in one step without blowing host context budgets, keep tracked skill creators like Emil Kowalski and Compound Engineering automatically up to date, and build software in **Antigravity** and **Codex** (with one-command **Claude Code** re-enablement anytime) either by **delegating** (idea-to-live factory or parallel research/mood-board workstreams) or staying **embedded in the driver's seat** (exploring directions on a spatial canvas, tuning polish/motion live, and saying *"send to ship"*).
- **Means:** Archive all dirty/index/PR history safely, delete **Impeccable** and the 25,300-line Python governance bureaucracy, build Stack v2 on top of live **Compound Engineering 3.39+** with a `<=800`-line CLI (`scripts/stack.py`), ~22–26 curated skill bundles, platform-scoped Compound Packs (**`packs/design-craft/`** + **`packs/ios-craft/`**), a repointed Monday Codex auto-updater for tracked upstreams, prove 3-take Emil-driven finishing craft on a live screen first, and cut over hosts cleanly (KTD1–KTD10).
- **Authority hierarchy:** Maroun's explicit per-job autonomy and delivery-destination choice > target project's `DESIGN.md` and single-module saved refinement state > Stack workflow and platform pack rules (`design-craft` / `ios-craft`) > optional defaults.
- **Stop conditions:** Switching or cleaning any checkout/host directory before byte-verified archive restore checks pass; advancing UI work unless `packs-resolve.py` resolves expected pack(s) in `roots` with `errors == []`; accepting review/QA on an uncommitted tree or mismatched commit SHA; or performing any external mutation (push, PR, deploy, paid API spend, cross-model peer review) without explicit per-job authorization.

---

## Product Contract

### Summary

Turn Stack from a 25,300-line compliance bureaucracy into a lean, device-aware **Personal Software Factory + Design/Craft Layer** built on top of **Compound Engineering 3.39+** across **Antigravity** and **Codex** (with instant `--with-claude` setup when Maroun re-subscribes to Claude). Stack drops **Impeccable** entirely and doubles down on **Emil Kowalski's web + iOS/Swift/Expo skills**, Maroun's design philosophy, spatial canvas exploration (**Design Studio Canvas**, **Paper/Figma**, **`micro-branch`**), platform-scoped Compound Packs (**`design-craft`** for web/universal + **`ios-craft`** for iOS/SwiftUI/Expo), native Simulator/Mac QA (`ce-test-xcode`, `local-mac-app-acceptance`), a weekly scheduled upstream updater for Emil/CE/future tracked creators, and batch-capable **`stack-ingest`** for GitHub repos and X bookmarks.

### Problem Frame

Stack accumulated strong craft skills buried inside **25,347 lines of Python governance infrastructure**—1.3× larger than all `SKILL.md` files combined:
- **Blown host context budgets & unwanted presets:** `~/.codex/skills` currently holds **198 Stack skills plus 197 other standalone `SKILL.md` files**, causing Codex CLI to drop 141 skills and strip all descriptions; meanwhile, **Impeccable**'s 21 imported skills take up a fifth of the catalog while producing output Maroun dislikes.
- **Git, CI, and scheduler entanglement:** The primary checkout sits on an August branch (`0da4f2e`) with **399 dirty entries** (including 6 `AM` dual-version files), while `origin/main` is 45+ PRs ahead, `.github/workflows/security-scan.yml` calls four retiring scripts, and two active Codex automations (`update-last30days-skill` and `weekly-design-intelligence-loop`) call retiring maintenance/weekly runners.
- **Host & device coverage gaps:** Stack lacked an Antigravity plugin target, lacked a 1-command toggle to re-enable Claude Code later, blocked `motion/react` imports inside Design Studio's `product` system guard, crashed when `@module/dialkit` and `@module/design-workbench` mounted together, and assumed web-only browser steps where Maroun also builds native **iOS (SwiftUI/Expo)** and **macOS** apps and saves iOS GitHub repos and X bookmarks.

### Key Decisions

- **Radical simplification + complete removal of Impeccable.** Preserve all dirty/index/PR state in a restore-verified owner-local archive, retire the 25k-line governance plumbing into a `<=800`-line `scripts/stack.py`, and delete **Impeccable** across Stack (`skills/imported/impeccable/`), `upstreams.json`, and host skill directories `(session-settled: user-directed — Impeccable output rejected; Stack must stay lean and legible in two minutes)`. Governs R1, R2, R10.
- **Antigravity + Codex active today, plus 1-command `--with-claude` readiness.** Sync natively to Antigravity and Codex on top of live Compound Engineering 3.39+, while preserving `.claude-plugin/plugin.json` and `stack.py sync --with-claude` so re-subscribing to Claude later is a single command `(session-settled: user-directed — matches current setup and planned Claude return)`. Governs R3.
- **Automatic scheduled updates for Compound Engineering, Emil, and future tracked creators.** Repoint the existing Monday 09:00 AM Codex automation (`update-last30days-skill`) to run `stack.py update --stage-pr` in an isolated clone—refreshing CE 3.39+ and pulling **both updated skills and newly added upstream skills** from `"tracking": "auto"` repos (`emilkowalski/skills`, `mattpocock/skills`, `ibelick/ui-skills`, plus any creator repo ingested with `--track`) `(session-settled: user-directed — ensures Emil's new skills and future tracked repos stay fresh automatically)`. Governs R2, R11, R13.
- **Canvas-first flexibility + Emil-led finishing (`stack-polish`).** Anchor greenfield/9-direction code-backed exploration in Design Studio Canvas (`motion` + `390px` enabled) alongside Paper/Figma and `micro-branch` (`--max-takes 9`), and power `stack-polish` exclusively with **Emil's motion/UI/native suite + Maroun's taste packs + live parameter controls** (DialKit on web; `#if DEBUG` SwiftUI parameter sheet on iOS), proving a 3-take screen pilot before global cutover `(session-settled: user-directed — finishing quality is top priority)`. Governs R6, R7, R8, R9.
- **First-class multi-device profiles (`web`, `ios`, `expo`, `macos`) + batch GitHub/X ingestion.** Split standing rules into situational **`packs/design-craft/`** (universal + web CSS) and **`packs/ios-craft/`** (SwiftUI, HIG, springs, haptics, Dynamic Type), route verification to `ce-test-browser` (web), `ce-test-xcode` (iOS Simulator), or `local-mac-app-acceptance` (macOS), and support single or batch GitHub/X URL intake via `stack-ingest` `(session-settled: user-directed — supports saved iOS GitHub repos, Twitter bookmarks, and device-native builds)`. Governs R4, R7, R9, R10, R11, R14.

### Requirements

#### Safe Archive, Simplification, Host Sync & Auto-Updates
- R1. Capture 100% of the dirty `0da4f2e` checkout (preserving staged index and working-tree versions of `AM` files separately, plus untracked/ignored inventory), local `main`, fetched `origin/main` (`>=738d010`), draft PR heads (`#48`, `#54`, `#55`, `#56`), and host skill folders in a restore-verified owner-local archive before modifying any primary checkout or host directory.
- R2. Replace retired governance scripts with one stdlib Python CLI (`scripts/stack.py`, `<=800` LOC) owning `validate`, `sync`, `doctor`, `update`, and `ingest`, while updating `.github/workflows/security-scan.yml` (retaining `gitleaks` and `scripts/security/scan-sensitive-content.sh`) and disabling `weekly-design-intelligence-loop`.
- R3. Register Stack via **one canonical route per active host** (**Antigravity** + **Codex**) alongside live **Compound Engineering 3.39+**, archive stray `~/.codex/skills` / `~/.agents/skills` duplicates (including all `impeccable` copies) in a backed-up cutover step, verify zero Codex context-budget warnings, and support **`stack.py sync --with-claude`** (preserving `.claude-plugin/plugin.json` + `~/.claude/skills/stack` installation + CE setup helper) for instant future Claude Code onboarding.
- R13. Keep **Compound Engineering**, **Emil's skills** (`emilkowalski/skills`), and any future `"tracking": "auto"` upstream repos current via `stack.py update [--stage-pr]` driven by the repointed Monday 09:00 AM Codex scheduled automation—detecting **both modified skills and newly added upstream skills**, running `stack.py validate` + safety/license checks in a clean worktree, and opening a reviewable PR (plus syncing live CE plugins).

#### Multi-Device Delegated Factory & Modular Workstreams (`web` | `ios` | `expo` | `macos`)
- R4. Support **unattended full factory runs** (`stack-factory full "<brief>"`) across `web`, `ios`, `expo`, and `macos` targets: silently default to local preview/Simulator launch when no external target (`pr` / `deploy` / TestFlight) is named, verify matching pack(s) (`design-craft` and/or `ios-craft`) resolve in `packs-resolve.py` `roots` with `errors == []`, commit framing/design/plan cleanly before `ce-work mode:return-to-caller`, execute **mandatory Emil-powered `stack-polish`**, and pass commit-bound platform QA (`ce-test-browser`, `ce-test-xcode`, or `local-mac-app-acceptance`).
- R5. Support **modular delegated workstreams** (`stack-factory research`, `stack-factory moodboard`, `stack-factory polish`, `stack-factory verify`): fan out parallel subagents returning isolated artifacts assembled by a single composer onto a canvas or brief, stopping cleanly at that stage's deliverable.

#### Embedded Mode ("Driver's Seat") & Two-Route Ship Handoff
- R6. Support **multi-direction spatial exploration** (`explore-directions`, 2–9 structurally distinct takes): use **Design Studio Canvas** (`motion` + `390px` `Phone` screen enabled), **Paper MCP / Figma**, or **`micro-branch`** (`--max-takes 9` on a 3-column CSS Grid) for web/mobile-feel studies, plus Paper/Figma or Xcode Previews / Simulator snapshots for native iOS/macOS takes.
- R7. Deliver **Emil-led multi-path finishing & live manipulation** (`stack-polish`, zero Impeccable dependencies): apply Emil's web skills (`emil-design-eng`, `emil-animate`, `emil-choreograph`, `emil-gestures`, `emil-improve-animations`) or native skills (`emil-apple-design`, `emil-write-swift`, `emil-mobile-native`, `emil-animate-expo`) plus `packs/design-craft/` & `packs/ios-craft/` to build runnable variants, wire live parameter controls (**`@module/dialkit`** on web; **`#if DEBUG` SwiftUI tuning sheet** on iOS), and verify motion + accessibility (`prefers-reduced-motion` / `accessibilityReduceMotion`, keyboard / Dynamic Type).
- R8. Enforce **single-owner parameter persistence**: in Design Studio, mount **`@module/dialkit` alone** (*Save to code* → `.tsx` literals) or **`@module/design-workbench` alone** (Agentation notes + `_design/state.json` → `.tsx` literals at closeout), never both in one `.tsx` file; on iOS, export tuned SwiftUI debug-sheet values back into Swift `Spring`/layout constants and gate out debug UI outside `DEBUG`; in Paper/Figma, translate node IDs + captures into `## Canvas Delta` in `DESIGN.md`.
- R9. Provide **explicit commit-bound "Send to ship" routes** (`stack-factory ship`, requiring clean `candidate_commit_sha` and `main...HEAD` diff): (1) *In-Repo App Route* (`web`, `ios`, `expo`, `macos`) integrating the picked branch/take and running commit-bound code review + platform QA (`ce-test-browser` / `ce-test-xcode` / `local-mac-app-acceptance`), and (2) *Design Studio Graduation Route* publishing a Studio preview OR extracting a **Studio Handoff Packet** into a destination web or native iOS/Expo repo for `ce-work mode:return-to-caller` adaptation and QA.

#### Curation, Platform Packs, and Batch GitHub/X Ingestion
- R10. Delete all 21 **Impeccable** skills and curate Stack to **`20..28` (target `~23`) self-contained top-level skill bundles** (`skills/<slug>/SKILL.md` only, dissolving nested `cdo/` sub-skills and rescuing `local-mac-app-acceptance` + Emil's full web/iOS/Swift/Expo suite) alongside **two native Compound Packs**: **`packs/design-craft/`** (6–8 universal + web-scoped rules) and **`packs/ios-craft/`** (5–8 iOS/SwiftUI/HIG/haptics rules), each backed by zero-idle-token `resources/` (`SKILL.md` renamed to `REFERENCE.md`).
- R11. Support **single and batch URL ingestion (`stack-ingest` + `stack.py ingest`)** for **GitHub repos/folders, X/Twitter bookmark links, and articles**: quarantine-fetch without executing remote code, tag target platform (`web`, `ios`, `expo`, `macos`, `universal`), offer `--track` to add active creator repos to Monday auto-updates, and place approved items into `skills/`, `packs/{design-craft,ios-craft}/*.md`, or zero-token `resources/`.
- R12. Compound build and taste lessons cleanly across platforms: pair `ce-compound` (`docs/solutions/`) with `emil-learn-taste` (`DESIGN.md` updates from DialKit or SwiftUI tuning sessions), promoting recurring rules into `packs/design-craft/` or `packs/ios-craft/`.
- R14. Prevent cross-platform rule pollution: web-only rules in `packs/design-craft/` (such as CSS `rem` units or `66ch` measure) must scope `applies_when` explicitly to web/CSS surfaces so iOS/SwiftUI builds receive `packs/ios-craft/` (points, Dynamic Type, `Spring`, `sensoryFeedback`) without conflicting CSS advice.

### Acceptance Examples

- AE1. **Real-screen 3-take Emil craft pilot (First Gate, zero Impeccable).** Covers R6, R7, R8, R10. On Design Studio Canvas (`motion` + `Phone: 390` registered), Stack builds three structurally distinct interactive takes of the marble habit tracker (*spatial shelf*, *editorial timeline*, *tactile spring-gesture tray*) driven by `packs/design-craft/` + `emil-design-eng` / `emil-animate` / `emil-gestures`. Maroun tunes springs via `@module/dialkit` (*Save to code*), verifies incognito reload parity at `1440px` and `390px` plus reduced-motion/keyboard checks, and signs off before global cutover.
- AE2. **Delegated full factory — Web or Native iOS.** Covers R4, R7, R9, R14. For a web brief, `stack-factory full` runs through `ce-work mode:return-to-caller` → `stack-polish` → `ce-test-browser` (`HTTP 200` preview). For an iOS SwiftUI brief (*"Build the marble habit tracker as a native iOS app"*), `stack-factory full` grounds in `packs/ios-craft/`, invokes `emil-apple-design` + `emil-write-swift` + `emil-mobile-native` during `stack-polish`, and verifies build, Simulator launch, screenshots, and logs via **`ce-test-xcode`**.
- AE3. **Scheduled Monday auto-update catches a brand-new Emil skill.** Covers R13. Upstream `emilkowalski/skills` adds a new skill folder. Monday's Codex automation runs `stack.py update --stage-pr` in an isolated clone, imports the new skill + updates commit pins in `upstreams.json`, passes `stack.py validate` + safety/license gates + unit tests, opens a clean PR, and refreshes Compound Engineering.
- AE4. **Batch ingestion of saved iOS GitHub repos & X bookmarks.** Covers R10, R11, R14. Maroun pastes 6 saved iOS/SwiftUI GitHub and X links in chat (*"ingest these iOS bookmarks"*). `stack-ingest` runs `stack.py ingest` across all 6 in quarantine, marks an active SwiftUI-skills creator repo `--track` (`"tracking": "auto"`), adds 1 genuinely distinct callable iOS skill to `skills/`, distills 2 SwiftUI spring/sheet techniques into `packs/ios-craft/`, stores 2 shader/reference repos as zero-token `packs/ios-craft/resources/`, and skips 1 duplicate—keeping Codex context warnings at zero.
- AE5. **One-command Claude Code re-enablement.** Covers R3. When Maroun reactivates a Claude subscription, running `python3 scripts/stack.py sync --with-claude` stages `~/.claude/skills/stack` with `.claude-plugin/plugin.json`, prints/runs the CE 3.39+ marketplace install, and verifies Claude plugin visibility in `stack.py doctor`.

### Scope Boundaries

- **In scope:** Dual-state owner-local backup & `cdo`/PR reconciliation; **complete deletion of Impeccable**; clean worktree v2 build; CI update; repointing Monday Codex auto-updater + retiring Saturday X-bookmark loop; `<=800`-line `scripts/stack.py` (including `sync --with-claude`, `update --stage-pr`, and single/batch `ingest`); `20..28` clean skill bundles (including `local-mac-app-acceptance` and full Emil web/iOS/Swift/Expo suite); **`packs/design-craft/` + `packs/ios-craft/`**; Studio `motion` + `390px` readiness & 3-take craft pilot first; multi-device `stack-factory`, `explore-directions`, `stack-polish`, `stack-ingest`; host cutover & 1-page `README.md`.
- **Considered and NOT built (Non-Goals):**
  - *Impeccable skill suite:* Deleted completely from `skills/`, `upstreams.json`, `~/.agents/skills`, and `~/.codex/skills` per Maroun's direction.
  - *Old 14k-line GBrain / Field Theory autonomous X-bookmark scraper:* Replaced by intentional single/batch URL & bookmark-list ingestion (`stack-ingest`) plus the lean Monday `stack.py update` upstream sync.
  - *Custom JSON router (`commands.json`) and SQLite run-state server (`stack-run-state.py`):* Replaced by native host skill routing, explicit CE 3.39 flags, and commit-bound git receipts.
  - *Lossless 2-way Figma/Paper AST compiler:* Handled honestly via Canvas Delta specs and Studio Handoff Packets.
- **Deferred to Follow-Up Work:**
  - Physical iPhone USB device deployment automation (v2 targets iOS Simulator via `ce-test-xcode` and local `.app` builds via `local-mac-app-acceptance`).
  - Cross-host skill-usage telemetry (`usage.jsonl`).

---

## Planning Contract

### Key Technical Decisions

- KTD1. **Owner-local dual-state archive + clean worktree build off fetched `origin/main`.** Create an owner-local `0700` archive under `~/.local/share/stack/archive/2026-12-01-pre-v2/` storing separate refs for `HEAD` (`0da4f2e`), the staged index tree (`git write-tree` preserving staged versions of the 6 `AM` files), the working tree + untracked files (including `local-mac-app-acceptance` and `motion-parameter-studio`), local `main`, fetched `origin/main` (`>=738d010`), and draft PR heads (`#48`, `#54`, `#55`, `#56`). Build and pilot v2 in a clean git worktree before switching the primary checkout. Governs R1.
- KTD2. **Delete Impeccable + reconcile `cdo`, PRs `#54`/`#55`/`#56`, and `local-mac-app-acceptance`.** Remove `skills/imported/impeccable/` (all 21 skills) and purge Impeccable from `upstreams.json` and `THIRD_PARTY_NOTICES.md`. Reconcile the 6–9 diverged `cdo` files, port `emil-gestures` and `emil-learn-taste` from `#54` (keeping Emil's full 18-skill web + native collection intact or cleanly bundled), rescue `local-mac-app-acceptance` and `motion-parameter-studio` from the dirty archive, adopt `#55`/`#56`'s 8 David retirements, and write fresh v2 `AGENTS.md` + `docs/context/*.md`. Governs R1, R10.
- KTD3. **Focused `<=800`-LOC `scripts/stack.py` with `--with-claude` support and exact staging boundaries.**
  1. `validate`: enforces `SKILL.md` strictly at `skills/<slug>/SKILL.md` (`depth == 2`, zero nested `SKILL.md` in `skills/` or `packs/`), validates pack YAML + pack-root-relative `resources/...` links, and runs `scripts/security/scan-sensitive-content.sh`.
  2. `sync [--with-claude] [--dry-run] [--stage-only]`: stages `<staged-dir>/{.antigravity-plugin/plugin.json,.claude-plugin/plugin.json,skills,packs}` (omitting root `AGENTS.md` and `rules/` so Antigravity `agy plugin validate --strict` passes with zero global rule leaks); installs into Antigravity via `agy plugin install <staged-dir>`; symlinks `~/.codex/skills/stack` strictly to `<staged-dir>/skills`; and when `--with-claude` (or `hosts.json` `"claude": true`) is passed, atomically syncs `~/.claude/skills/stack` and prints/verifies Claude Code CE 3.39+ plugin setup.
  3. `doctor`: verifies `'design-craft'` and `'ios-craft'` in `packs-resolve.py` `roots` with `errors == []`, checks Antigravity + Codex (+ optional Claude) visibility and Codex CLI `0.171+` PATH priority, checks Studio Node 24 / `pnpm-12.16.1` and Xcode/Simulator readiness when present, and checks total skill-budget headroom.
  4. `update [--check | --stage-pr]`: tracks `"tracking": "auto"` repos (KTD10).
  5. `ingest <url-or-file...> [--track] [--json]`: single/batch sandbox preflight (KTD9).
  Update `.gitignore` and `.github/workflows/security-scan.yml` accordingly. Governs R2, R3, R10, R11, R13.
- KTD4. **Platform-scoped Compound Packs (`packs/design-craft/` + `packs/ios-craft/`) with worktree-safe config.** Ship two sibling packs under `packs/`:
  - `packs/design-craft/` (6–8 cohesive rules): universal hierarchy/motion rules (`calm-system1-hierarchy.md`, `interruptible-springs.md`, `gestures-and-momentum.md`, `surfaces-and-concentric-radii.md`) plus explicitly **web/CSS-scoped** rules (`web-typography-and-measure.md`, `web-reduced-motion-and-focus.md`, `web-layout-and-grids.md`).
  - `packs/ios-craft/` (5–8 cohesive rules): explicitly **iOS/SwiftUI/UIKit/Expo-scoped** rules (`apple-hig-navigation-and-sheets.md`, `swiftui-springs-and-gestures.md`, `haptics-and-sensory-feedback.md`, `dynamic-type-and-sf-symbols.md`, `safe-areas-and-device-chrome.md`, `ios-reduced-motion-and-voiceover.md`).
  Rename all `SKILL.md` files inside `resources/` subdirectories to `REFERENCE.md`, use pack-root-relative `resources/...` paths, and declare the project's matching pack(s) (`pack: [design-craft]` for web; `pack: [design-craft, ios-craft]` for iOS/Expo/multi-platform) in tracked `.compound-engineering/config.yaml` (checking `packs-resolve.py --declared-only` first so git worktrees inherit packs with zero duplicate-id errors). Governs R4, R7, R10, R12, R14.
- KTD5. **Self-contained bundle flattening (`20..28` bundles, zero nested `SKILL.md`).** Flatten kept skills into `skills/<skill-name>/` with complete dependency trees (`illo`, `stageshow`, `micro-branch`, `blank-page`, `cpo`, `cdo`, Emil's web + iOS/Swift/Expo skills, `deslop`, `rams`, `baseline-ui`, `fixing-accessibility`, `fixing-motion-performance`, `review-animations`, `matt-tdd`, `react-doctor`, `local-mac-app-acceptance`, `live-site-health-check`), dissolving `cdo`'s 8 nested sub-skill folders into `cdo/references/*.md`. Governs R3, R10.
- KTD6. **Multi-surface exploration & crash-safe live parameter tuning (Web DialKit + iOS `#if DEBUG` Sheet).**
  - *Web / Greenfield Canvas:* Register `motion` (`14.13.0`) and `{ name: 'Phone', width: 390 }` in Design Studio's `product` system; enforce **One Refinement Module per Studio View** (`@module/dialkit` *Save to code* alone by default, or `@module/design-workbench` alone for Agentation notes—never both in one `.tsx` file); upgrade `mb.py` to `MAX_TAKES_CEILING = 9`, `pick --into <branch>`, and 3-column CSS Grid.
  - *iOS / SwiftUI / Expo:* Explore via Paper / Figma, Design Studio `390px` interactive feel prototypes, or Xcode Previews; in `stack-polish`, wire a lightweight **`#if DEBUG` SwiftUI Tuning Sheet** (sliders for spring `response`, `dampingFraction`, bounce, spacing, corner radius) whose chosen values write back into clean Swift constants before release builds. Governs R6, R7, R8, R9.
- KTD7. **Platform-aware `stack-factory` stage contracts (`web` | `ios` | `expo` | `macos`).**
  - *Intake:* Detect or accept target platform (`web`, `ios`, `expo`, `macos`); default silently to local preview / Simulator / `.app` smoke launch unless external `pr` / `deploy` is named; initialize baseline `main` commit + `feat/<slug>` branch; declare matching pack(s) (`design-craft` and/or `ios-craft`) in tracked `.compound-engineering/config.yaml` and verify in `packs-resolve.py` `roots`; set `cross_model_review_mode: off` unless peer review is authorized; and for Vite web apps configure `server: { port: Number(process.env.PORT) || 5173 }`.
  - *Pre-build clean commit & build:* Commit `DESIGN.md` + `ce-plan` artifact cleanly on `feat/<slug>`, invoke `ce-work mode:return-to-caller <plan>`, then run mandatory Emil-led `stack-polish` (`emil-animate`/`emil-gestures` on web; `emil-apple-design`/`emil-write-swift`/`emil-mobile-native`/`emil-animate-expo` on iOS/Expo) and create a clean `candidate_commit_sha`. Governs R4, R5, R9, R14.
- KTD8. **Commit-bound platform verification & two-route `ship`.** Require clean `candidate_commit_sha` (`git status --porcelain` empty), run `ce-code-review mode:agent base:main plan:<path>` + `review-animations`, and dispatch the platform QA gate:
  - `web`: `ce-test-browser mode:pipeline current` (`>0` routes) + `HTTP 200` preview check.
  - `ios` / `expo`: `ce-test-xcode` (Simulator build, launch, screenshots, console logs, Dynamic Type & reduced-motion checks).
  - `macos`: `local-mac-app-acceptance` (isolated data profile, code-signing check, bundle secret scan, launch/reopen & clean quit).
  Invalidate receipts on any subsequent edit/commit. Support both **In-Repo App Delivery** and **Studio Graduation** (**Studio Handoff Packet** → destination web or native iOS/Expo repo adaptation). Governs R4, R8, R9, R14.
- KTD9. **Single & batch GitHub / X-bookmark ingestion (`stack-ingest` + `stack.py ingest`).** `stack.py ingest <url-or-file...> [--track] [--json]` accepts one URL, multiple URLs, or a newline-delimited bookmark file (GitHub repo/tree URLs, X/Twitter URLs extracting linked repos/tweet text, or raw Markdown URLs), enforces `<=25 MB` / `<=200` files / zero symlink escapes / zero code execution per item, tags platform (`web`, `ios`, `expo`, `macos`, `universal`), and writes `.local/ingest-proposals/<slug>.json`. `stack-ingest` presents a concise batch/single placement table (*add-skill*, *merge-into*, *add-pack-rule* in `design-craft` or `ios-craft`, *add-resource*, or *skip*), optionally registers `--track` repos in `registry/upstreams.json` (`"tracking": "auto"`), and runs `stack.py sync` on approval. Governs R2, R11, R14.
- KTD10. **Lean Monday auto-update loop (`stack.py update` + Codex `update-last30days-skill` cron).** `registry/upstreams.json` marks active multi-skill creator repos (`emilkowalski/skills`, `mattpocock/skills`, `ibelick/ui-skills`, plus future `--track` repos) as `"tracking": "auto"` (with optional `include` globs or `"discover_new": true` for Emil so brand-new skills Emil adds upstream are automatically pulled in!). `python3 scripts/stack.py update --stage-pr` clones each `"auto"` repo at shallow `HEAD`, diffs against recorded commit pins, imports updated + new skills through the same `validate` + hazard/license/collision checks, updates `source.json` + `THIRD_PARTY_NOTICES.md`, and opens/refreshes a single `codex/stack-upstream-sync` PR. Repoint `~/.codex/automations/update-last30days-skill/automation.toml` (Mondays 09:00 AM, `gpt-6.2-sol`) to run this clean isolated-clone flow + refresh live `compound-engineering` plugins on Antigravity and Codex. Governs R13.

### High-Level Technical Design

```mermaid
flowchart TB
  subgraph Repo["Stack v2 Domain Package (~/Projects/stack)"]
    CLI["scripts/stack.py (<=800 LOC)\nvalidate | sync (--with-claude) | doctor | update | ingest"]
    SK["skills/ (20..28 Clean Bundles — Zero Impeccable)\nstack-factory · explore-directions · stack-polish · stack-ingest\ncpo · cdo · blank-page · micro-branch · stageshow · illo\nemil-* (Web + iOS/Swift/Expo) · local-mac-app-acceptance"]
    PK["Platform-Scoped CE Packs\n• packs/design-craft/ (Universal + Web)\n• packs/ios-craft/ (SwiftUI, HIG, Haptics)\n+ zero-token resources/ (REFERENCE.md)"]
    UP["Monday Auto-Updater (Codex Cron)\nRefreshes CE 3.39+ & pulls modified + NEW skills\nfrom Emil & --track repos -> validated PR"]
    CLI --> SK
    CLI --> PK
    UP --> CLI
  end

  subgraph Hosts["Synced Hosts"]
    AG["Antigravity (Active)\nagy plugin install <stage> + CE 3.39+"]
    CX["Codex (Active)\n~/.codex/skills/stack -> <stage>/skills + CE 3.39+"]
    CL["Claude Code (1-Cmd Ready)\nstack.py sync --with-claude"]
  end

  Repo -->|"stack sync"| AG
  Repo -->|"stack sync"| CX
  Repo -.->|"--with-claude"| CL

  subgraph Pipeline["Multi-Device Factory & Embedded Workbench (Web · iOS · Expo · macOS)"]
    direction LR
    EMB["EMBEDDED STUDIO\n• Studio Canvas / Paper / Figma / mb.py / Xcode Previews\n• Emil-led stack-polish (3 takes)\n• Web DialKit OR iOS #if DEBUG Tuning Sheet"]
    FAC["DELEGATED FACTORY (feat/<slug>)\n• Frame + blank-page + cdo + ce-plan (pipeline)\n• Clean pre-work commit -> ce-work (return-to-caller)\n• Mandatory Emil stack-polish + clean commit"]
    VER["COMMIT-BOUND PLATFORM QA & SHIP\n• ce-code-review + review-animations\n• Web: ce-test-browser | iOS: ce-test-xcode | Mac: mac-acceptance\n• In-Repo Ship OR Studio Handoff Packet -> Web/iOS App"]
    EMB -->|"Send to ship"| VER
    FAC --> VER
  end

  AG --> Pipeline
  CX --> Pipeline
```

### Output Structure

```text
stack/
├── .antigravity-plugin/plugin.json    # Native Antigravity manifest (omits root AGENTS.md on stage)
├── .claude-plugin/plugin.json         # Kept ready for 1-command `stack.py sync --with-claude`
├── .github/workflows/security-scan.yml# stack.py validate + unittest + gitleaks + sensitive scan
├── .gitignore                         # Ignores .local/, .compound-engineering/*.local.yaml, .context/
├── .gitleaks.toml                     # Retained secret & local-path guard
├── AGENTS.md                          # Fresh v2 repo instructions
├── README.md                          # 1-page operator manual & cheat sheet (<140 lines)
├── THIRD_PARTY_NOTICES.md             # Verified MIT & attribution ledger (Impeccable removed)
├── docs/
│   ├── context/                       # Fresh v2 state.md, decisions.md, handoff.md
│   └── plans/                         # Architectural plans (repo-relative paths only)
├── packs/
│   ├── design-craft/                  # Universal + Web-scoped CE Pack (6..8 cohesive rules)
│   │   ├── README.md
│   │   ├── calm-system1-hierarchy.md
│   │   ├── interruptible-springs.md
│   │   ├── gestures-and-momentum.md
│   │   ├── surfaces-and-concentric-radii.md
│   │   ├── web-typography-and-measure.md
│   │   ├── web-reduced-motion-and-focus.md
│   │   ├── web-layout-and-grids.md
│   │   └── resources/                 # Zero-token corpora (REFERENCE.md, 0 SKILL.md)
│   │       ├── marouns-design-philosophy.md
│   │       └── {userinterface-wiki, muller-brockmann-grids, ui-design-brain, ui-ux-pro-max, ...}/
│   └── ios-craft/                     # iOS / SwiftUI / Expo CE Pack (5..8 cohesive rules)
│       ├── README.md
│       ├── apple-hig-navigation-and-sheets.md
│       ├── swiftui-springs-and-gestures.md
│       ├── haptics-and-sensory-feedback.md
│       ├── dynamic-type-and-sf-symbols.md
│       ├── safe-areas-and-device-chrome.md
│       ├── ios-reduced-motion-and-voiceover.md
│       └── resources/                 # Zero-token storage for ingested iOS GitHub repos & X bookmarks
├── registry/
│   ├── catalog.json                   # Generated inventory of skills/ and packs/
│   └── upstreams.json                 # "tracking": "auto" (Emil, Matt, UI, future --track) vs "pick-only"
├── scripts/
│   ├── stack.py                       # <=800 LOC CLI: validate, sync, doctor, update, ingest
│   └── security/
│       └── scan-sensitive-content.sh  # Retained CI & CLI sensitive-content guard
├── skills/                            # 20..28 Top-Level Bundles Only (Zero Impeccable!)
│   ├── stack-factory/                 # Multi-device orchestrator (web | ios | expo | macos)
│   ├── explore-directions/            # Mood boards & 2-9 takes (Studio Canvas / Paper / mb.py / Xcode)
│   ├── stack-polish/                  # Emil-led web + native finishing & DialKit / SwiftUI tuner
│   ├── stack-ingest/                  # Single & batch GitHub / X-bookmark intake + --track option
│   ├── cpo/                           # Brain dump -> brief/PRD
│   ├── cdo/                           # System & component composition (web & native)
│   ├── blank-page/                    # Analogous visual reference discovery
│   ├── micro-branch/                  # mb.py (--max-takes 9, --into <branch>, 3-col CSS Grid)
│   ├── stageshow/                     # Product showcase scenes & video
│   ├── illo/                          # Illustration generation
│   ├── emil-design-eng/               # + Full Emil web & native suite (emil-animate, emil-animate-expo,
│   │                                  #   emil-choreograph, emil-gestures, emil-improve-animations,
│   │                                  #   emil-apple-design, emil-mobile-native, emil-write-swift,
│   │                                  #   emil-learn-taste, emil-prototype)
│   ├── local-mac-app-acceptance/      # Packaged macOS app smoke, signing & clean-quit gate
│   └── {deslop, rams, baseline-ui, fixing-accessibility, review-animations, matt-tdd, react-doctor}/
└── tests/                             # Fast stdlib unittest suite (<10s)
    ├── test_stack_cli_and_update.py
    ├── test_bundle_integrity_and_packs.py
    ├── test_ingest_single_and_batch.py
    └── test_micro_branch.py
```

### Sequencing and Dependencies

```mermaid
flowchart LR
  U1["U1. Dual-State Archive,\nDrop Impeccable & Reconcile"] --> U2["U2. <=800-LOC stack.py\n(--with-claude, update, CI)"]
  U1 --> U3["U3. ~23 Emil/Core Bundles &\ndesign-craft + ios-craft Packs"]
  U2 --> U4["U4. Studio motion, mb.py &\nWeb+iOS stack-polish"]
  U3 --> U4
  U4 --> U5["U5. FIRST PROOF: 3-Take\nEmil Craft Pilot"]
  U5 --> U6["U6. Multi-Device stack-factory\n(Browser / Xcode / Mac QA)"]
  U2 --> U7["U7. Batch GitHub/X Ingest &\nMonday Auto-Update Cron"]
  U3 --> U7
  U6 --> U8["U8. Host Cutover, Purge\nImpeccable & 1-Page README"]
  U7 --> U8
```

---

## Implementation Units

### U1. Build dual-state archive, delete Impeccable, reconcile `cdo` + PRs `#54`/`#55`/`#56`, and open clean worktree

- **Goal:** Guarantee zero byte loss across staged, unstaged, untracked, PR, and host divergences, open a clean v2 worktree, rescue `local-mac-app-acceptance` + `motion-parameter-studio`, and remove Impeccable cleanly.
- **Requirements:** R1, R10.
- **Dependencies:** None.
- **Files:** `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `docs/context/state.md`, `docs/context/decisions.md`, `docs/context/handoff.md`, `docs/plans/2026-11-29-ce-brainstorm-handoff.md`.
- **Approach:**
  1. Run `git fetch origin` without mutating `0da4f2e`. Create owner-local `0700` archive `~/.local/share/stack/archive/2026-12-01-pre-v2/` storing separate refs for `HEAD` (`0da4f2e`), staged index (`git write-tree` for the 6 `AM` files), working tree + untracked files, local/remote `main`, and PR heads (`#48`, `#54`, `#55`, `#56`), plus `~/.local/share/stack/archive/2026-12-01-host-skills.tar.gz`.
  2. Reconcile the 6–9 diverged `cdo` files across installed host copies and dirty `skills/design/cdo/` against `origin/main`.
  3. Open clean worktree `../stack-v2-worktree` (`feat/stack-v2-factory` off fetched `origin/main`), delete `skills/imported/impeccable/` (all 21 skills), port `emil-gestures` + `emil-learn-taste` from `#54`, rescue `local-mac-app-acceptance` + `motion-parameter-studio` from the dirty archive, apply `#55`/`#56`'s 8 David retirements, and author fresh v2 `AGENTS.md` + `docs/context/*.md`.
- **Test scenarios:**
  - Byte-manifest check confirms all 6 `AM` dual versions and all 399 dirty/untracked entries restore accurately from the owner-local archive.
  - Zero files or references to `impeccable` remain under `skills/`, `registry/`, or `THIRD_PARTY_NOTICES.md`.
- **Verification:** Clean worktree with verified archive receipts, Impeccable removed, and Emil/`local-mac-app-acceptance`/`cdo` assets reconciled.

### U2. Implement `<=800`-line `scripts/stack.py` (including `--with-claude` and `update --stage-pr`) and update CI

- **Goal:** Replace the 25k-line governance layer with one clean CLI supporting Antigravity + Codex sync today, 1-command `--with-claude` setup anytime, and automated upstream skill syncing.
- **Requirements:** R2, R3, R13.
- **Dependencies:** U1.
- **Files:** `.antigravity-plugin/plugin.json`, `.claude-plugin/plugin.json`, `.gitignore`, `.github/workflows/security-scan.yml`, `scripts/stack.py`, `scripts/security/scan-sensitive-content.sh`, `registry/catalog.json`, `registry/upstreams.json`, `tests/test_stack_cli_and_update.py`; remove retired `scripts/*.py`, `registry/commands.json`, `registry/routing-rules.json`, `packages/stack-codex`, and obsolete schemas/docs/tests.
- **Approach:**
  1. Remove retired Python lanes/schemas in the clean worktree; update `.gitignore` (`.local/`, `.compound-engineering/*.local.yaml`, `.context/compound-engineering/`) and `.github/workflows/security-scan.yml` (`stack.py validate` + `unittest` + `gitleaks` + `scan-sensitive-content.sh`).
  2. Implement `scripts/stack.py` (`<=800` LOC stdlib):
     - `validate`: enforces `SKILL.md` strictly at `skills/<slug>/SKILL.md` (`depth == 2`), validates both `packs/design-craft/` and `packs/ios-craft/`, checks relative links, and runs `scan-sensitive-content.sh`.
     - `sync [--with-claude] [--dry-run] [--stage-only]`: stages `{.antigravity-plugin/plugin.json,.claude-plugin/plugin.json,skills,packs}` (zero `rules/` leaks), installs into Antigravity (`agy plugin install <staged-dir>`), symlinks `~/.codex/skills/stack` strictly to `<staged-dir>/skills`, and when `--with-claude` is passed, atomically populates `~/.claude/skills/stack` + prints/runs Claude CE 3.39+ plugin setup (KTD3).
     - `doctor`: requires `'design-craft'` and `'ios-craft'` in `packs-resolve.py` `roots` with `errors == []`, checks Antigravity + Codex (+ optional Claude) discovery, Studio Node 24 / `pnpm`, Xcode/Simulator availability, and visible skill counts.
     - `update [--check | --stage-pr]`: fetches `"tracking": "auto"` repos in `registry/upstreams.json` (`emilkowalski/skills` with `"discover_new": true`, `mattpocock/skills`, `ibelick/ui-skills`, plus future `--track` repos), imports updated **and newly added** upstream skills into flat `skills/<slug>/`, validates safety/license/tests, and stages a clean PR branch (KTD10).
- **Execution note:** Test `sync --with-claude`, `update --stage-pr`, and `validate` against mock `$HOME` and local git fixture repos before touching live host directories.
- **Test scenarios:**
  - `stack.py sync --with-claude` against a mock `$HOME` writes valid Antigravity, Codex (`<stage>/skills`), and Claude (`~/.claude/skills/stack/.claude-plugin/plugin.json`) targets.
  - `stack.py update` against a mock upstream git repo where "Emil" added a brand-new skill folder detects the new skill, validates it, updates `source.json` + `upstreams.json`, and rejects an unsafe/unlicensed upstream commit cleanly.
- **Verification:** `python3 scripts/stack.py validate` and `test_stack_cli_and_update.py` pass in `<10s` with `scripts/stack.py` `<=800` LOC.

### U3. Curate `20..28` Emil/core skill bundles and author `packs/design-craft/` + `packs/ios-craft/`

- **Goal:** Ship a tight, Impeccable-free skill roster (highlighting Emil's full web + iOS/Swift/Expo suite and `local-mac-app-acceptance`) plus two platform-scoped Compound Packs (`design-craft` and `ios-craft`) with zero cross-platform rule pollution.
- **Requirements:** R3, R4, R7, R10, R12, R14.
- **Dependencies:** U1, U2.
- **Files:** `skills/**`, `packs/design-craft/**`, `packs/ios-craft/**`, `THIRD_PARTY_NOTICES.md`, `tests/test_bundle_integrity_and_packs.py`.
- **Approach:**
  1. Flatten `20..28` (target `~23`) curated bundles into `skills/<skill-name>/` with intact scripts/assets/notices (KTD5): workflows (`stack-factory`, `explore-directions`, `stack-polish`, `stack-ingest`), product/design (`cpo`, `cdo`, `blank-page`, `micro-branch`, `stageshow`, `illo`), **Emil's web + native skills** (`emil-design-eng`, `emil-animate`, `emil-animate-expo`, `emil-choreograph`, `emil-gestures`, `emil-improve-animations`, `emil-apple-design`, `emil-mobile-native`, `emil-write-swift`, `emil-learn-taste`, `emil-prototype`), and quality/platform gates (`local-mac-app-acceptance`, `deslop`, `rams`, `baseline-ui`, `fixing-accessibility`, `fixing-motion-performance`, `review-animations`, `matt-tdd`, `react-doctor`, `live-site-health-check`). Dissolve nested `cdo/<subskill>/SKILL.md` folders and rename `SKILL.md` → `REFERENCE.md` in all `resources/` corpora.
  2. Author **`packs/design-craft/`** (6–8 cohesive rules, scoping CSS `rem`/`66ch`/grid rules explicitly to web/CSS `applies_when` triggers) and **`packs/ios-craft/`** (5–8 cohesive rules scoped to iOS/SwiftUI/UIKit/Expo: HIG navigation/sheets, SwiftUI `Spring`/gestures, `sensoryFeedback` haptics, Dynamic Type/SF Symbols, safe areas, VoiceOver/reduced motion), using pack-root-relative `resources/...` pointers (KTD4).
- **Test scenarios:**
  - `test_bundle_integrity_and_packs.py` confirms CE's `packs-resolve.py` resolves **both** `'design-craft'` and `'ios-craft'` in `roots` with `errors == []` and `0` skipped files, confirms web-only rules carry explicit web/CSS `applies_when` clauses, confirms zero `impeccable` skills or nested `SKILL.md` files exist, and runs bundle helper scripts from an external `CWD`.
- **Verification:** `test_bundle_integrity_and_packs.py`, `packs-resolve.py`, and CE `check-health` pass with zero errors or warnings.

### U4. Enable Studio `motion` + `390px` readiness, upgrade `mb.py`, and author device-aware `explore-directions` + `stack-polish`

- **Goal:** Prepare Design Studio, `micro-branch`, and Stack's creative workflows for 9-take exploration and Emil-led finishing across both Web (DialKit) and iOS (`#if DEBUG` SwiftUI Tuning Sheet).
- **Requirements:** R5, R6, R7, R8, R9, R14.
- **Dependencies:** U2, U3.
- **Files:** `skills/explore-directions/**`, `skills/stack-polish/**`, `skills/micro-branch/scripts/mb.py`, `skills/micro-branch/SKILL.md`, `tests/test_micro_branch.py` (plus authorized config in `~/Projects/design-studio/src/systems/product/{package.json,system.ts}`).
- **Approach:**
  1. Register `motion` (`14.13.0`) and `{ name: 'Phone', width: 390 }` in Design Studio's `product` system under Studio's Node 24 / `pnpm-12.16.1` `PATH`; verify `pnpm check` + `pnpm build` (KTD6).
  2. Upgrade `mb.py`: raise `MAX_TAKES_CEILING` to `9`, add `pick <take> [--into <branch>]`, switch `.grid` to 3-column CSS Grid at `1280×800`, and serialize builds.
  3. Author `explore-directions` (Studio Canvas, Paper/Figma `## Canvas Delta`, `mb.py`, and iOS Xcode Preview/Simulator studies) and **Emil-led `stack-polish`** (zero Impeccable calls; uses `emil-design-eng`/`emil-animate`/`emil-choreograph`/`emil-gestures` + single-module `@module/dialkit` on web, and `emil-apple-design`/`emil-write-swift`/`emil-mobile-native`/`emil-animate-expo` + `#if DEBUG` SwiftUI parameter-tuning sheet on iOS/Expo).
- **Test scenarios:**
  - `test_micro_branch.py`: `--max-takes 9` renders 3 columns at `1280×800` and `pick --into feat/delivery` merges cleanly without touching `main`.
  - Studio `pnpm check` passes on a `product` view importing `motion/react` and `@module/dialkit`.
- **Verification:** `test_micro_branch.py` and Studio `pnpm check` + `pnpm build` pass green.

### U5. Execute the first product proof: 3-take Emil craft & polish pilot

- **Goal:** Prove Stack v2's Emil-driven + `design-craft`-grounded workflow produces standout, non-generic UI and motion craft—without Impeccable—*before* global host cutover.
- **Requirements:** R6, R7, R8, R10.
- **Dependencies:** U4.
- **Files:** Isolated pilot prototype inside `~/Projects/design-studio` (or Maroun-selected web/iOS screen), plus verification notes in `docs/context/state.md`.
- **Approach:**
  1. Build **three structurally distinct interactive takes** of the pilot screen (e.g., marble habit tracker comparing *spatial shelf*, *editorial timeline*, and *tactile spring-gesture tray*), recording analogous `blank-page` references, `design-craft` citations, and Emil animation/gesture decisions.
  2. Embed all three live views on Design Studio Canvas across `1440px` and `390px`, tune springs with `@module/dialkit` (*Save to code*), verify incognito reload parity + motion video/frames + keyboard + `prefers-reduced-motion`, and obtain Maroun's visual sign-off.
- **Test scenarios:**
  - Covers AE1. All three takes render live at `1440px` and `390px` with zero console errors, interruptible `motion/react` springs, intact `prefers-reduced-motion`, and verified *Save to code* persistence across incognito reload.
- **Verification:** Maroun inspects the live takes and approves advancing to factory orchestration and host cutover.

### U6. Build multi-device `stack-factory` (`web` | `ios` | `expo` | `macos`) with CE 3.39 contracts and two-route `ship`

- **Goal:** Assemble `stack-factory` so unattended web, iOS, Expo, and macOS builds run cleanly end-to-end and Embedded *"send to ship"* works into both web and native device repos.
- **Requirements:** R4, R5, R8, R9, R14.
- **Dependencies:** U5.
- **Files:** `skills/stack-factory/SKILL.md`, `skills/stack-factory/references/ce-stage-contracts.md`, `skills/stack-factory/references/platform-profiles.md`, `skills/stack-factory/references/studio-handoff.md`.
- **Approach:**
  1. Author `skills/stack-factory/SKILL.md` + `ce-stage-contracts.md` + `platform-profiles.md` (KTD7, KTD8):
     - Detects target platform (`web`, `ios`, `expo`, `macos`), silently defaults to local preview / iOS Simulator / `.app` smoke launch unless external publishing is named, creates baseline `main` + `feat/<slug>`, wires Vite `PORT` (for web), declares `[design-craft]` or `[design-craft, ios-craft]` in tracked `.compound-engineering/config.yaml` (`packs-resolve.py` verified), sets `cross_model_review_mode: off` unless authorized, and commits `DESIGN.md` + `ce-plan` artifact cleanly before calling `ce-work mode:return-to-caller <plan>`.
     - Runs mandatory Emil `stack-polish` → clean `candidate_commit_sha` → `ce-code-review mode:agent base:main plan:<path>` + `review-animations` + **platform QA gate**: `ce-test-browser mode:pipeline current` (`web`), `ce-test-xcode` (`ios`/`expo` Simulator), or `local-mac-app-acceptance` (`macos`).
  2. Author `studio-handoff.md` covering both **In-Repo App Delivery** and **Studio Graduation** (Studio preview OR **Studio Handoff Packet** → destination web or native SwiftUI/Expo repo adaptation).
- **Test scenarios:**
  - Covers AE2. Web `stack-factory full` passes `ce-work mode:return-to-caller` → `stack-polish` → `ce-test-browser` (`HTTP 200`), and iOS routing selects `packs/ios-craft/` + `emil-apple-design`/`emil-write-swift` + `ce-test-xcode` without injecting CSS-only rules.
- **Verification:** End-to-end factory verification passes stage, SHA-binding, and platform-profile routing checks.

### U7. Implement single/batch `stack-ingest` (GitHub + X bookmarks) and repoint the Monday auto-update cron

- **Goal:** Let Maroun drop single links or batches of saved iOS/web GitHub repos and X bookmarks into Stack effortlessly, and wire Monday's Codex cron to keep Emil, CE, and `--track` creators automatically fresh.
- **Requirements:** R2, R10, R11, R12, R13, R14.
- **Dependencies:** U2, U3.
- **Files:** `scripts/stack.py` (`ingest` subcommand), `skills/stack-ingest/SKILL.md`, `packs/design-craft/README.md`, `packs/ios-craft/README.md`, `tests/test_ingest_single_and_batch.py` (plus repointing `~/.codex/automations/update-last30days-skill/automation.toml`).
- **Approach:**
  1. Implement `stack.py ingest <url-or-file...> [--track] [--json]` (KTD9): accepts 1+ GitHub/X/article URLs or a bookmark list file, fetches in a non-executing temp sandbox (`<=25 MB`, `<=200` files, zero symlink escapes), tags platform (`web`, `ios`, `expo`, `macos`, `universal`), flags hazards, and writes `.local/ingest-proposals/<slug>.json`.
  2. Author `skills/stack-ingest/SKILL.md`: evaluates single or batch proposals against Stack + CE + `design-craft` + `ios-craft`, recommends *add-skill*, *merge-into*, *add-pack-rule* (`design-craft` or `ios-craft`), *add-resource* (`REFERENCE.md`), or *skip*, optionally adds active creator repos to `registry/upstreams.json` with `"tracking": "auto"` when `--track` is chosen, and runs `stack.py sync`.
  3. Update `~/.codex/automations/update-last30days-skill/automation.toml` (Monday 09:00 AM, `gpt-6.2-sol`) to run `stack.py update --stage-pr` in a clean automation clone + refresh Compound Engineering on Antigravity and Codex (KTD10).
- **Test scenarios:**
  - Covers AE3 & AE4. Batch ingesting a multi-URL fixture (mixing iOS SwiftUI repos, web motion links, and an injection-laced URL) quarantines the unsafe item, routes iOS knowledge to `packs/ios-craft/`, records `--track` in `upstreams.json`, and leaves active skill count within `20..28`.
- **Verification:** `test_ingest_single_and_batch.py` passes and a dry run of the Monday `stack.py update --check` flow succeeds cleanly.

### U8. Execute backed-up host cutover (purging Impeccable + Codex dupes), merge to `main`, and write 1-page `README.md`

- **Goal:** Cut over Antigravity, Codex, and `~/Projects/stack`, purge all Impeccable and stray `~/.codex/skills` duplicates into archive, verify `--with-claude` readiness, and ship a two-minute `README.md`.
- **Requirements:** R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14.
- **Dependencies:** U6, U7.
- **Files:** `README.md`, `docs/context/state.md`, `docs/context/handoff.md`.
- **Approach:**
  1. Pause `~/.codex/automations/weekly-design-intelligence-loop/automation.toml` and activate the updated v2 Monday `update-last30days-skill` ("Weekly Stack maintenance") automation.
  2. Archive `~/.agents/skills/impeccable`, `~/.codex/skills/impeccable`, the 38 stale standalone `~/.codex/skills/ce-*` folders, overlapping `gstack-*` / `stack-*` links, duplicate standalone skills among `~/.codex/skills`, and broken `sol.config.toml` into `~/.local/share/stack/archive/2026-12-01-deduped-host-skills/`; run CE `check-health` in Codex and verify Codex CLI `0.171+` PATH priority.
  3. Merge `feat/stack-v2-factory` to `main`, switch `~/Projects/stack` cleanly to `main`, and run `python3 scripts/stack.py sync` + `python3 scripts/stack.py doctor` (plus `stack.py sync --with-claude --dry-run` to verify Claude readiness).
  4. Rewrite `README.md` (`<140` lines) covering **Delegated Factory (Web / iOS / Mac)**, **Embedded Canvas + Emil Polish**, **Send to Ship**, **Batch/Single Ingest (`--track`)**, **Automatic Monday Updates**, and **1-Command Claude Setup (`stack.py sync --with-claude`)**.
- **Test scenarios:**
  - Fresh `codex exec` and `agy` sessions list zero `impeccable` skills, emit zero context-budget truncation warnings, resolve both `design-craft` and `ios-craft` packs cleanly, and invoke `stack-factory`, `explore-directions`, `stack-polish`, and `stack-ingest`.
- **Verification:** Maroun skims the 1-page `README.md` and confirms Antigravity and Codex are clean, fast, and ready.

---

## Verification Contract

- **Fast repository validation (`<10s`):**
  - `python3 scripts/stack.py validate` (asserting `SKILL.md` strictly at `skills/<slug>/SKILL.md`, zero `impeccable` remnants, valid `design-craft` + `ios-craft` packs, and passing `scripts/security/scan-sensitive-content.sh`)
  - `python3 -m unittest discover -s tests` (`test_stack_cli_and_update.py`, `test_bundle_integrity_and_packs.py`, `test_ingest_single_and_batch.py`, `test_micro_branch.py`)
- **Host, Pack, Claude-Readiness & Context-Budget Gate (`python3 scripts/stack.py doctor`):**
  - `scripts/stack.py` is `<=800` LOC (stdlib Python only); active bundle count is `20..28`.
  - `agy plugin validate --strict <staged-dir>` exits `0` with zero warnings; `~/.codex/skills/stack` points strictly to `<staged-dir>/skills`; `stack.py sync --with-claude --dry-run` validates `.claude-plugin/plugin.json` staging.
  - CE 3.39.0's `packs-resolve.py` resolves **both** `'design-craft'` and `'ios-craft'` in `roots` with `errors == []` and zero cross-platform rule leaks.
  - Fresh Antigravity and Codex sessions confirm zero `impeccable` skills and **zero** `Exceeded skills context budget` warnings.
- **Auto-Update & CI Gate:**
  - `python3 scripts/stack.py update --check` succeeds against `"tracking": "auto"` upstreams (`emil`, `matt`, `ui`); `.github/workflows/security-scan.yml` passes all three jobs.
- **Craft & Multi-Device Factory Gate:**
  - 3-take Emil craft pilot (U5) + `stack-factory` verification (U6) pass side-by-side visual/motion review (`review-animations`), live parameter persistence, reduced-motion + accessibility checks, platform QA routing (`ce-test-browser` / `ce-test-xcode` / `local-mac-app-acceptance`), and Maroun's visual sign-off.

---

## Definition of Done

- Owner-local dual-state archive preserves staged index, working tree, untracked files, local/remote `main`, draft PR heads, and host skill directories with byte-verified restore checks.
- **Impeccable** is completely removed across `skills/`, `upstreams.json`, `THIRD_PARTY_NOTICES.md`, `~/.agents/skills`, and `~/.codex/skills`.
- Retired 25k-line governance scripts, JSON routers, SQLite ledgers, and nested `SKILL.md` duplicates are removed; `.github/workflows/security-scan.yml` is green; Saturday's `weekly-design-intelligence-loop` is paused; and Monday's Codex automation runs `stack.py update --stage-pr` to keep **Compound Engineering**, **Emil's new & updated skills**, and future `--track` repos fresh.
- `packs/design-craft/` (web/universal) and `packs/ios-craft/` (iOS/SwiftUI/Expo) resolve cleanly in `packs-resolve.py` across checkouts and worktrees; `stack-factory` and `stack-polish` support `web`, `ios`, `expo`, and `macos`; and `stack-ingest` handles single URLs or batches of saved GitHub/X bookmarks.
- `python3 scripts/stack.py sync --with-claude` is tested and documented in the 1-page `README.md` so re-enabling Claude Code later takes one command.
