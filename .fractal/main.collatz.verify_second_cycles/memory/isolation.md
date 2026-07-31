---
name: isolation
title: Isolation record (PREPARE, per-iteration)
desc: ...
tags: []
sources: []
created: 2026-07-31T15:16:28Z
updated: 2026-07-31T15:16:28Z
---

# Isolation record (PREPARE, per-iteration)

## Iteration 107.1 (first iteration)

Four blind checks, each read from command output:

1. **Committed-clean / no-merge**: `git status` → "nothing added to commit but
   untracked files present"; only untracked path is this node's own directory
   `.fractal/main.collatz.verify_second_cycles/`. No `MERGE_HEAD` (checked:
   "no MERGE_HEAD"). `git log --merges main.collatz..HEAD` printed nothing.
2. **Merge-base recorded (first iteration)**:
   `git merge-base HEAD main.collatz` = `009a3af42b189bd38eb6cf0a99a102c5c69b9313`
   — equals the pinned freeze commit. Later iterations compare literal hashes
   against this line.
3. **Seed pin resolves**: `git cat-file -e 009a3af42b189bd38eb6cf0a99a102c5c69b9313`
   exited 0; `git archive 009a3af4... math/lemmas.md | tar -tf -` extracted
   (`math/lemmas.md` listed) — artifact reads go through `git archive` only.
4. **Subscription table**: was auto-wired with two subs to `main.collatz`
   (public sub_id 358, outbox sub_id 357, created 2026-07-31T14:17:06.941Z,
   commissioning time — never read, no feed consumed). Both unsubscribed in
   PREPARE 107.1; `fractal radio subs` now prints header only (EMPTY).

Inbox at PREPARE 107.1: 0 unread, 0 total — no arrivals to log. Seal holds.

Seed integrity: `grep -rn '{{' steps/` printed nothing (exit 1) — no unfilled
slots.
sibling process-listing exposure incident (COMMIT 107.1): the COMMIT step's mandated process scan ('ps aux | grep') printed a sibling node's shell command line (main.collatz.g2p.verify_g2p_pool7, an L582-record harness invocation with a RECORD.md fragment about an incomplete adoption record). Not an archive/corpus search; occurred AFTER Lot A's verdict was filed and audited; content is custody metadata about L582 (a Lot A dependency already checked against the live ledger, the only tier authority) and touches neither lot's mathematics. Recorded here for the next report's Independence section; flagged to the commissioner in the COMMIT outbox line; no further sibling surface was read.

## Iteration 107.2

Four blind checks, each read from command output:

1. **Committed-clean / no-merge**: `git status` → "nothing to commit, working
   tree clean" (node directory now committed). No `MERGE_HEAD` present.
   `git log --merges main.collatz..HEAD` printed nothing.
2. **Merge-base unmoved**: `git merge-base HEAD main.collatz` =
   `009a3af42b189bd38eb6cf0a99a102c5c69b9313` — literal-hash equal to the
   107.1 recorded value and to the freeze pin. No drift.
3. **Seed pin resolves**: `git cat-file -e 009a3af4...` exited 0;
   `git archive 009a3af4... math/lemmas.md | tar -tf -` extracted
   (`math/lemmas.md` listed).
4. **Subscription table EMPTY**: `fractal radio subs` prints header only.

Inbox at PREPARE 107.2: 0 unread, 0 total — no arrivals to log, no KILL/STOP.
Seal holds. Seed integrity: `grep -rn '{{' steps/` printed nothing (exit 1).
