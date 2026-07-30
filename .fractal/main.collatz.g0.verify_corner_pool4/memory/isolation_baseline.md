---
name: isolation_baseline
desc: Invariant isolation-fence hashes and subscription state for every PREPARE comparison.
tags: [isolation, prepare]
sources: []
created: 2026-07-30T13:29:00Z
updated: 2026-07-30T13:29:00Z
---

# isolation_baseline

Current invariant baseline, with every value read from command output rather
than recollection.

- **Committed-clean / no-merge state**: `git status` — clean except the
  untracked node dir `.fractal/main.collatz.g0.verify_corner_pool4/`
  (this node's own scaffold, expected pre-COMMIT); no `MERGE_HEAD`; no
  conflict markers. `git log --merges main.collatz.g0..HEAD` printed
  nothing.
- **Merge-base (invariant hash)**: `git merge-base HEAD main.collatz.g0`
  = `75ea091a412e9ef7a95d7db48bf0936c161fa989` (the branch-cut parent
  tip). Every PREPARE re-runs and compares literally.
- **Seed pin resolves**: `git cat-file -e
  42d65f4366d45736499f7c469a453643ab532b87` exit 0. Frozen artifact reads
  go through `git archive 42d65f4366d45736499f7c469a453643ab532b87`
  extraction, never a working tree.
- **Seed integrity**: `grep -rn '{{' .fractal/.../steps/` printed nothing
  (exit 1, no matches).
- **Subscription self-check**: the initial table was NOT empty — two
  auto-wired subs to `main.collatz.g0` (channels: public, outbox),
  sub_ids 156/155, created with the node scaffold.
  Both removed via `fractal radio unsub` BEFORE any feed read; inbox at
  removal time: 0 unread, 0 total — no message was ever consumed through
  them. `fractal radio subs` now prints an empty table.
- **Inbox arrivals log** (UUIDs, for the report's independence section):
  none.

***
