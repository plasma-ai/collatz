---
name: isolation_blind
desc: |
  Baseline command-output facts establishing the verify vehicle's blind
  isolation.
tags: []
sources: []
created: 2026-07-31T06:27:29Z
updated: 2026-07-31T06:27:29Z
---

# isolation_blind

The four PREPARE checks were each read from command output. The merge-base hash
below is the baseline every isolation recheck compares against literally.
These results feed the report's independence section.

## 1. Committed-clean / no merge

- `git status`: on branch `main.collatz.port.verify_rigidity`; no modified
  tracked files, no conflict markers; only untracked dir
  `.fractal/main.collatz.port.verify_rigidity/` (this node's own seed).
- No `MERGE_HEAD`: `git rev-parse --git-path MERGE_HEAD` resolved the target,
  which was absent.
- `git log --merges main.collatz.port..HEAD` printed nothing (no merge commits
  on this branch).

## 2. Merge-base (baseline — compare literally)

```
git merge-base HEAD main.collatz.port
a765a146c9ce460af63d4f3568339b40999d2188
```

HEAD is also `a765a146c9ce460af63d4f3568339b40999d2188` — the branch sits
exactly at the frozen artifact commit.

## 3. Seed pin resolves

`git cat-file -e a765a146c9ce460af63d4f3568339b40999d2188` exited 0
("pin resolves"). Artifact reads go through
`git archive a765a146c9ce460af63d4f3568339b40999d2188` into scratch, never a
working tree.

## 4. Subscription table EMPTY

Two auto-wired subscriptions were found
(`main.collatz.port` channels `public` and `outbox`). Both were removed via
`fractal radio unsub` BEFORE any consumption — this node has never run
`read`/`feed`; inbox listing showed `0 unread (0 total)`. `fractal radio subs`
now prints an empty table (header only). The NODE.md subscription self-check
is satisfied.

## Inbox arrivals log (UUIDs, sealed — for the independence section)

None — the inbox metadata table is empty. Any later arrival is listed by UUID
without opening its body.

## Seed integrity

`grep -rn '{{' steps/` printed nothing — no unfilled commissioning slots.
