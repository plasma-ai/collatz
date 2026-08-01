---
name: isolation
desc: Isolation-blind record — the four PREPARE checks, read from command output
tags: []
sources: []
created: 2026-07-31T19:02:22Z
updated: 2026-07-31T19:02:22Z
---

# isolation

The blind's standing record. Every check below was read from command output,
never recollection. Re-run each PREPARE and compare literal hashes.

## The four checks (all pass)

1. **Committed-clean / no merge.** `git status`: nothing to commit, working
   tree clean (the node's seed/home under `.fractal/` is tracked by this
   branch's own iteration commits — expected). No `MERGE_HEAD`
   (`test -f .git/MERGE_HEAD` → absent). No merge commits:
   `git log --merges main.collatz.g1..HEAD` prints nothing.
2. **Merge-base (the invariant hash).**
   `git merge-base HEAD main.collatz.g1` →
   `21a3ffc55c635152807a250fe426dfdf131ce3bf`.
   Recorded first iteration; every later PREPARE re-runs and compares the
   literal hash. A moved base = upstream integrated = drift (subject to the
   commissioner's pre-adjudication term in NODE.md: outward integration of
   this node's own commits, established by own probes, is PROCEED).
3. **Pin resolves.**
   `git cat-file -e 954d33f7f03e144c53c212891828b36ecd614985` → exit 0.
   Artifact extracted from committed bytes via
   `git archive 954d33f7f03e144c53c212891828b36ecd614985 <docket paths> | tar -x`
   into `$NODE_DIR/tmp/pin/` (79 files: L602/L603 cards + evidence, all six
   L527 lead dirs incl. the rows-1-2 fidelity source `theta_reach_boundary`,
   and `math/lemmas.md` at the pin; the count grows as later rows' paths are
   extracted from the same pin). Never read from any working tree.
4. **Subscription table EMPTY.** `fractal radio subs` initially showed two
   auto-wired subscriptions (sub_id 365 outbox, 366 public, both to
   `main.collatz.g1`); both removed via `fractal radio unsub` before any feed
   read — no messages consumed through them (inbox 0 total, feed never
   listed). Table now prints header-only (empty).

## Inbox seal

Inbox at first PREPARE: 0 unread, 0 total — no arrival UUIDs to log yet.
Seal held: no reads, no replies; sole exception KILL/STOP from
`main.collatz.g1`. Arrivals are logged by UUID here and in the report's
independence section, unopened.

## Seed defect record (parked, radioed)

`steps/02-EXECUTE.md` work statement enumerates docket #9's rows (L600
UNLOCK, LIFT_BIT_LAW_OF_RECORD, SURPLUS_DEMAND_LAW, GROWING-GAP THETA KILL
R1/R2 + RAMP PART A, BAND_RETURN_SEED_FLOORS) — stale text; NODE.md's
operative docket, mandated report skeleton, and exact-claim-statements
section fix this node's five rows: L602CARD, L603CARD, FREEZONE, CARRYSTRIP,
WELDLOT. The spares paragraph in 02-EXECUTE (sub_kappa quantifier audit,
M-plus/N promotion lot, undercut_clearance_dictionary transcription lot,
L614 surface re-check) IS current — NODE.md points to 02-EXECUTE for the
spares by name. NODE.md also carries a doubled docket intro (a dangling
first block with no rows). Resolution adopted: NODE.md's operative docket
governs; every PLAN brief names its row explicitly and instructs the
detached EXECUTE session to disregard 02-EXECUTE's stale row enumeration.
Radioed to the commissioning parent at PREPARE (send only; seal intact).
The `{{`-slot grep itself is clean (no unfilled slots).
