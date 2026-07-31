---
name: isolation
title: Isolation record (verify_ratio_corridor)
desc: |
  The blind's command-output record: first-iteration merge-base,
  per-iteration isolation checks, and the frozen-artifact custody
  baseline shas.
tags: []
sources: []
created: 2026-07-31T05:39:28Z
updated: 2026-07-31T05:39:28Z
---

# Isolation record (verify_ratio_corridor)

First-iteration merge-base (git merge-base HEAD main.collatz):
e6870cdc2986eeecde8f1314de3e7c2674313b85

Iteration 88.1 PREPARE checks:

- committed-clean: git status clean except untracked own-node dir .fractal/main.collatz.verify_ratio_corridor/ (own scaffolding); no MERGE_HEAD (rev-parse exit 1); git log --merges main.collatz..HEAD empty
- merge-base: e6870cdc2986eeecde8f1314de3e7c2674313b85 (== HEAD, first iteration; recorded above)
- pin: git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498 -> exit 0
- subscriptions: `fractal radio subs` -> empty table (header only)
- inbox: 0 unread, 0 total (no arrivals to log)

Custody baseline (recorded 88.1 PREPARE, re-check before filing):
ddfd1b4c1b5ee4ea12ff7836c8f2cb14625e1d621f2314d9e168e66e88418664  CANDIDATE_PROOF.md
c6f9fc9c30affa39888dc2f5f1d6fd06986f271610dd1eb03f207037f89b8a79  output.json
100f15b2f813e9cf184b6684c29312f3b4a0ca85ee0d6d7e20ba63c08f59c236  gap_criterion_audit.py
Frozen-tree mtimes all precede freeze commit 02a6bcdb (22:33:36 -0600).
Committed row is path-pinned, NOT sha-pinned (no shas at 02a6bcdb).
Seed check-count 34,867 vs frozen output.json "checks": 34903 — reconcile at EXECUTE.
