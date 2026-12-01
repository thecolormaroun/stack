# Compound Engineering 3.39+ stage contracts

## Establish the feature branch and pack configuration

Use a repository with an initial commit on `main`. Initialize that baseline
for greenfield work and switch to `feat/<slug>`. In an existing project,
preserve user changes and use a separate worktree if the current checkout is
already occupied.

From the actual feature checkout, find the installed `packs-resolve.py`
in Compound Engineering's `ce-setup` bundle. Run
`python3 "$resolver" --declared-only` and require `errors == []`. Inspect the
existing declaration before editing. Preserve other config and pack entries,
amend the matching entry once, and avoid duplicate pack IDs across sources.
Commit the configuration in `.compound-engineering/config.yaml`.

```yaml
cross_model_review_mode: off
packs:
  - source: ~/.local/share/stack/stage/packs
    pack: [design-craft]
```

Use `[design-craft, ios-craft]` for iOS and Expo. Use `source: packs` in the
Stack repository. Set `cross_model_review_mode: off` unless the user explicitly
requested cross-model review for this job. Run `python3 "$resolver"` from
the feature worktree. Require `errors == []` and every selected pack ID in
`roots[].id` before UI planning or implementation.

## Build, polish, and commit

Save the approved direction in `DESIGN.md`, then run `ce-plan` and retain
the actual plan path. Commit the pack config, design, and plan. Require empty
`git status --porcelain` before invoking
`ce-work mode:return-to-caller <plan>`. Resume from its completion result and
run `$stack-polish` with the selected platform's Emil skills before shipping.
Commit the finished implementation and deliberate source writeback.

## Verify one candidate

1. Require empty `git status --porcelain` and nonempty
   `git diff --name-only main...HEAD`. Record
   `candidate_commit_sha = git rev-parse HEAD`, the `main` commit and
   merge base, branch, platform, and plan path.
2. Run `ce-code-review mode:agent base:main plan:<path>` on that checkout.
   Read the review receipt and resolve blocking findings. Run
   `$review-animations` against the candidate, recording findings or the
   observed absence of motion. Run the platform gate and exercise the brief's
   acceptance task.
3. Retain review, motion, and QA results with the SHA, commands, test target,
   screenshots or logs, and local launch location. Keep generated receipts
   outside tracked source. Recheck SHA, base and cleanliness after each gate
   and before delivery. Any source edit or commit invalidates previous
   receipts. Commit the new candidate and rerun all three gates.
4. Deliver the local result by default. If the user authorized an external
   target, send only the verified candidate there and include the resulting
   link or receipt. Verify live web health after an authorized deploy.
