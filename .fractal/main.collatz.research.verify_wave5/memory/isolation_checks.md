---
name: isolation_checks
desc: Blind-check baseline and per-iteration isolation results (PREPARE step).
tags: []
sources: []
created: 2026-07-31T08:51:59Z
updated: 2026-07-31T08:51:59Z
---

# isolation_checks

Baseline recorded at the first PREPARE (iteration 96.1). Every later
iteration re-runs the checks and compares against this page; a moved
merge-base or any failed check is an isolation breach — fail-loud stop.

## Baseline (recorded iteration 96.1)

- Merge-base (invariant hash): `git merge-base HEAD main.collatz.research`
  → `078a0492eb6911dc3263b4f392ff34aa1f0e526e` (equals the frozen pin —
  the branch forked at the pin).
- Frozen pin resolves: `git cat-file -e 078a0492eb6911dc3263b4f392ff34aa1f0e526e`
  → exit 0.

## Iteration 96.1 check results (read from command output)

1. Committed-clean / no-merge: `git status` → "nothing to commit, working
   tree clean"; no `MERGE_HEAD` in the worktree git dir;
   `git log --merges main.collatz.research..HEAD` → prints nothing.
2. Base unmoved: merge-base = `078a0492eb6911dc3263b4f392ff34aa1f0e526e`
   (baseline recorded this iteration).
3. Seed pins intact: pin resolves (exit 0); artifact reads will use
   `git archive 078a0492eb6911dc3263b4f392ff34aa1f0e526e <path>` extracted
   into scratch, never a working tree.
4. Subscription table EMPTY: `fractal radio subs` → header row only, no
   subscriptions; nothing auto-wired, nothing to unsubscribe.

Seed integrity: `grep -rn '{{' <steps dir>` → no output (exit 1). No
unfilled slots.

Inbox seal: `fractal radio messages` → 0 unread (0 total). No arrival
UUIDs to log at 96.1. Inbox stays sealed until the verdict is filed
(KILL/STOP from the commissioning parent is the sole exception).

***
