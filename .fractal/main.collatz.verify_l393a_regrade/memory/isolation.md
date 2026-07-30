---
name: isolation
desc: PREPARE isolation baseline and per-iteration blind checks (verify steward).
tags: []
sources: []
created: 2026-07-30T19:02:17Z
updated: 2026-07-30T19:02:17Z
---

# isolation

Baseline recorded at iteration 56.1 (first iteration). Every later PREPARE
re-runs the four checks and compares against this page; a mismatch is an
ISOLATION BREACH — fail loud, radio the commissioner, no verification work.

## Baseline (iteration 56.1)

- **Merge-base (invariant hash):** `git merge-base HEAD main.collatz` →
  `363fde285d4b853069cfe1c820ea5d7b50278498` (equals the seed's pinned
  freeze commit).
- **Committed-clean:** `git status` → only untracked
  `.fractal/main.collatz.verify_l393a_regrade/` (this node's own dir);
  no MERGE_HEAD, no conflict markers.
- **No merge commits:** `git log --merges main.collatz..HEAD` → printed
  nothing.
- **Pin resolves:** `git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498`
  → exit 0 ("pin resolves").
- **Subscriptions:** two auto-wired subs found (main.collatz public + outbox,
  sub_ids 182/181), removed at PREPARE before any feed read; `fractal radio
  subs` now prints an empty table. No feed message was ever consumed.
- **Inbox:** `fractal radio messages` → 0 unread (0 total). No arrivals to
  log; seal holds.
- **Seed integrity:** `grep -rn '{{' .../steps/` → no output (exit 1).

## Iteration log

- 56.1: baseline recorded; all four checks green.
