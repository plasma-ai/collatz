# Lot 3 disjoint keeper

From the repository root, run the normal exact-arithmetic leg:

```sh
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot3_theta_phase_certificate/verify_lot3.py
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
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot3_theta_phase_certificate/verify_lot3.py --control widen-window
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot3_theta_phase_certificate/verify_lot3.py --control repair-dual-sign
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot3_theta_phase_certificate/verify_lot3.py --control unsafe-decimal
```

An ineffective mutation exits 2 as `CONTROL_UNDETECTED`.  All verdict gates
are explicit conditionals; the normal leg and controls behave identically
under `python3 -O`.
