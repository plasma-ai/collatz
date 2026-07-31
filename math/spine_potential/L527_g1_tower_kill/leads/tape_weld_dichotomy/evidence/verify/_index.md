---
name: spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/verify
desc: |
  Preserved disjoint verifier legs and candidate records for two pinned
  surfaces: refuted-as-stated on the original frozen package, and
  refutation-failed on the repaired package at pin 078a0492 (Wave 5).
tags: []
sources: []
created: 2026-07-31T06:06:58Z
updated: 2026-07-31T15:08:54Z
---

# spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/verify

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/verify/README|README]]: Two candidate verdicts on two pinned surfaces: refuted-as-stated on the
original frozen package (inventory, exact rerun, failing inputs), and
refutation-failed on the repaired package at pin 078a0492 (Wave 5).

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/verify/lot_a_disjoint.py|lot_a_disjoint.py]]:
The preserved exact-arithmetic verifier leg.

[[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/verify/wave5_lot_b_disjoint.py|wave5_lot_b_disjoint.py]]: Preserved Wave 5 WELDMIN verifier at frozen pin `078a0492`; candidate verdict **refutation-failed**.

***

Two candidate independent verdicts stand here, on two DIFFERENT pinned
surfaces: **refuted-as-stated** on the original frozen package (the
`lot_a_disjoint.py` record above), and **refutation-failed** on the repaired
package at pin `078a0492` (the Wave 5 record). Each verdict attaches to the
pinned bytes it graded, never to later edits; both records are tier 0 until
the corpus's grading channel adopts them, and author repairs do not inherit
a verifier's standing.
