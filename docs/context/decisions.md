# Stack v2 Architecture & Curation Decisions

1. **Lean Domain Package Over Custom Governance Plumbing:**
   Stack is a clean domain package (`skills/` + `packs/` + `<=800`-line stdlib `scripts/stack.py`) layered on **Compound Engineering 3.39+**. Custom JSON command routers, SQLite run-state ledgers, and autonomous X-bookmark pipelines are retired.
2. **Emil-Led Craft & Complete Retirement of Impeccable:**
   Impeccable is permanently retired and blocked by `stack.py validate`. Visual, interaction, and motion polish run through Emil Kowalski's web + native skills (`emil-*`, `review-animations`), `packs/design-craft/`, `packs/ios-craft/`, and live parameter writeback (`@module/dialkit` **Save to code** on web; `#if DEBUG` `MotionTuningSheet` on iOS).
3. **Platform-Scoped Compound Packs (`design-craft` + `ios-craft`):**
   - `packs/design-craft/` holds 4 universal hierarchy/spring/gesture/surface rules plus 3 explicitly web/CSS-scoped rules (`web-*.md`) so native Apple mobile runs never receive CSS `rem`/`ch`/DOM advice.
   - `packs/ios-craft/` holds 6 Apple mobile rules (SwiftUI, UIKit, HIG, Expo) covering navigation/sheets, `Spring` + velocity projection, `sensoryFeedback`, Dynamic Type/SF Symbols, safe areas, and VoiceOver/reduced motion.
   - Deep reference corpora (`ui-ux-pro-max`, `userinterface-wiki`, `muller-brockmann-grid-systems`, `ui-design-brain`, `transitions-dev-motion`, `marouns-design-philosophy.md`) sit under `packs/*/resources/` (`REFERENCE.md`, never `SKILL.md`) at **zero** idle context cost.
4. **Explicit Host Staging Boundaries (`stack.py sync [--with-claude]`):**
   `stack.py sync` stages only `{.antigravity-plugin/plugin.json, .claude-plugin/plugin.json, skills/, packs/, THIRD_PARTY_NOTICES.md}` (plus `LICENSE` if present) into `~/.local/share/stack/stage`—omitting root `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` so repository contributor docs can stay rich without leaking global rules into unrelated projects:
   - Antigravity installs `~/.local/share/stack/stage`.
   - Codex symlinks `~/.codex/skills/stack` strictly to `~/.local/share/stack/stage/skills`.
   - Claude Code (`--with-claude` or `~/.config/stack/hosts.json` `{"claude": true}`) symlinks `~/.claude/skills/stack` to `~/.local/share/stack/stage`.
5. **Tracked Upstreams & Monday Auto-Updates:**
   `registry/upstreams.json` tracks `emil` (`emilkowalski/skills`, `"discover_new": true`), `matt` (`mattpocock/skills`, `tdd` -> `matt-tdd`), and `compound-engineering` (`host-plugin`) as `"tracking": "auto"`, while keeping older `ui` bundles as `"pick-only"`. Monday's 09:00 AM Codex job runs `python3 scripts/stack.py update --stage-pr --push` from an isolated `0700` clone.
6. **Work Laptop Overlay & MCP Extensibility:**
   Core skill budget (`16..28`, `20` used by default) reserves headroom for 8 custom skills (such as MCP-backed skills like `mobbin-moodboard`). Public-safe capabilities can land on `main`; proprietary company tokens, internal URLs, and employer-specific workflows stay on a local `work/local` branch or separate `~/.local/share/work-packs/<org>` Compound Pack per [`docs/agent-customization-guide.md`](../agent-customization-guide.md).
