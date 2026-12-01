# Gate 4 final review handoff

Review Stack v2 on local `main` in `~/Projects/stack`. Start with the
[README](../../README.md), then compare the Gate 4 receipt with the repository
and host checks below. Publication requires a separate decision.

```sh
git status --porcelain
git rev-parse HEAD main feat/stack-v2-factory
wc -l README.md scripts/stack.py
python3 scripts/stack.py validate
PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests -v
python3 scripts/stack.py sync --with-claude --dry-run
python3 scripts/stack.py doctor --json
agy plugin list
```

Use Codex CLI 0.171+, Node 24, and pnpm 12 on PATH for the host readiness
check. The final smoke output and commit are recorded in `gate4-codex-report.md`
beside the Gate 4 prompt. The dedup archive's `manifest.json` maps each retired
host path to its archived path and records the original target of each symlink.

The Saturday `weekly-design-intelligence-loop` is paused. Monday's
`update-last30days-skill` stays active and waits for v2 to reach the remote
before running the isolated maintenance flow. The private pre-v2 archive
holds both original automation files and restore evidence.

## Gate 2 pilot reference

Review U4 and U5 in the history of local `main`. See [the state file](state.md) for
verification and archive evidence and [the decisions file](decisions.md)
for the Gate 1 curation choices.

Open the Studio comparison from the local `feat/marble-habit-pilot` checkout.

```sh
cd ~/Projects/design-studio-gate2 && PATH="$HOME/.local/share/design-studio-tools/pnpm-12.16.1:/opt/homebrew/opt/node@24/bin:$PATH" HUSKY=0 pnpm dev --host 127.0.0.1 --port 5189 --strictPort
```

The Canvas route is `/prototypes/s9p9t07b4eah0prh/artifacts/y5fqhz0tzrx71kxt`.
Open the collector tray to inspect a filled well, the ledger to compare
the 28-day tracks, and the focus dial to try holding or dragging a marble.
Each view has its own DialKit group. Use the Canvas Open links for
interaction and tuning.

The 2× captures are in
`~/.gemini/antigravity-cli/brain/4d97cb1b-9f2a-412e-a55e-cb4a0c8af702/scratch/pilot-captures/`.
The folder contains `canvas-overview.png` and
`take-{1,2,3}-{desktop,phone}.png`.

## Gate 2 verification

```sh
wc -l scripts/stack.py
python3 scripts/stack.py validate --refresh-catalog
python3 scripts/stack.py validate
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
bash scripts/security/scan-sensitive-content.sh
gitleaks dir --redact --config .gitleaks.toml .
```

Gate 1's `gate1-verification.txt` remains in the private restore archive.
Its host staging checks use a temporary home and stage.
