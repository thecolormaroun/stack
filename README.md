# Stack v2

Stack supplies design exploration, interface craft, and platform QA skills
alongside Compound Engineering. The [Gate 1 handoff](docs/context/handoff.md)
records the current build and rollout boundary.

```sh
python3 scripts/stack.py validate
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
python3 scripts/stack.py doctor --json
python3 scripts/stack.py update --check
```

To inspect the plugin locally, stage it in a temporary directory with
`stack.py sync --stage-only --stage-dir <dir> --home <mock-home>`. Review
[the skills](registry/catalog.json) and the [design](packs/design-craft/README.md)
and [iOS](packs/ios-craft/README.md) packs.
