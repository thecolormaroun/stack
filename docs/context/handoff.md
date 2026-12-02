# Contributor & Agent Quick Handoff

Start with [`AGENTS.md`](../../AGENTS.md) (`CLAUDE.md` / `GEMINI.md`) and [`README.md`](../../README.md). When setting up a new machine (such as a work laptop) or adding custom MCP-backed skills (such as a Mobbin MCP moodboard skill), follow [`docs/agent-customization-guide.md`](../agent-customization-guide.md).

## Standard Verification Commands

```sh
# 1. Validate bundles, pack frontmatter/scopes, catalog sync, and sensitive-content rules
python3 scripts/stack.py validate --refresh-catalog
python3 scripts/stack.py validate

# 2. Run the full stdlib unit test suite (zero ResourceWarnings allowed)
PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests -v

# 3. Sync hosts (add --with-claude or set {"claude": true} in ~/.config/stack/hosts.json for Claude Code)
python3 scripts/stack.py sync --with-claude
python3 scripts/stack.py doctor
```

## Opening the 3-Take Marble Habit Tracker Pilot (Local Reference)

On the primary personal machine, the verified Gate 2 Canvas pilot lives in `~/Projects/design-studio-gate2` (`feat/marble-habit-pilot`):

```sh
cd ~/Projects/design-studio-gate2 && PATH="$HOME/.local/share/design-studio-tools/pnpm-12.16.1:/opt/homebrew/opt/node@24/bin:$PATH" HUSKY=0 pnpm dev --host 127.0.0.1 --port 5189 --strictPort
```

Comparison Canvas route: `http://127.0.0.1:5189/prototypes/s9p9t07b4eah0prh/artifacts/y5fqhz0tzrx71kxt`
