---
name: isolation
desc: Isolation-blind check records per iteration (merge-base baseline, pin, clean state, subscriptions) for the report's independence section.
tags: []
sources: []
created: 2026-07-30T21:43:38Z
updated: 2026-07-30T22:24:58Z
---

# isolation

Baseline recorded at iteration 67.1 (first iteration). Every later PREPARE
re-runs these commands and compares against the literal values here; any
mismatch is an ISOLATION BREACH (fail-loud, radio parent, no repair).

- **Merge-base baseline** (`git merge-base HEAD main.collatz.g0`):
  `f599dd371ed6ffdf1770f38837add4c962064b94`
- **Frozen pin** (`git cat-file -e f5846e4a723a0204af3de740b1ea7deb75f726ec`):
  resolves (exit 0) — all lot reads via `git archive` from this commit, never
  a working tree.
- **Committed-clean**: `git status` shows only the node's own untracked
  `.fractal/main.collatz.g0.verify_pool6/` scaffold (present in the seed
  snapshot); no `MERGE_HEAD`, no conflict markers;
  `git log --merges main.collatz.g0..HEAD` prints nothing.
- **Subscription table**: EMPTY at 67.1 (`fractal radio subs` — header row
  only, nothing auto-wired, nothing to unsubscribe).
- **Inbox at 67.1**: 0 unread, 0 total — no arrivals to log by UUID yet; seal
  held.

Iteration 67.2 re-check: all four checks match the baseline literally —
worktree committed-clean (one own commit `7832666c` since base, no merges),
merge-base `f599dd371ed6ffdf1770f38837add4c962064b94` unchanged, pin resolves
with `git archive` extraction working, subscriptions EMPTY, inbox 0 unread /
0 total (no UUIDs to log). No breach.

Iteration 67.3 re-check: all four checks match the baseline literally —
worktree committed-clean (`git status --porcelain` prints nothing at all now:
the node's own iteration commits `7832666c`/`a8b2fd61` folded the scaffold;
no `MERGE_HEAD`, `git log --merges main.collatz.g0..HEAD` empty), merge-base
`f599dd371ed6ffdf1770f38837add4c962064b94` unchanged, pin resolves with
`git archive` extraction of the lot-3 path listing files (exit 0),
subscriptions EMPTY (header row only), inbox 0 unread / 0 total (no UUIDs to
log). Seed grep clean (exit 1, no hits). No breach.

Iteration 67.4 re-check: all four checks match the baseline literally —
worktree committed-clean (`git status` clean, own commits
`7832666c`/`a8b2fd61`/`c86d07ee` since base; no `MERGE_HEAD`,
`git log --merges main.collatz.g0..HEAD` empty), merge-base
`f599dd371ed6ffdf1770f38837add4c962064b94` unchanged, pin resolves with
`git archive` extraction listing committed files (exit 0), subscriptions
EMPTY (header row only), inbox 0 unread / 0 total (no UUIDs to log). Seed
grep clean (exit 1, no hits). No breach.

***
