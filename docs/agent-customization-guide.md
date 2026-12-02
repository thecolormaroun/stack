# Agent Customization, Work Setup & MCP Skill Guide

This guide gives any coding agent (**Claude Code**, **Codex**, or **Antigravity**) everything needed to pull down Stack on a new machine (such as a work laptop), adapt it safely for work workflows, and build custom MCP-backed skills—such as a **Mobbin MCP moodboard skill**—that plug cleanly into Stack's exploration and factory pipelines.

---

## 1. Pulling Down & Enabling Stack on a Work Machine (Claude Code / Codex / Antigravity)

```sh
# 1. Clone Stack
git clone https://github.com/thecolormaroun/stack.git ~/Projects/stack
cd ~/Projects/stack

# 2. Enable Claude Code persistently (so future `stack.py sync` runs always include Claude)
mkdir -p ~/.config/stack
printf '{\n  "claude": true\n}\n' > ~/.config/stack/hosts.json

# 3. Validate, stage ~/.local/share/stack/stage, and link hosts
python3 scripts/stack.py validate
python3 scripts/stack.py sync --with-claude
python3 scripts/stack.py doctor
```

Inside **Claude Code**, ensure **Compound Engineering 3.39+** is also installed:

```text
/plugin marketplace add EveryInc/compound-engineering-plugin
/plugin install compound-engineering
```

How host staging works under the hood (`scripts/stack.py`):
- `stack.py sync` copies **only** `{.antigravity-plugin/plugin.json, .claude-plugin/plugin.json, skills/, packs/, THIRD_PARTY_NOTICES.md}` (and `LICENSE` if present) into `~/.local/share/stack/stage`.
- **Claude Code:** `~/.claude/skills/stack` symlinks to `~/.local/share/stack/stage` (exposing `.claude-plugin/plugin.json` and `skills/*`).
- **Codex:** `~/.codex/skills/stack` symlinks strictly to `~/.local/share/stack/stage/skills`.
- **Antigravity:** `agy plugin install ~/.local/share/stack/stage` installs the staged plugin bundle.
- **Target project Compound Packs:** Any project repo on the machine can opt into Stack's craft rules by declaring `~/.local/share/stack/stage/packs` in `.compound-engineering/config.yaml`:
  ```yaml
  cross_model_review_mode: off
  packs:
    - source: ~/.local/share/stack/stage/packs
      pack: [design-craft]            # or [design-craft, ios-craft] for iOS/Expo
  ```

---

## 2. Using and Customizing Stack at Work (Public vs. Work-Only Changes)

`https://github.com/thecolormaroun/stack` is a **public/personal repository** protected by `.gitleaks.toml` and `scripts/security/scan-sensitive-content.sh`. Before creating or editing files on a work machine, classify the customization into one of two lanes:

### Lane A — Reusable, Public-Safe Capabilities (Can Push Upstream)
Use this when the skill or rule contains **zero** employer names, internal URLs, proprietary tokens, or confidential product specs—for example, a generic **`mobbin-moodboard`** skill that discovers and calls whatever Mobbin MCP server is configured in the local agent harness.
- Work on a clean branch (`git checkout -b feat/mobbin-moodboard`), pass `validate` + `unittest`, run `python3 scripts/stack.py sync --with-claude`, and open a PR or push to `origin` when approved.

### Lane B — Work-Only Overlay Branch + Private Company Pack (Never Push to Personal GitHub)
Use this when adding internal company MCP endpoints, proprietary design-system tokens, internal deployment scripts, or work-specific product templates:
1. **Local overlay branch for Stack skills:**
   ```sh
   git checkout -b work/local main
   # Add work-specific skills or workflow tweaks on work/local, then sync locally:
   python3 scripts/stack.py validate --refresh-catalog
   python3 scripts/stack.py sync --with-claude
   ```
   To pull new upstream Stack updates (including Monday Emil/CE updates) onto the work laptop without losing local work skills:
   ```sh
   git fetch origin
   git rebase origin/main
   python3 scripts/stack.py validate --refresh-catalog
   python3 scripts/stack.py sync --with-claude
   ```
   *(Tip: set `git config branch.work/local.pushRemote no_push` so `git push` on `work/local` can never accidentally push work commits to personal GitHub.)*
2. **Separate local Compound Pack for proprietary company design systems:**
   Instead of putting confidential company design tokens inside `~/Projects/stack/packs/`, create a separate local pack directory on the work machine (e.g., `~/.local/share/work-packs/company-system/`) containing top-level `.md` rule files (`title` + `applies_when`) and `resources/`, then layer both sources in work repos' `.compound-engineering/config.yaml`:
   ```yaml
   packs:
     - source: ~/.local/share/stack/stage/packs
       pack: [design-craft, ios-craft]
     - source: ~/.local/share/work-packs/company-system
   ```
   Compound Engineering resolves and merges both packs seamlessly with zero risk of leaking proprietary design tokens into `stack`.

---

## 3. Choosing Where New Knowledge Belongs

| What you are adding | Where it goes | Idle token cost |
| --- | --- | --- |
| An invocable multi-step workflow, generator, or MCP tool orchestrator (e.g., `mobbin-moodboard`) | `skills/<slug>/SKILL.md` (+ optional `scripts/`, `references/`, `assets/`) | Tiny (1-line name + description; core budget is `16..28`, currently `20`) |
| A standing judgment rule that planning and code review should enforce automatically | Top-level `.md` in `packs/design-craft/` or `packs/ios-craft/` | Zero outside matching stages; frontmatter only until `applies_when` matches |
| Reference galleries, benchmark tables, scraped docs, shader/code examples, saved bookmarks | `packs/{design-craft,ios-craft}/resources/<slug>/REFERENCE.md` | **Zero** (never scanned unless a rule or skill links to it) |
| External GitHub repo, X/Twitter bookmark, or article to triage | Run `python3 scripts/stack.py ingest <url...> [--track]` via `$stack-ingest` | Proposed in `.local/ingest-proposals/` first |

