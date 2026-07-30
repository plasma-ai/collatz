---
name: isolation_checks
title: Isolation checks (verify_second_cycle)
desc: ...
tags: []
sources: []
created: 2026-07-30T11:38:46Z
updated: 2026-07-30T11:38:46Z
---

# Isolation checks (verify_second_cycle)

## Iteration 45.1 (first iteration, 2026-07-30)

1. Committed-clean / no-merge: `git status` — nothing to commit; only untracked
   `.fractal/main.collatz.verify_second_cycle/` (this node's own seed scaffolding,
   present since commissioning). `git rev-parse -q --verify MERGE_HEAD` — exit 1
   (no merge in progress). `git log --merges main.collatz..HEAD` — prints nothing.
   `git diff HEAD` — empty. Conflict-marker scan: sole hit is documentation text
   at wiki/math_authoring.md:74 (quotes a grep command), committed content.
2. Merge-base (recorded first iteration; compare literal hash every later iteration):
   91c1fca6f2386723ecd7151886b2c49aaa4deac2
3. Pin check: pin=91c1fca6f2386723ecd7151886b2c49aaa4deac2 resolves=yes; merge-base==pin: yes
   `git archive <pin> | tar -t` extracts, 8886 paths listed (exit 0).
4. Subscription table: two auto-wired subs (main.collatz public + outbox) found on
   first PREPARE; feed METADATA listed only (no bodies read, nothing consumed);
   both unsubscribed; `fractal radio subs` now prints headers only (EMPTY).

Inbox: 0 unread, 0 total at first PREPARE. No KILL/STOP. No arrivals to log.

## Iteration 45.2 (2026-07-30)

1. Committed-clean / no-merge: `git status` — "nothing to commit, working tree
   clean". `git log --merges main.collatz..HEAD` — prints nothing. No
   `MERGE_HEAD` present.
2. Merge-base re-run: `git merge-base HEAD main.collatz` prints
   91c1fca6f2386723ecd7151886b2c49aaa4deac2 — literal match with the recorded
   45.1 hash. Base unmoved.
3. Pin check: `git cat-file -e 91c1fca6...` exits 0 (resolves);
   `git archive 91c1fca6... | tar -t` lists 8886 paths, exit 0.
4. Subscription table: `fractal radio subs` prints headers only (EMPTY).

Inbox at 45.2 PREPARE: 0 unread, 0 total. No KILL/STOP. No arrivals to log.
