# Lot 4 disjoint verifier

Exact stdlib-only rebuild of the DIV* density law's sharpness, the covering
bound, the printed constants, and THEOREM D's admissibility sweep and table;
it imports no pinned evidence code.  R1's sharpness on `w_FE` is decided by
exact integer power comparisons at every position (no float density and no
burn-in), the covering bound is re-proved as a two-step exact `Fraction`
chain on an own grid, admissibility `rho < rho*` is reduced to the exact
integer comparison `3^(3c+2l) < 2^(5l)` and cross-checked at 50 digits, and
the least-admissible-depth column is re-derived from the displayed
inequality.

Baseline rerun from the repository root:

```sh
python3 .fractal/main.collatz.verify_corridor_packages/harness/lot4/verify_lot4.py
```

Would-fail input (one-bit shift of the exact admissibility criterion):

```sh
python3 .fractal/main.collatz.verify_corridor_packages/harness/lot4/verify_lot4.py --criterion-shift=1
```

The second command must exit nonzero at `('criterion-mismatch', 5, 2, ...)`
— the near-miss pair the shift flips; if it exits zero, this leg is
decorative and cannot carry a verdict.  Own words use seed `44527106`; all
structural verdicts use exact integers or `fractions.Fraction`, constants
60-digit `Decimal`.
