# Stack — Agent Operating & Customization Manual

> `CLAUDE.md` and `GEMINI.md` symlink to this file so **Claude Code**, **Codex**, and **Antigravity** share one source of truth. During `stack.py sync`, this root file is intentionally omitted from the staged host plugin so repository-contributor instructions never leak into unrelated projects as global rules.

## 1. Purpose & Architecture

Stack is a personal **Software Factory + Interactive Design & Build Toolkit** layered on top of **[Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin) 3.39+**.

| Layer | Path | Role & Context Cost |
| --- | --- | --- |
| **Callable Skills** | `skills/<slug>/SKILL.md` | Workflows, generators, and QA gates (`39` flat bundles: `20` core + `19` Emil Kowalski web/native skills). Only name + description load at idle. |
| **Design Craft Pack** | `packs/design-craft/` | `7` situational rules (`4` universal hierarchy/spring/gesture/surface rules + `3` web/CSS-scoped rules) read by `ce-brainstorm`, `ce-plan`, and `ce-code-review`. |
| **iOS Craft Pack** | `packs/ios-craft/` | `6` native Apple mobile rules (HIG navigation/sheets, SwiftUI `Spring` & velocity handoff, `sensoryFeedback` haptics, Dynamic Type/SF Symbols, safe areas, VoiceOver/reduced motion). |
| **Zero-Token Corpora** | `packs/*/resources/` | Deep reference material (`REFERENCE.md`, CSVs, tuning guides). **Zero** idle tokens; read only when a matched pack rule or skill points to them. |
| **Stack CLI** | `scripts/stack.py` | Single `<=800`-line stdlib Python CLI owning `validate`, `sync`, `doctor`, `update`, and `ingest`. |

For step-by-step instructions on setting up a **work machine**, maintaining a **work-only overlay**, or **building new MCP-backed skills** (such as a **Mobbin MCP moodboard skill**), read the **[Agent Customization & Work Setup Guide](docs/agent-customization-guide.md)**.

---

## 2. Fresh Machine / Work Laptop Bootstrap

1. **Clone the repository:**
   ```sh
   git clone https://github.com/thecolormaroun/stack.git ~/Projects/stack
   cd ~/Projects/stack
   ```
2. **Persist host targets & sync Stack:**
   - **Claude Code (Work or Personal):**
     ```sh
     mkdir -p ~/.config/stack
     printf '{\n  "claude": true\n}\n' > ~/.config/stack/hosts.json
     python3 scripts/stack.py sync --with-claude
     ```
     Then inside Claude Code, install Compound Engineering once if not already installed:
     ```text
     /plugin marketplace add EveryInc/compound-engineering-plugin
     /plugin install compound-engineering
     ```
   - **Antigravity + Codex:**
     ```sh
     python3 scripts/stack.py sync
     ```
     *(Installs into Antigravity via `agy plugin install ~/.local/share/stack/stage` when `agy` is on `PATH`, and links `~/.codex/skills/stack -> ~/.local/share/stack/stage/skills`.)*
3. **Verify health, pack resolution, and toolchains:**
   ```sh
   python3 scripts/stack.py doctor
   ```

---

## 3. How the Operating Modes Work

### Mode A — Delegated ("Software Factory")
Entry point: [`skills/stack-factory/SKILL.md`](skills/stack-factory/SKILL.md)
- **Full unattended build (`stack-factory full "<brief>"`)** across `web`, `ios`, `expo`, or `macos`:
  1. **Frame & Ground:** `$cpo` (outcome/scope) → `$blank-page` + any connected reference MCP/moodboard skill → `$cdo` + platform packs (`design-craft` and/or `ios-craft`) → `DESIGN.md`.
  2. **Plan & Clean Commit:** Declare packs in tracked `.compound-engineering/config.yaml`, verify with CE's `packs-resolve.py`, run `ce-plan`, and commit cleanly (`git status --porcelain` empty).
  3. **Build & Mandatory Emil Polish:** Run `ce-work mode:return-to-caller <plan>`, then run mandatory Emil-led `$stack-polish`, commit cleanly, and record `candidate_commit_sha`.
  4. **Commit-Bound Verification & Local Delivery:** Run `ce-code-review mode:agent base:main plan:<path>`, `$review-animations`, and the platform QA gate (`ce-test-browser` for `web`, `ce-test-xcode` for `ios`/`expo`, `$local-mac-app-acceptance` for `macos`). Default to local preview / Simulator / `.app` unless external PR/deploy was explicitly authorized.
