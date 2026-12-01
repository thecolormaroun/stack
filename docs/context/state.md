# Stack v2 Gate 1 state

The Gate 1 review branch is `feat/stack-v2-factory`, based on
`73136f944db1dd2a1d398a80fe10b7cacf2c6859` from `origin/main`. The primary
checkout stayed at `0da4f2e3c8598bbb807db2a90e014366094124eb`.

## Private restore evidence

The owner-local archive is `~/.local/share/stack/archive/2026-12-01-pre-v2/`
(mode `0700`). It contains a Git mirror with the local and fetched refs and
PR heads 48, 54, 55, and 56. The staged tree is
`89cd32fd7f4eb85500e107ddc455a310f7fba419`. The archive holds the raw index,
an export of staged changes, a full working-tree snapshot, and a SHA-256
manifest.

A restore to temporary directories reproduced both different versions of all
six `AM` files and matched all 399 porcelain entries (577 with untracked
directories expanded). The working snapshot covers 9,521 members, including
the ignored-file inventory. The separately restored
`~/.local/share/stack/archive/2026-12-01-host-skills.tar.gz` (mode `0600`)
covers 5,285 members and preserves symlink targets.

## Review surface

- 38 flat skills, including 20 core and 18 Emil bundles.
- Seven design rules, of which three carry explicit web triggers. Six iOS
  rules, each scoped to Apple mobile development.
- Antigravity, Codex, and optional Claude staging can be exercised with a
  temporary home. `doctor` reports host prerequisites independently of the
  staging and pack checks.
- The current shell resolves Codex CLI 0.164.0 and Node 26.5.0. The doctor
  targets are Codex CLI 0.171+ and Node 24. Compound Engineering 3.40.0 reports
  healthy project config and identifies `ast-grep` as an optional missing tool.
