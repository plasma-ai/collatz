---
name: isolation_checks
title: Isolation checks — verify_transport_bundles
desc: |
  The four isolation facts, subscription check, and inbox-arrival log
  recorded from command output at each PREPARE — the source rows for the
  report's independence section.
tags: []
sources: []
created: 2026-07-30T13:52:58Z
updated: 2026-07-30T13:52:58Z
---

# Isolation checks — verify_transport_bundles

Recorded from command output at each PREPARE. The report's independence
section is assembled from these rows.

## Iteration 51.1 (first iteration)

- Seed integrity: `grep -rn '{{' .../steps/` printed nothing (exit 1, no
  matches). No unfilled slots.
- Worktree state: `git status` — branch
  `main.collatz.research.verify_transport_bundles`, nothing to commit; sole
  entry is the untracked node-own seed directory
  `.fractal/main.collatz.research.verify_transport_bundles/` (present since
  commissioning, this node's own write surface). No `MERGE_HEAD`, no
  conflict markers. `git log --merges main.collatz.research..HEAD` printed
  nothing.
- Merge-base (FIRST-ITERATION BASELINE, compare literal hash every later
  iteration): `git merge-base HEAD main.collatz.research` =
  `d6730a8389c6c5a2ed91630ac87020819b422a71` — identical to the frozen
  artifact pin.
- Pin resolves: `git cat-file -e d6730a8389c6c5a2ed91630a c87020819b422a71`
  exit 0 (command run without the space; line wrapped here only).
  Artifacts will be read via `git archive d6730a83...` into scratch, never
  from a working tree.
- Inbox: `fractal radio messages` — 0 unread, 0 total. No arrivals to log,
  no KILL/STOP. Seal intact: no bodies opened.
- Subscription table: `fractal radio subs` showed TWO auto-wired
  subscriptions (sub 164 public, sub 163 outbox, both to
  `main.collatz.research`, created 2026-07-30T13:35:52Z at commissioning).
  Feed METADATA was listed once to confirm zero bodies consumed (subjects
  only exposed; all content already present in this node's own seed
  NODE.md); both subscriptions then removed via `fractal radio unsub`;
  `fractal radio subs` now prints an empty table. No feed/inbox bodies
  were ever read.

## Iteration 51.1 (verdict-time recheck)

- Worktree HEAD remains
  `d6730a8389c6c5a2ed91630ac87020819b422a71`; status contains only this
  node's untracked write surface. No `MERGE_HEAD`, branch merge commit, or
  conflict marker exists.
- The parent ref is now
  `89da162e0e860cd1f33198fa0d9eb0bb927b322a`, but the merge-base remains
  the first-iteration baseline
  `d6730a8389c6c5a2ed91630ac87020819b422a71`. No parent byte entered the
  worktree.
- The pin still resolves. Target reads remain from the fresh archive.
- `fractal radio subs --json` printed `[]`.
- Inbox metadata again printed 0 unread, 0 total, and `[]`. The arrival UUID
  list remains empty and the seal remains intact.
- Printed command record: `tmp/execute/final_isolation.txt`.
