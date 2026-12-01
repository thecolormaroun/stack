# Stack

Stack adds design craft, exploration, finishing, and platform QA to Compound
Engineering. Use the target project's requirements and design decisions to
choose which skill or pack rule applies.

- Put runnable skills in `skills/<slug>/SKILL.md`. Keep their helper files and
  license notices in the same bundle.
- Put situational rules at the top level of `packs/design-craft/` or
  `packs/ios-craft/`. Store reference material under the matching `resources/`.
- Check changes with `python3 scripts/stack.py validate` and
  `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`.
- Use a temporary home and stage to test host sync. Ask before live host
  cutover, scheduling, publication, or deployment.
- Keep private data, secrets, and machine-specific paths out of the repository.
- See [current state](docs/context/state.md) and the
  [Gate 1 handoff](docs/context/handoff.md) before continuing the v2 rollout.
