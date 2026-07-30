---
name: isolation
title: Isolation record — verify_capacity_l586
desc: |
  Frozen-vehicle isolation baseline: clean branch, invariant merge-base,
  resolving pins, empty subscriptions, and sealed inbox.
tags: []
sources: []
created: 2026-07-30T00:34:59Z
updated: 2026-07-30T00:34:59Z
---

# Isolation record — verify_capacity_l586

This is the vehicle's invariant preparation baseline. Every boundary check
compares against the literal values here.

- Merge-base (`git merge-base HEAD main.collatz.research`):
  `c1bb0c2292bc9bb5911e3a6a1aacc9bc9a062b42`
- Worktree at first PREPARE: `git status` → "nothing to commit, working
  tree clean"; `git log --merges main.collatz.research..HEAD` → empty.
- Frozen-artifact pin resolves: `git cat-file -e
  a5b4ddfd544f175e325795dcfcf16897d5141646` → exit 0 (commit is
  main.collatz.research iteration 5.5, the L585/L586 mint).
- Secondary seed pin resolves: `git cat-file -e
  000f274e3b86af8167b2a0700c6a80094d9da96b` → exit 0 (merge
  main.collatz.research.bt_d1_d3_cell).
- Subscription table: `fractal radio subs` → empty (header row only);
  nothing auto-wired, nothing unsubscribed because nothing existed.
- Inbox at first PREPARE: `fractal radio messages` → 0 unread, 0 total; no
  arrival UUIDs to log yet. Inbox sealed until verdict filed (KILL/STOP
  from commissioning parent only).
- Seed integrity: `grep -rn '{{' .fractal/<node>/steps/` → no output
  (exit 1), no unfilled slots.
