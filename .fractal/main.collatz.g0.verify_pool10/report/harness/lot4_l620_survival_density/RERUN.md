# Lot 4 disjoint keeper

From the repository root, run the normal exact-arithmetic leg:

```sh
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot4_l620_survival_density/verify_lot4.py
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
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot4_l620_survival_density/verify_lot4.py --control repair-threshold
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot4_l620_survival_density/verify_lot4.py --control include-tail
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot4_l620_survival_density/verify_lot4.py --control safe-width
```

An ineffective mutation exits 2 as `CONTROL_UNDETECTED`.  All verdict gates
are explicit conditionals; the normal leg and controls behave identically
under `python3 -O`.
