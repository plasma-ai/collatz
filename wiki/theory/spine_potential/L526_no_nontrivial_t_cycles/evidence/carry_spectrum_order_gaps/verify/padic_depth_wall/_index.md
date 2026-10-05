---
name: theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/padic_depth_wall
desc: |
  Subject 2's adopted keeper leg and its rerun page: the disjoint
  re-derivation of the depth wall's Theorems 1-7 that proves the
  Theorem 5(iii) refutation witness — the endpoint pinning
  3^46 < t_0 < X* < 2*3^46, so the least pinning depth is 46, not 47 —
  and prints the odd depth-45 witness pair. Four planted controls,
  detected under python3 and python3 -O alike.
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/padic_depth_wall

[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/_index|..]]

[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/padic_depth_wall/RERUN|RERUN]]: Exact rerun and planted-control commands for verify_padic_depth_wall.py, the disjoint leg that reproduces the Theorem 5(iii) refutation witness (least pinning depth 46, not 47).

[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/padic_depth_wall/verify_padic_depth_wall.py|verify_padic_depth_wall.py]]: ...

***

The executable leg behind the depth wall's narrow refuted-as-stated verdict,
and the source of the odd depth-45 witness pair the wall's page cites.
`verify_padic_depth_wall.py` imports no author module: literal increasing tuples,
closed-form residue synthesis followed by actual shortcut-orbit simulation,
and exact integer/`Fraction` cross-products replace the author engines'
bitmask walk, memoized recursion, rank-aware DP and twisted peels.
