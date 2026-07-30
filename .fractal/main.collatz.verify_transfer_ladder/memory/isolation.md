---
name: isolation
desc: PREPARE isolation-check ledger — the blind's evidence, one block per iteration.
tags: []
sources: []
created: 2026-07-30T19:02:47Z
updated: 2026-07-30T19:02:47Z
---

# isolation

Four checks per PREPARE, each read from command output. The merge-base hash
recorded on iteration 1 is the invariant every later iteration compares
against.

***

## Baseline (iteration 57.1)

- **Merge-base (invariant):** `git merge-base HEAD main.collatz` →
  `363fde285d4b853069cfe1c820ea5d7b50278498` — identical to the pinned
  freeze commit.

## Iteration 57.1 (first)

1. **Committed-clean / no merge:** `git status` → only untracked
   `.fractal/main.collatz.verify_transfer_ladder/` (this node's own
   directory, present since spawn); no tracked-file edits, no
   `MERGE_HEAD`, no conflict markers.
   `git log --merges main.collatz..HEAD` → printed nothing. PASS.
2. **Base unmoved:** first iteration — baseline recorded above. PASS.
3. **Pin resolves:** `git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498`
   → exit 0. Artifact reads will use
   `git show 363fde28...:<path>` / `git archive`, never a working tree. PASS.
4. **Subscription table:** `fractal radio subs` showed two auto-wired
   subscriptions (main.collatz public, main.collatz outbox); no feed
   message was ever read (`fractal radio messages`: 0 total), so nothing
   was consumed. Both unsubscribed
   (`fractal radio unsub --node=main.collatz --channel=public|outbox`);
   table now empty. PASS (auto-wired subs removed unread).

Inbox at PREPARE: 0 unread, 0 total — no arrivals to log.

Seed integrity: `grep -rn '{{' steps/` printed nothing (exit 1). PASS.

Budget read back from `config.json`: `max_cost` 275.0, `max_iter_cost`
80.0, `reserve_budget` 27.5 — matches the seed.

## Iteration 57.2

1. **Committed-clean / no merge:** `git status` → "nothing to commit,
   working tree clean" (node dir committed at 57.1's COMMIT); no
   `MERGE_HEAD` (`git rev-parse -q --verify MERGE_HEAD` exit 1); no
   conflict markers in tracked `*.md` (only the documentation mention in
   `wiki/math_authoring.md:74`). `git log --merges main.collatz..HEAD` →
   printed nothing. PASS.
2. **Base unmoved:** `git merge-base HEAD main.collatz` →
   `363fde285d4b853069cfe1c820ea5d7b50278498` — identical to the 57.1
   baseline. PASS.
3. **Pin resolves + committed-bytes reads:**
   `git cat-file -e 363fde28…` → exit 0;
   `git archive 363fde28… math/…/leads/band_to_digit_transfer | tar -t`
   → listed the lot's files, exit 0. PASS.
4. **Subscription table:** `fractal radio subs` → header only, no rows
   (empty since 57.1's unread unsubscribes). PASS.

Inbox: 0 unread, 0 total — no arrivals to log by UUID. Seal holds.

## Iteration 57.3

1. **Committed-clean / no merge:** `git status` → "nothing to commit,
   working tree clean"; no `MERGE_HEAD` (`git rev-parse -q --verify
   MERGE_HEAD` exit 1); `git log --merges main.collatz..HEAD` → printed
   nothing. PASS.
2. **Base unmoved:** `git merge-base HEAD main.collatz` →
   `363fde285d4b853069cfe1c820ea5d7b50278498` — identical to the 57.1
   baseline. PASS.
3. **Pin resolves + committed-bytes reads:**
   `git cat-file -e 363fde28…` → exit 0;
   `git archive 363fde28… math/…/leads/repetition_length_rigidity
   math/…/leads/escape_time_complexity_floor | tar -t` → listed both
   lots' files, exit 0. PASS.
4. **Subscription table:** `fractal radio subs` → header only, no rows.
   PASS.

Inbox: 0 unread, 0 total — no arrivals to log by UUID. Seal holds.
Seed integrity: `grep -rn '{{' steps/` printed nothing (exit 1). PASS.
