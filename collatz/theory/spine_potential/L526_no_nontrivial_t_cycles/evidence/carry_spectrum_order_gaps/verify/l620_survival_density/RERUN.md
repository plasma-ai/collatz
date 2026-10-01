---
name: theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/l620_survival_density/RERUN
title: Subject 4 rerun — L620 survival-density law
desc: Exact rerun and planted-control commands for verify_l620_survival_density.py, the disjoint leg that exhibits the depth-one alpha>1 survivor cylinder and the unsafe filed width annotation.
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-09-05T00:54:50Z
---

# Subject 4 rerun — L620 survival-density law

***

Path repair on adoption: the invocations below name the copy committed at
this claim's verification home; the reviewer filed them against its own node
estate. Nothing else in this page changed, and the programs are byte-identical
to the filed legs.

From the repository root, run the normal exact-arithmetic leg:

```sh
python3 collatz/theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/l620_survival_density/verify_l620_survival_density.py
```

It must exit 0 and end with `LOT4_REFUTED_AS_STATED`.  The keeper imports no
author code.  The frozen engines enumerate 37 small-cell instances and use
bit-shift admissibility caps; this leg instead constructs a symbolic
depth-one corner cylinder, enumerates the depth-one cutoff directly from the
defining rational inequality, and compares every bracket endpoint as an exact
`Fraction`.

Each planted control below changes a load-bearing input to that same terminal
verdict path and must exit 1 with `CONTROL_FLIPPED`:

```sh
python3 collatz/theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/l620_survival_density/verify_l620_survival_density.py --control repair-threshold
python3 collatz/theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/l620_survival_density/verify_l620_survival_density.py --control include-tail
python3 collatz/theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/l620_survival_density/verify_l620_survival_density.py --control safe-width
```

An ineffective mutation exits 2 as `CONTROL_UNDETECTED`.  All verdict gates
are explicit conditionals; the normal leg and controls behave identically
under `python3 -O`.
