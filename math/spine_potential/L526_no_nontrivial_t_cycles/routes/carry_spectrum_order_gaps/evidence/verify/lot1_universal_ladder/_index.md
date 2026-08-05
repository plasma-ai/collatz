---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/verify/lot1_universal_ladder
desc: |
  Lot 1's adopted keeper leg and its rerun page: the disjoint
  bit-mask/Horner reproduction of the universal-prefix ladder over 105
  cells with exact corner margins on all eight rungs. A normal run is a
  refutation attempt; its failure is the lot's refutation-failed
  result. Three planted controls must each be detected.
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-08-05T05:53:27Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/verify/lot1_universal_ladder

[[spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/verify/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/verify/lot1_universal_ladder/RERUN|RERUN]]: Exact rerun and planted-control commands for verify_lot1.py, the disjoint leg whose refutation-failed result is the universal-prefix ladder candidate's independent survival record.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/verify/lot1_universal_ladder/verify_lot1.py|verify_lot1.py]]: ...

***

The independent leg behind the anchor lot's survived-whole result, kept
runnable at the claim's verification home. `verify_lot1.py` shares neither
enumeration direction nor arithmetic implementation with the author engine;
`RERUN.md` carries the exact commands and the three planted controls
(`closed-cap`, `wrong-anchor`, `wrong-rung`), each of which must print
`LOT1_CONTROL_DETECTED` and exit 1.
