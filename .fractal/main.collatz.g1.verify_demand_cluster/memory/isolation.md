---
name: isolation
desc: Isolation-check record across iterations — merge-base, pin, blind status, subscriptions; the report's independence section reads from here.
tags: []
sources: []
created: 2026-07-31T03:11:25Z
updated: 2026-07-31T03:11:25Z
---

# isolation

Blind-check record, each fact read from command output. The PREPARE step
re-runs these every iteration and compares against this page; the report's
independence section carries them.

## Reference values (recorded at iteration 81.1, first iteration)

- **Merge-base (invariant reference)**: `git merge-base HEAD main.collatz.g1`
  = `b40581bb2e675df61fb426d9d386d31a85b0c12b`. Any later iteration reading a
  different hash is upstream integration — fail-loud, radio the parent.
- **Pinned artifact commit**: `879fe71bb18eb0f708ab72ddedf2da16f55613b9` —
  `git cat-file -e` succeeds at 81.1. All subject reads go through
  `git archive 879fe71bb18eb0f708ab72ddedf2da16f55613b9` into scratch, never a
  working tree.

## Iteration 81.1 (PREPARE, 2026-07-31T03:11Z)

- Seed integrity: `grep -rn '{{' .fractal/.../steps/` printed nothing
  (exit 1) — no unfilled slots.
- Committed-clean: `git status` shows only the untracked node seed
  `.fractal/main.collatz.g1.verify_demand_cluster/` (this node's own,
  committed at COMMIT); no tracked edits, no `MERGE_HEAD`, no conflict
  markers.
- No merge commits: `git log --merges main.collatz.g1..HEAD` printed nothing.
- Merge-base: `b40581bb2e675df61fb426d9d386d31a85b0c12b` (recorded above).
- Pin resolves: `git cat-file -e 879fe71b...` exit 0.
- Inbox: `fractal radio messages` — 0 unread, 0 total. No arrival UUIDs to
  log.
- Subscriptions: table held two AUTO-WIRED rows at first check (sub 269 →
  main.collatz.g1 outbox, sub 270 → main.collatz.g1 public, both created
  2026-07-31T03:00:14Z with the seed). No feed message was ever read
  (inbox 0 total, no `feed`/`read --feed` invocation preceded the check).
  Both removed via `fractal radio unsub --node=main.collatz.g1`
  ("Removed 2 subscriptions."); table re-listed EMPTY.

***
