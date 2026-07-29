---
name: isolation_checks
title: Isolation checks — verify_d1d3_thmr
desc: |
  Command-read isolation facts for the sealed-inbox fresh-context audit.
tags: []
sources: []
created: 2026-07-29T19:03:28Z
updated: 2026-07-29T19:03:28Z
---

# Isolation checks — verify_d1d3_thmr

Recorded from command output at PREPARE, iteration 16.1 (first iteration).

- Committed-clean / no-merge: `git status` → "nothing to commit, working tree
  clean"; no `MERGE_HEAD` in the worktree git-dir;
  `git log --merges main.collatz.research..HEAD` printed nothing.
- Merge-base (first-iteration baseline, compare literal hash every later
  iteration): `git merge-base HEAD main.collatz.research` →
  `000f274e3b86af8167b2a0700c6a80094d9da96b`
- Seed pin resolves: `git cat-file -e 000f274e3b86af8167b2a0700c6a80094d9da96b`
  → exit 0.
- Subscription table: two auto-wired rows found at first PREPARE
  (main.collatz.research public + outbox, created 2026-07-29T18:03:37Z, never
  read — no feed consumption occurred); both unsubscribed at PREPARE 16.1;
  `fractal radio subs` now prints the header only (EMPTY).
- Inbox at PREPARE 16.1: 0 unread, 0 total — no arrival UUIDs to log.
- Seed integrity: `grep -rn '{{' steps/` printed nothing (exit 1).