- **Modular workstreams:** `stack-factory research`, `stack-factory moodboard`, `stack-factory polish`, or `stack-factory verify` run a single stage (fanning out parallel read-only subagents and assembling via one composer) and stop at that deliverable.

### Mode B — Embedded ("Driver's Seat")
1. **Explore (`$explore-directions`):** Build 2–9 structurally distinct studies (Design Studio Canvas at `1440px` + `390px`, Paper MCP / Figma, `$micro-branch --max-takes 9`, or Xcode Previews).
2. **Polish (`$stack-polish`):** Apply Emil Kowalski's web (`$emil-design-eng`, `$emil-animate`, `$emil-choreograph`, `$emil-gestures`) or native (`$emil-apple-design`, `$emil-write-swift`, `$emil-mobile-native`, `$emil-animate-expo`) skills + live tuning (`@module/dialkit` **Save to code** on web; `#if DEBUG` `MotionTuningSheet` on iOS). Never mount `@module/dialkit` and `@module/design-workbench` in the same Studio `.tsx` view.
3. **Send to Ship (`stack-factory ship`):** Integrate into an app branch (`mb.py pick <take> --into feat/<slug>`) OR extract a **Studio Handoff Packet** ([`studio-handoff.md`](skills/stack-factory/references/studio-handoff.md)) into a destination `web`, `ios`, or `expo` repository, then run commit-bound review + platform QA.

---

## 4. Repository Invariants Enforced by `scripts/stack.py validate`

Whenever you add or modify skills, packs, or scripts in this repository, `python3 scripts/stack.py validate` enforces:

1. **Flat self-contained skill bundles only:** Every `SKILL.md` must sit strictly at `skills/<slug>/SKILL.md` (`depth == 2`, lowercase kebab-case `<slug>`, frontmatter `name` == `<slug>` and non-empty `description`). Zero nested `SKILL.md` files anywhere under `skills/` or `packs/`. All relative links inside a skill must resolve inside `skills/<slug>/`.
2. **Skill context budget:** Core (non-auto-tracked) skills must stay within **`16..28`** (currently **`20`**, leaving room for **8 custom skills** before merging/pruning is needed), and total skills must stay **`<= 60`**.
3. **Platform-scoped pack rules:** Top-level `.md` files in `packs/design-craft/` and `packs/ios-craft/` (except `README.md`) require YAML frontmatter with `title` and a list of situational `applies_when` strings:
   - Every `applies_when` entry in `packs/ios-craft/*.md` must name `iOS`, `SwiftUI`, `UIKit`, `Expo`, or `Apple mobile`.
   - Every web-specific rule in `packs/design-craft/` (`web-*.md` or rules mentioning CSS/DOM/`rem`/`ch`/`prefers-reduced-motion`) must name `web`, `CSS`, `browser`, `HTML`, `React`, or `DOM` in every `applies_when` entry so native iOS runs never receive CSS rules.
   - Supporting files live under `packs/<pack>/resources/` (`REFERENCE.md`, never `SKILL.md`, zero symlinks escaping `packs/`).
4. **Catalog synchronization:** After adding/renaming a skill, changing a skill's `description`, or changing pack rule counts, refresh `registry/catalog.json`:
   ```sh
   python3 scripts/stack.py validate --refresh-catalog
   ```
5. **CLI size & stdlib-only guarantee:** `scripts/stack.py` must remain **`<= 800` lines** using Python 3 standard library modules only.
6. **Zero private paths, company data, or secrets:** `.gitleaks.toml` and `scripts/security/scan-sensitive-content.sh` block local `/Users/...` home paths, tokens, credentials, and private session logs. Use `~/` or repo-relative paths in all committed files. Keep proprietary employer URLs, brand names, and internal MCP tokens out of commits pushed to `thecolormaroun/stack` (see the [work overlay pattern](docs/agent-customization-guide.md#2-using-and-customizing-stack-at-work)).
7. **Retired suites:** `impeccable` is permanently retired and blocked by `validate`; polish flows use Emil Kowalski's skills and the craft packs instead.

---

## 5. Verification Checklist Before Committing or Syncing

```sh
python3 scripts/stack.py validate --refresh-catalog
python3 scripts/stack.py validate
PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests -v
```

- Test host-sync changes against a temporary `--home` and `--stage-dir` before running live `stack.py sync`.
- Ask before modifying scheduled jobs, pushing to remotes, opening PRs, or deploying externally.
- Reference docs: [Agent Customization & Work Setup Guide](docs/agent-customization-guide.md) · [Architecture Decisions](docs/context/decisions.md) · [Current State](docs/context/state.md).
