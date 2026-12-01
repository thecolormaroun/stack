# Gate 1 review handoff

Review U1 through U3 on `feat/stack-v2-factory`. Use
[the state file](state.md) for archive evidence and
[the decisions file](decisions.md) for the curation choices. The owner-local
`gate1-verification.txt` in the archive records the commands and candidate
revision.

```sh
wc -l scripts/stack.py
python3 scripts/stack.py validate
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
bash scripts/security/scan-sensitive-content.sh
gitleaks dir --redact --config .gitleaks.toml .
python3 scripts/stack.py update --check
```

Use a temporary home and stage to test strict Antigravity validation and host
link targets. The update tests use an isolated bare Git fixture and observe
the staged branch independently of its caller's checkout. Both Compound Packs
resolve in the repository and in a linked Git worktree.

Gate 2 begins at U4 after review. The live host cutover, schedule changes, and
external publication belong to their approved later stages.
