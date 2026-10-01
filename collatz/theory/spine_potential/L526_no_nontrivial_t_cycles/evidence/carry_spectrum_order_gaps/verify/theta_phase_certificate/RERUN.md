---
name: theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/theta_phase_certificate/RERUN
title: Subject 3 rerun — theta phase certificate
desc: Exact rerun and planted-control commands for verify_theta_phase_certificate.py, the disjoint leg that exhibits the dual-expansion sign witness t = 2147977.
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-09-05T00:54:50Z
---

# Subject 3 rerun — theta phase certificate

***

Path repair on adoption: the invocations below name the copy committed at
this claim's verification home; the reviewer filed them against its own node
estate. Nothing else in this page changed, and the programs are byte-identical
to the filed legs.

From the repository root, run the normal exact-arithmetic leg:

```sh
python3 collatz/theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/theta_phase_certificate/verify_theta_phase_certificate.py
```

It must exit 0 and end with `LOT3_REFUTED_AS_STATED`.  The keeper imports no
author code: it generates the 57 residues from the geometric presentation,
enumerates all 32,509 unordered triples directly, and records the frozen
display's phase sign beside the hand-derived one (the sign derivation is
prose in the report; the keeper computes the numeric witness facts).  The
frozen author instead builds the standard word, uses 1,653 prefix/bisect
queries, and constructs the admissible census by dynamic programming.

Each planted control below mutates a quantity used by that same terminal
verdict path and must exit 1 with `CONTROL_FLIPPED`:

```sh
python3 collatz/theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/theta_phase_certificate/verify_theta_phase_certificate.py --control widen-window
python3 collatz/theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/theta_phase_certificate/verify_theta_phase_certificate.py --control repair-dual-sign
python3 collatz/theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/theta_phase_certificate/verify_theta_phase_certificate.py --control unsafe-decimal
```

An ineffective mutation exits 2 as `CONTROL_UNDETECTED`.  All verdict gates
are explicit conditionals; the normal leg and controls behave identically
under `python3 -O`.
