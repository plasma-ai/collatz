---
name: memory
desc: |
  Isolation baseline and durable state for the frozen G1 verification node.
tags: []
sources: []
created: 2026-07-31T09:33:11Z
updated: 2026-07-31T14:24:11Z
---

# memory

[[audits|audits]]: The attached AUDIT seat's per-iteration verdicts on this node's central
products, with fingerprint tokens.

[[report|report]]: Verdict-bearing report for the frozen G1 verification docket, with the
isolation record, per-row checklist, attacks, dependencies, and ordering.

[[state|state]]: Durable current state of the frozen G1 five-row verification docket.

***

## Isolation baseline (recorded at PREPARE, iteration 101.1)

All four blind checks read from command output, 2026-07-31:

- **Committed-clean / no-merge:** `git status` shows only the untracked node
  seed `.fractal/main.collatz.g1.verify_unlock_wave/` (this node's own,
  present since spawn); no `MERGE_HEAD`; `git log --merges
  main.collatz.g1..HEAD` prints nothing.
- **Merge-base (the invariant hash every later PREPARE compares against):**
  `git merge-base HEAD main.collatz.g1` =
  `f4816b2f15ec147d54bce68bf83b4954917bea10` (equals HEAD at spawn — fresh
  cut from the parent branch).
- **Pin resolves:** `git cat-file -e 02207a9aca110aeca5ac89d8998ac1cb7b52a886`
  exits 0. Artifact reads go through `git archive` of that commit only.
- **Subscription table:** two auto-wired subs (main.collatz.g1 public +
  outbox, created at spawn) removed at first PREPARE before any message was
  consumed — inbox held 0 total messages, feed never read. `fractal radio
  subs` now prints an empty table. No inbox arrivals to log (0 total).
