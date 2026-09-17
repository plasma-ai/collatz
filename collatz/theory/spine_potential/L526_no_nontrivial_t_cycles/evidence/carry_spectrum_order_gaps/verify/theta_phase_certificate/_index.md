---
name: theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/theta_phase_certificate
desc: |
  Subject 3's adopted keeper leg and its rerun page: the disjoint exact
  leg that generates the 57 residues geometrically, enumerates all
  32,509 unordered triples directly, and exhibits the dual-expansion
  sign witness t = 2147977. Three planted controls must each flip it.
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/theta_phase_certificate

[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/_index|..]]

[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/theta_phase_certificate/RERUN|RERUN]]: Exact rerun and planted-control commands for verify_theta_phase_certificate.py, the disjoint leg that exhibits the dual-expansion sign witness t = 2147977.

[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/theta_phase_certificate/verify_theta_phase_certificate.py|verify_theta_phase_certificate.py]]: ...

***

The only executable check of the dual-expansion sign refutation: under the
lead page's own conventions the exact expansion forces `e(+kt/P)`, and at
`t = 2147977` the defined left side has `Q(t) >= 1` while the filed RHS is
`Q(-t) < 1`. `verify_theta_phase_certificate.py` imports no author code and ends
`LOT3_REFUTED_AS_STATED`; the controls `widen-window`,
`repair-dual-sign` and `unsafe-decimal` must each print
`CONTROL_FLIPPED` and exit 1.
