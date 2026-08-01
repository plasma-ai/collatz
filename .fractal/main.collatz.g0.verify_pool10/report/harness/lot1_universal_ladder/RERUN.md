# Lot 1 independent reproduction

Run from the repository root with the system Python 3 interpreter; the script
uses only `int`, `Fraction`, and standard-library modules:

```sh
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot1_universal_ladder/verify_lot1.py
```

Expected terminal lines include `EXHAUSTIVE_PREFIX_OK`,
`CORNER_ARITHMETIC_OK`, and `LOT1_REFUTATION_FAILED`; the process exits 0.
The default finite domain is every cell `1 <= K <= A <= 14`, including the
`K=1,2` and `A=K` edge families omitted by the author's bounded engine.

Each planted negative control changes a load-bearing clause and must print
`LOT1_CONTROL_DETECTED` and exit 1:

```sh
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot1_universal_ladder/verify_lot1.py --control=closed-cap
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot1_universal_ladder/verify_lot1.py --control=wrong-anchor
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot1_universal_ladder/verify_lot1.py --control=wrong-rung
```

- `closed-cap` replaces the universal side's strict inequality by a closed
  boundary and is caught at the first forbidden rung.
- `wrong-anchor` replaces `m_K=3^K-2^K` by `3^K` on the independently built
  cell side and is caught as the exact normalized shift by 8.
- `wrong-rung` replaces the rung entry `h-4` by `h-3` and is caught by the
  formal `D_0` coefficient identity before any inequality is accepted.

The author's program enumerates combinations in both word and constrained
sequence coordinates and checks their equality.  This leg instead enumerates
the cell by bit masks with Horner carry evaluation, constructs the universal
side by recursive integer partitions bounded only by exact value comparisons,
and checks the corner rungs by a formal two-monomial calculation.  The two
routes therefore do not share an enumeration direction or arithmetic
implementation.  No floating-point value participates in any decision.
