# Gate 3 review handoff

Review U6 and U7 on `feat/stack-v2-factory` in
`~/Projects/stack-v2-worktree`. See [current state](state.md) for verification
and the Xcode first-launch blocker. Review the [factory skill](../../skills/stack-factory/SKILL.md),
its platform and Studio contracts, and the [intake skill](../../skills/stack-ingest/SKILL.md).

```sh
wc -l scripts/stack.py
python3 scripts/stack.py validate --refresh-catalog
python3 scripts/stack.py validate
PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests -v
python3 scripts/stack.py update --check
bash scripts/security/scan-sensitive-content.sh
gitleaks dir --redact --config .gitleaks.toml .
```

The automation backup is in `~/.local/share/stack/archive/2026-12-01-pre-v2/`.
The prompt checks the isolated clone's `origin/main` and stops before
maintenance while v2 is absent. Review the local commit and automation
readback before proceeding to U8, host cutover, or publication.

## Gate 2 pilot reference

Review U4 and U5 on `feat/stack-v2-factory` in
`~/Projects/stack-v2-worktree`. See [the state file](state.md) for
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
