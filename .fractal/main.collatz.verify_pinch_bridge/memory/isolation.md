---
name: isolation
desc: PREPARE isolation-check results per iteration (the blind's audit trail).
tags: []
sources: []
created: 2026-07-30T19:02:49Z
updated: 2026-07-30T19:02:49Z
---

# isolation

Per-iteration PREPARE isolation results, each read from command output.

## Iteration 58.1 (first iteration)

- **Committed-clean / no-merge**: `git status --porcelain` printed only
  `?? .fractal/main.collatz.verify_pinch_bridge/` (this node's own seed,
  committed this iteration per the fractal seed-commit exception); no
  `MERGE_HEAD`; `git log --merges main.collatz..HEAD` printed nothing.
- **Merge-base (recorded first iteration, compare literal hash each later
  iteration)**: `git merge-base HEAD main.collatz` =
  `363fde285d4b853069cfe1c820ea5d7b50278498`.
- **Seed pin resolves**: `git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498`
  exit 0; artifact reads go through `git show 363fde28...:<path>` /
  `git archive 363fde28...`, never a working tree.
- **Subscription table**: two auto-wired subscriptions found
  (`main.collatz` public + outbox, created at node commissioning
  2026-07-30T19:02:49Z); both removed via `fractal radio unsub` BEFORE any
  feed read — no message ever consumed through them; `fractal radio subs`
  now prints the empty header only.
- **Inbox**: `fractal radio messages` → 0 unread, 0 total. No KILL/STOP.
  No arrivals to log.
- **Budget read-back from config.json**: max_cost 220.0, max_iter_cost
  80.0, step_timeout 90m, reserve 22.0 — matches the seed.

## Iteration 58.2

- **Committed-clean / no-merge**: `git status --porcelain` printed nothing;
  no `MERGE_HEAD`; `git log --merges main.collatz..HEAD` printed nothing.
- **Merge-base**: `git merge-base HEAD main.collatz` =
  `363fde285d4b853069cfe1c820ea5d7b50278498` — literal match with the
  iteration-58.1 recording; base unmoved.
- **Seed pin resolves**: `git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498`
  exit 0.
- **Subscription table**: `fractal radio subs` prints the empty header only.
- **Inbox**: `fractal radio messages` -> 0 unread, 0 total. No KILL/STOP.
  No arrivals to log.
- **Seed integrity**: `grep -rn '{{' steps/` printed nothing.

***
