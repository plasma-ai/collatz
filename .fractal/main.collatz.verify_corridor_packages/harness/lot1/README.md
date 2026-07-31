# Lot 1 disjoint verifier

Exact stdlib-only reproduction of `w_FE`; it imports no pinned evidence code.
The author finds each greedy cell count by stepping upward and computes pd with
a reverse suffix maximum.  This leg finds the count by monotone binary search
and recomputes each pd verdict by a fresh forward scan over the whole remaining
score array.  Those routes do not share the loop-boundary or suffix-state bug
classes.

Baseline rerun from the repository root:

```sh
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python .fractal/main.collatz.verify_corridor_packages/harness/lot1/verify_lot1.py
```

Would-fail input (deliberately take one cell beyond the greedy maximum):

```sh
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python .fractal/main.collatz.verify_corridor_packages/harness/lot1/verify_lot1.py --m-shift=1
```

The second command must exit nonzero at `boundary-band`; if it exits zero, this
leg is decorative and cannot carry a verdict.  Deterministic hostile-interface
choices use seed `5271061`; all mathematical verdicts use exact integers or
`fractions.Fraction`.
