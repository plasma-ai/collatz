---
name: isolation_log
title: Isolation log (verify_g2p_pool7)
desc: ...
tags: []
sources: []
created: 2026-07-31T13:33:46Z
updated: 2026-07-31T13:33:46Z
---

# Isolation log (verify_g2p_pool7)

Boundary-check results per iteration, read from command output. These feed
the report's `## Independence` section verbatim.

## Iteration 105.1 (2026-07-31T12:57:56Z) — PREPARE

- **Seed integrity**: `grep -rn '{{' .fractal/main.collatz.g2p.verify_g2p_pool7/steps/`
  printed nothing (exit 1, no matches). No unfilled slots.
- **Committed-clean / no-merge**: `git status` → "nothing to commit, working
  tree clean"; no `MERGE_HEAD` in
  `.git/worktrees/main.collatz.g2p.verify_g2p_pool7/`;
  `git log --merges main.collatz.g2p..HEAD` printed nothing.
- **Merge-base (first-iteration record, the invariant to compare against)**:
  `git merge-base HEAD main.collatz.g2p` →
  `9b36b5b9bea603d9a4b19902368e6f029dd66905`
- **Seed pin**: `git cat-file -e 9b36b5b9bea603d9a4b19902368e6f029dd66905`
  exit 0 (pin resolves).
  `git archive 9b36b5b9bea603d9a4b19902368e6f029dd66905 | tar -tf -` streams
  the tree (pipe status 0 0 0) — artifact readable from committed bytes.
- **Subscriptions**: `fractal radio subs` showed two auto-wired rows at node
  creation (sub 350 → main.collatz.g2p public; sub 349 → main.collatz.g2p
  outbox, both created 2026-07-31T12:56:05.730Z). Inbox at that moment:
  0 unread, 0 total — nothing consumed through them. Both unsubscribed
  (`fractal radio unsub --node main.collatz.g2p --channel public|outbox`);
  table now EMPTY.
- **Inbox UUID log**: `fractal radio messages` → 0 unread (0 total). No
  arrivals to log. Inbox remains sealed (metadata listing only; no `read`
  issued).

No isolation breach. No parked defects.

## Iteration 105.2 (2026-07-31T13:55:47Z) — PREPARE

- **Seed integrity**: `grep -rn '{{' .fractal/main.collatz.g2p.verify_g2p_pool7/steps/`
  printed nothing (exit 1, no matches). No unfilled slots.
- **Committed-clean / no-merge**: `git status --porcelain` printed nothing;
  no `MERGE_HEAD`; `git log --merges main.collatz.g2p..HEAD` printed nothing.
- **Merge-base**: `git merge-base HEAD main.collatz.g2p` →
  `9b36b5b9bea603d9a4b19902368e6f029dd66905` — identical to the
  iteration-105.1 record. Base unmoved.
- **Seed pin**: `git cat-file -e 9b36b5b9bea603d9a4b19902368e6f029dd66905`
  exit 0 (pin resolves).
  `git archive 9b36b5b9bea603d9a4b19902368e6f029dd66905 | tar -tf -` streams
  the tree (pipe status 0 0 0) — artifact readable from committed bytes.
- **Subscriptions**: `fractal radio subs` → header row only, table EMPTY.
- **Inbox UUID log**: `fractal radio messages` → 0 unread (0 total). No
  arrivals to log. Inbox remains sealed (metadata listing only; no `read`
  issued).

No isolation breach. No parked defects.

## Iteration 105.3 (2026-07-31T15:08:59Z) — PREPARE

- **Seed integrity**: `grep -rn '{{' .fractal/main.collatz.g2p.verify_g2p_pool7/steps/`
  printed nothing (exit 1, no matches). No unfilled slots.
- **Committed-clean / no-merge**: `git status --porcelain` printed nothing;
  no `MERGE_HEAD`; `git log --merges main.collatz.g2p..HEAD` printed nothing.
- **Merge-base**: `git merge-base HEAD main.collatz.g2p` →
  `9b36b5b9bea603d9a4b19902368e6f029dd66905` — identical to the
  iteration-105.1 record. Base unmoved.
- **Seed pin**: `git cat-file -e 9b36b5b9bea603d9a4b19902368e6f029dd66905`
  exit 0 (pin resolves).
  `git archive 9b36b5b9bea603d9a4b19902368e6f029dd66905 | tar -tf -` streams
  the tree (archive exit 0) — artifact readable from committed bytes.
- **Subscriptions**: `fractal radio subs` → header row only, table EMPTY.
- **Inbox UUID log**: `fractal radio messages` → 0 unread (0 total). No
  arrivals to log. Inbox remains sealed (metadata listing only; no `read`
  issued).

No isolation breach. No parked defects.
