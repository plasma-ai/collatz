---
name: isolation
title: Isolation record (verify blind — carried into the report's Independence section)
desc: ...
tags: []
sources: []
created: 2026-07-30T16:07:40Z
updated: 2026-07-30T16:07:40Z
---

# Isolation record (verify blind — carried into the report's Independence section)

## Baseline (iteration 1, PREPARE, 2026-07-30T15:42Z)

- **Merge-base (invariant reference)**: `git merge-base HEAD main.collatz.g2p`
  → `97dee8c3ceefca73a2079e4a4250a6d240d02449` — equal to the pinned commit;
  HEAD is at the pin. Every later iteration re-runs and compares literal
  hashes against this line.
- **Committed-clean / no-merge**: `git status` shows no uncommitted edits and
  no MERGE_HEAD; sole untracked path is this node's own seed dir
  `.fractal/main.collatz.g2p.verify_g2p_pool4/` (present in the commissioning
  snapshot — the node's own artifacts, not foreign edits).
  `git log --merges main.collatz.g2p..HEAD` prints nothing.
- **Pin resolves**: `git cat-file -e 97dee8c3ceefca73a2079e4a4250a6d240d02449`
  exits 0.
- **Artifact read from committed bytes**: `git archive 97dee8c3… | tar -x -C
  <node>/tmp/frozen` succeeded; all lot paths read from that extraction (or
  `git show 97dee8c3:<path>`), never from any working tree.
- **Subscription table EMPTY**: two auto-wired subscriptions found at first
  check (main.collatz.g2p public + outbox, sub_ids 172/171), both removed
  before any message was consumed; `fractal radio subs` now prints the empty
  header only.
- **Inbox UUID log**: inbox listed via metadata only (`fractal radio
  messages`): 0 unread, 0 total — no UUIDs to log at PREPARE. Seal holds; no
  bodies read.

## Seed integrity

- `grep -rn '{{' <node>/steps/` printed nothing (exit 1) — no unfilled
  commissioning slots.

## Iteration 2 re-check (PREPARE, 2026-07-30T16:14Z)

- **Merge-base**: re-ran → `97dee8c3ceefca73a2079e4a4250a6d240d02449` —
  literal match to the baseline above. Base unmoved.
- **Committed-clean / no-merge**: `git status --porcelain` empty (the seed dir
  is now committed via 53.1's COMMIT `6816aa62`); no MERGE_HEAD; no merge
  commits vs parent; no conflict markers in the tree.
- **Pin resolves**: `git cat-file -e 97dee8c3…` exit 0; frozen extraction
  `<node>/tmp/frozen/` verified identical to the pin's top-level tree via
  `git ls-tree` (`harness/`, `report/` are genuine pin dirs).
- **Subscriptions EMPTY**: `fractal radio subs` header only. Inbox: 0 unread,
  0 total — no UUIDs to log. Seal holds.
- **Seed integrity**: `grep -rn '{{' <node>/steps/` printed nothing (exit 1).

## Iteration 3 re-check (PREPARE, 2026-07-30T16:47Z)

- **Merge-base**: re-ran → `97dee8c3ceefca73a2079e4a4250a6d240d02449` —
  literal match to the baseline above. Base unmoved. HEAD `033a836e` (53.2's
  COMMIT), all commits this node's own.
- **Committed-clean / no-merge**: `git status --porcelain` empty; no
  MERGE_HEAD; `git log --merges main.collatz.g2p..HEAD` prints nothing.
- **Pin resolves**: `git cat-file -e 97dee8c3…` exit 0.
- **Subscriptions EMPTY**: `fractal radio subs` header only. Inbox: 0 unread,
  0 total — no UUIDs to log. Seal holds.
- **Seed integrity**: `grep -rn '{{' <node>/steps/` printed nothing (exit 1).

## Iteration 4 re-check (PREPARE, 2026-07-30T17:26Z)

- **Merge-base**: re-ran → `97dee8c3ceefca73a2079e4a4250a6d240d02449` —
  literal match to the baseline above. Base unmoved. HEAD `fafaa245` (53.3's
  COMMIT), all commits this node's own.
- **Committed-clean / no-merge**: `git status --porcelain` empty; no
  MERGE_HEAD; `git log --merges main.collatz.g2p..HEAD` prints nothing.
- **Pin resolves**: `git cat-file -e 97dee8c3…` exit 0.
- **Subscriptions EMPTY**: `fractal radio subs` header only. Inbox: 0 unread,
  0 total — no UUIDs to log. Seal holds.
- **Seed integrity**: `grep -rn '{{' <node>/steps/` printed nothing (exit 1).

## Iteration 5 re-check (PREPARE, 2026-07-30T18:15Z)

- **Merge-base**: re-ran → `97dee8c3ceefca73a2079e4a4250a6d240d02449` —
  literal match to the baseline above. Base unmoved. HEAD `5b11a5a9` (53.4's
  COMMIT), all commits this node's own.
- **Committed-clean / no-merge**: `git status --porcelain` empty; no
  MERGE_HEAD; `git log --merges main.collatz.g2p..HEAD` prints nothing.
- **Pin resolves**: `git cat-file -e 97dee8c3…` exit 0. Frozen extraction
  `<node>/tmp/frozen/` intact.
- **Subscriptions EMPTY**: `fractal radio subs` header only. Inbox: 0 unread,
  0 total — no UUIDs to log. Seal holds; no KILL/STOP present.
- **Seed integrity**: `grep -rn '{{' <node>/steps/` printed nothing (exit 1).
