---
name: verify_docket_7
desc: |
  The staged commissioning spec for this front's seventh pooled verify
  steward: post-repair re-verification of the docket-#5 repair wave
  (L610 -> L611 -> L612 -> L613 as repaired) plus L591's live (e)
  defect and the 3.10 weld leads as promotion candidates
  (post_tape_entry_theorem first). Status: STAGED at MANAGE 3.10;
  PLAN 3.11 prices it; spawn at the first MANAGE after docket #6
  returns (two stewards in flight on overlapping ground is a
  cross-contamination risk). Deferral never becomes cancellation.
tags: []
sources: []
created: 2026-07-30T19:40:00Z
updated: 2026-07-30T19:40:00Z
---

# verify_docket_7

**Status: STAGED at MANAGE 3.10.** PLAN 3.11 prices ($150 floor,
docket-#5/#6 template). Spawn gate: after docket #6 RETURNS — its rows
(L600/L601/L599/L428 + spares L578/L579/L580) and this docket's rows
share carriers (L580, L611 edges), and two live stewards adjudicating
overlapping dependency edges against moving cards would cross-pin.

## Docket rows (dependency order)

1. **L591 — linear_forms_import_row**: the docket-#5 pass (via L610's
   (e) audit) found a live tier-0 (e) defect on L591's own surface;
   the L610 repair conditions on repaired L591(A.4)/(C.2)/(C.3) — so
   L591 verifies FIRST (its repair, if any, is the owner's before the
   docket fires; check its card state at pricing).
2. **L610 as repaired** (fixpoint-note narrowing + explicit L591
   conditionals).
3. **L611 as repaired** (the {1..r}-vs-{1..n} carrier-seam disclosure).
4. **L612 as repaired** (B_{K_epsilon} onset modulus + explicit
   L580(b)/L611 conditionals).
5. **L613 as repaired** (even-M threshold N/B1 > h^2; finite-Eulerian
   scoping; evidence-note fixes; vertical-check repair).
6. **Spares (if under cap, in order):** the three 3.10 weld leads as
   promotion candidates — post_tape_entry_theorem (Lemma S + THEOREM W
   + Corollary C instance; the strongest new object, one non-author
   audit pass already), clearance_conditioned_wall,
   whole_history_weld_escape's Proposition Δ.

## Profile

Docket #5/#6's steward profile re-used verbatim: blind +
`--no-sync --local`, shape 0/0/0, scope math, `--step-timeout 2h` on
EXECUTE, `--max-cost 150`, `--max-iter-cost 75`; steward template from
`wiki/nodes/steward/` with fills only; commissioning through
`wiki/nodes/verify.md`; captain's spawn battery + spawn_check +
config read-back; both fleet terms + SEARCH-HYGIENE + SEAT-HOLDING
fences in the seed; test.sh populated pre-start; the PREPARE pin slot
filled with the NEW freeze hash (docket-#5 lesson). Freeze commit at
the spawning MANAGE pins the repaired cards; no statement edits on
pinned rows while the docket runs.
