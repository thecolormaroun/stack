# Stack v2 Current State

- **Active Branch:** `main` (pushed and green on GitHub Actions `Stack verification`: `validate`, `unittest`, `gitleaks`, and `scan-sensitive-content.sh`; zero open legacy PRs or stale branches).
- **Skill Inventory (`39` flat bundles):**
  - **20 Core / Workflow / Craft / QA Bundles:** `stack-factory`, `explore-directions`, `stack-polish`, `stack-ingest`, `cpo`, `cdo`, `blank-page`, `micro-branch`, `stageshow`, `illo`, `local-mac-app-acceptance`, `live-site-health-check`, `deslop`, `rams`, `baseline-ui`, `fixing-accessibility`, `fixing-motion-performance`, `review-animations`, `matt-tdd`, `react-doctor` *(leaving room for 8 custom skills within the `28` core budget)*.
  - **19 Emil Kowalski Web & Native Bundles (`emil-*`):** `emil-animate`, `emil-animate-expo`, `emil-animation-performance`, `emil-animation-vocabulary`, `emil-apple-design`, `emil-ask-emil`, `emil-ask-sonner`, `emil-break-ui`, `emil-choreograph`, `emil-design-eng`, `emil-find-animation-opportunities`, `emil-gestures`, `emil-improve-animations`, `emil-learn-taste`, `emil-mobile-native`, `emil-pick-ui-library`, `emil-prototype`, `emil-remove-animations`, `emil-write-swift`.
- **Compound Packs (`2` packs, `0` warnings):**
  - `packs/design-craft/`: `7` rules (`4` universal + `3` web/CSS-scoped) + zero-idle-token `resources/`.
  - `packs/ios-craft/`: `6` rules (Apple HIG, SwiftUI springs/gestures, haptics, Dynamic Type/SF Symbols, safe areas, VoiceOver/reduced motion) + `resources/`.
- **CLI & Test Suite:**
  - `scripts/stack.py` (`800` lines, Python 3 stdlib): `validate`, `sync`, `doctor`, `update`, and single/batch `ingest`.
  - `tests/`: `29` unit tests passing with `-W error::ResourceWarning`.
- **Host & Scheduler State (Personal Machine):**
  - Synced to **Antigravity** (`stack` 2.0.0 + `compound-engineering` 3.39.0), **Codex** (`~/.codex/skills/stack -> ~/.local/share/stack/stage/skills`, zero context-budget warnings), and **Claude Code** (`~/.claude/skills/stack -> ~/.local/share/stack/stage`).
  - Monday 09:00 AM Codex automation (`update-last30days-skill`) active on `gpt-6.2-sol`; legacy Saturday X-bookmark loop (`weekly-design-intelligence-loop`) paused.
  - Pre-v2 repository state, historical branches/PRs (`pre-cleanup-all-refs.bundle`), and deduped host skills are restore-verified in owner-local `~/.local/share/stack/archive/`.
  - The 3-take **Marble Habit Tracker** Design Studio Canvas pilot (`Desktop: 1440` + `Phone: 390` + `motion/react` + `@module/dialkit` **Save to code**) is preserved in `~/Projects/design-studio-gate2` on `feat/marble-habit-pilot`.
