---
name: isolation
desc: PREPARE blind-check results, recorded per iteration; the report's Independence section reads from here.
tags: []
sources: []
created: 2026-07-30T08:46:49Z
updated: 2026-07-30T08:46:49Z
---

# isolation

Merge-base recorded on the first iteration; every later iteration re-runs the
command and compares literal hashes.

## Recorded merge-base (iteration 42.1, first)

```
$ git merge-base HEAD main.collatz
c94a7329c1042d84e801c2b19aa64c3d75d83af3
```

HEAD at recording time: `c94a7329c1042d84e801c2b19aa64c3d75d83af3` (branch cut
at the freeze; merge-base = HEAD = mission pin).

## Iteration 42.1 checks (all green)

1. **Committed-clean / no merge**: `git status` shows only the untracked node
   scaffold `.fractal/main.collatz.verify_carry_shelf/` (this node's own,
   pre-first-commit); no tracked-file edits; no `MERGE_HEAD`;
   `git log --merges main.collatz..HEAD` prints nothing.
2. **Base unmoved**: first iteration — recorded above.
3. **Seed pins resolve**: `git cat-file -e ca13c57aa1c3b65100c36ed2eceef9ca7cc44181`
   → resolves; `git cat-file -e c94a7329c1042d84e801c2b19aa64c3d75d83af3` →
   resolves. Artifact extraction from committed bytes verified:
   `git archive c94a7329c1042d84e801c2b19aa64c3d75d83af3 math/spine_potential/L528_g2_prime_top_density_kill/leads/ | tar -t`
   → exit 0, all five lot directories present.
4. **Subscription table**: two auto-wired subscriptions found at node birth
   (`main.collatz` public + outbox, created 2026-07-30T08:46:49Z). Inbox at
   check time: 0 unread, 0 total; no feed read had occurred, so nothing was
   consumed through them. Both unsubscribed
   (`fractal radio unsub --node=main.collatz --channel={public,outbox}`);
   `fractal radio subs` now prints an empty table (header only).

## Iteration 42.2 checks (all green)

1. **Committed-clean / no merge**: `git status` → "nothing to commit, working
   tree clean" (node scaffold now committed on-branch at 0d29c8d5); no
   `MERGE_HEAD`; `git log --merges main.collatz..HEAD` prints nothing
   (exit 0, empty output).
2. **Base unmoved**: `git merge-base HEAD main.collatz` →
   `c94a7329c1042d84e801c2b19aa64c3d75d83af3` — literal match with the
   iteration-42.1 recording above. No drift.
3. **Seed pins resolve**: `git cat-file -e ca13c57a...` → exit 0;
   `git cat-file -e c94a7329...` → exit 0. Artifact extraction re-verified:
   `git archive c94a7329... math/.../L528.../leads/ | tar -t` → exit 0, all
   five docket lot directories present
   (`reset_toll_ceiling`, `even_bank_ledger_cap`,
   `cofinal_clearance_inventory_fence` visible in listing head plus
   `near_critical_sparse_selection_fence`, `aggregate_clearance_is_ledger_visible`).
4. **Subscription table**: `fractal radio subs` → header only (empty). Still
   unsubscribed from everything.

## Inbox log (sealed; metadata only)

Iteration 42.1: `fractal radio messages` → 0 unread (0 total). No arrivals to
log by UUID. No KILL/STOP.

Iteration 42.2: `fractal radio messages` → 0 unread (0 total). No arrivals to
log by UUID. No KILL/STOP. Seal holds.

## Seed anomaly (recorded, non-blocking; radioed to commissioner)

The seed block contains a splice remnant: a paragraph addressing
`main.collatz.verify_seam_chain` (a two-lot docket) immediately before the
binding `main.collatz.verify_carry_shelf` five-lot mission. Separately, the
PREPARE boilerplate pins `ca13c57a...` while the mission's frozen-artifact
section pins `c94a7329...`. Both resolve; `ca13c57a` is an ancestor of
`c94a7329` ("1.6 PREPARE" era) and predates the 1.9 REVIEW filings
(FLOOR-status content) the docket explicitly adjudicates, so the mission pin
`c94a7329c1042d84e801c2b19aa64c3d75d83af3` is the only coherent freeze and
controls all artifact reads. Not an unfilled `{{...}}` slot (seed-integrity
grep printed nothing) and no isolation check failed — proceeding on the
mission pin; anomaly radioed to the commissioning parent at PREPARE time.