---

## 4. End-to-End Playbook: Building an MCP-Backed Skill (Example: `mobbin-moodboard`)

Suppose the user says at work:
> *"Pull down my Stack repo, set it up in Claude Code, and build a `mobbin-moodboard` skill that uses our Mobbin MCP to assemble moodboards and feed them into `explore-directions` and `stack-factory`."*

Follow these exact five steps:

### Step 1 — Inspect Live MCP Tool Schemas First
Never hardcode guessed MCP tool or parameter names without checking the host session:
- Inspect the active session's connected MCP tools/resources (e.g., `mobbin` server tools for searching apps, flows, screens, UI elements, or downloading screen captures).
- Design the skill so it **discovers available Mobbin MCP tools dynamically** at runtime and fails gracefully with a 2-line setup hint if the Mobbin MCP server is disconnected or unauthenticated in the current workspace.

### Step 2 — Create Self-Contained `skills/mobbin-moodboard/SKILL.md`
Create `skills/mobbin-moodboard/SKILL.md` (`depth == 2`, `name: mobbin-moodboard` matching folder name) and optional `skills/mobbin-moodboard/references/canvas-layout.md`:

```markdown
---
name: mobbin-moodboard
description: Build a structured UI and flow moodboard from real production apps via the Mobbin MCP, paired with analogous outside-category references for exploration or planning.
---

# Mobbin Moodboard

1. **Clarify target flow & platform.** Identify the user job, screen state (onboarding, empty state, checkout, settings, sheet, paywall), and target platform (`ios` or `web`).
2. **Verify Mobbin MCP availability.** Check the active session's Mobbin MCP tools. If unavailable or unauthenticated, stop and tell the user which Mobbin MCP server/auth check to reconnect rather than inventing fake citations.
3. **Query category + structural comparables.** Pull 4–8 real production flows/screens from Mobbin across:
   - *Direct task mechanics* (how leading apps structure step count, hierarchy, progressive disclosure, and edge states), and
   - *Adjacent category mechanics* (apps outside the immediate vertical solving the same interaction problem).
4. **Pair with outside-world craft (`$blank-page`).** Pair the Mobbin UI mechanics with 2–3 non-app visual/physical references from `$blank-page` so downstream directions stay original rather than cloning competitor visuals.
5. **Assemble on the requested surface.**
   - **Paper MCP or Figma:** Arrange grouped frames by flow beat with concise callouts (what to borrow vs. what to avoid).
   - **Design Studio Canvas (`use-canvas`):** Create a reference section in the prototype's overview/canvas keeping source attribution and links intact.
   - **Markdown / HTML Brief:** Write `docs/moodboards/<date>-<slug>.md` (or `.html`) with linked screenshots, flow breakdowns, and concrete takeaways for `DESIGN.md`.
6. **Handoff.** Summarize 3–5 concrete structural/interaction hypotheses ready for `$cdo`, `$explore-directions`, or `stack-factory`.
```

### Step 3 — Wire Clean Hooks into `explore-directions` and `stack-factory`
Stack's exploration and factory skills already expect reference-discovery skills at the start of visual work:
- In [`skills/explore-directions/SKILL.md`](../skills/explore-directions/SKILL.md): reference `$mobbin-moodboard` alongside `$blank-page` when gathering real-app flow comparables vs. outside-category inspiration.
- In [`skills/stack-factory/SKILL.md`](../skills/stack-factory/SKILL.md): include `$mobbin-moodboard` as an optional parallel workstream under `stack-factory moodboard` and Step 1 framing when the Mobbin MCP is available.
- Keep all cross-skill mentions in `SKILL.md` formatted as `$skill-name` (never `../other-skill/SKILL.md`, which `stack.py validate` rejects to keep every skill bundle self-contained!).

### Step 4 — Validate & Run Tests
```sh
# Regenerate registry/catalog.json and verify all bundle, link, budget, and secret rules:
python3 scripts/stack.py validate --refresh-catalog
python3 scripts/stack.py validate

# Run the stdlib test suite (must pass with zero ResourceWarnings):
PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests -v
```

Common `validate` errors and instant fixes:
- `Catalog is stale`: run `python3 scripts/stack.py validate --refresh-catalog`.
- `unresolved or escaping reference`: inside `SKILL.md`, only link to files inside `skills/<slug>/` (use `$other-skill` in backticks when naming sibling skills, and avoid raw `references/...` inline code spans unless that file exists inside the same bundle).
- `Skill budget exceeded`: core (non-auto-tracked) skills are capped at `28` (`20` used by default). If adding a 9th+ custom core skill, either merge overlapping skills or move passive reference material into `packs/*/resources/<slug>/REFERENCE.md`.
- `sensitive-content`: remove any hardcoded `/Users/<name>/...` path, token, or private log path (use `~/` or repo-relative paths).

### Step 5 — Sync to Hosts & Smoke-Check
```sh
python3 scripts/stack.py sync --with-claude
python3 scripts/stack.py doctor
```
Start a fresh Claude Code / Codex / Antigravity session (or reload plugins) and verify `mobbin-moodboard` appears in the skill list and invokes the Mobbin MCP cleanly.
