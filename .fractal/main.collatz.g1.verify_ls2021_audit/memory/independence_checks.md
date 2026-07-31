---
name: independence_checks
desc: PREPARE blind-integrity checks per iteration — command outputs, never recollection.
tags: []
sources: []
created: 2026-07-31T12:36:33Z
updated: 2026-07-31T12:36:33Z
---

# independence_checks

Blind-integrity record for the verify_ls2021_audit steward. Each iteration's
PREPARE re-runs the four checks and appends its block; the merge-base hash
recorded at 102.1 is the invariant every later iteration compares against.

## Reference merge-base (recorded 102.1, first iteration)

`git merge-base HEAD main.collatz.g1` → `942c71ba0bba76c8b8c66156763e52cb53ced318`

## Iteration 102.1

1. **Committed-clean / no merge**: `git status` → only untracked
   `.fractal/main.collatz.g1.verify_ls2021_audit/` (this node's own seed,
   present since commissioning — the initial commissioned state, not
   iteration residue; to be committed with the node's work). No
   `MERGE_HEAD`, no conflict markers.
   `git log --merges main.collatz.g1..HEAD` → printed nothing.
2. **Base unmoved**: `git merge-base HEAD main.collatz.g1` →
   `942c71ba0bba76c8b8c66156763e52cb53ced318` (recorded above as reference).
3. **Seed pin intact**: `git cat-file -e 942c71ba0bba76c8b8c66156763e52cb53ced318`
   → exit 0; `git archive 942c71ba0bba76c8b8c66156763e52cb53ced318 | tar -tf -`
   → lists tree contents (first entries `.fractal/`, ...). Artifact readable
   from committed bytes.
4. **Subscription table**: found two auto-wired subs (ids 337, 338 →
   `main.collatz.g1` outbox/public, created 2026-07-31T12:36:34Z with the
   node). Inbox showed `0 unread (0 total)` and the feed was never read —
   nothing consumed through them. Both removed via
   `fractal radio unsub --node=main.collatz.g1 --channel=<public|outbox>`;
   `fractal radio subs` → empty table.

**Inbox seal**: inbox listed (metadata only): 0 messages total — no arrivals
to log, no KILL/STOP. Seal intact; nothing opened.
