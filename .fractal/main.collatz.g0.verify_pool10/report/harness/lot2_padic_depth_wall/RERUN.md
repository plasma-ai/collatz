# Lot 2 disjoint reproduction leg

Run from the worktree root with Python 3.11 or later.  The program is standard
library only; no package installation, network access, floating-point decision,
or author-module import occurs.

```sh
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot2_padic_depth_wall/verify_lot2.py
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot2_padic_depth_wall/verify_lot2.py --control=unsafe-deficit
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot2_padic_depth_wall/verify_lot2.py --control=bad-lift-unit
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot2_padic_depth_wall/verify_lot2.py --control=over-cover
python3 .fractal/main.collatz.g0.verify_pool10/report/harness/lot2_padic_depth_wall/verify_lot2.py --control=wrong-pinning-depth
```

The normal run exits 0 only after independently reproducing the exact
Theorem 5(iii) refutation witness and all surviving cross-checks.  Its terminal
line is:

```text
LOT2_REFUTATION_VERIFIED theorem=5(iii) corrected_window_pinning_depth=46
```

Each control must exit 1 through a comparison used by the normal path and print
`CONTROL_DETECTED <name>`.  Exit 2 means a planted control escaped and is a
harness failure.  The controls respectively make the deficit endpoint unsafe,
corrupt a load-bearing 3-adic lift unit, extend the covering assertion to the
known non-covering `(a,k,M)=(8,5,13)` case, and restore the pinned page's false
least-depth value 47.

Disjointness: the author engines use a bitmask/LSB walk, a memoized top-position
recursion, a rank-aware DP, and twisted-peel implementations.  This leg instead
uses literal increasing tuples, direct closed-form residue synthesis followed
by actual shortcut-orbit simulation, exhaustive boundary images, and exact
integer/Fraction cross-products.  The decisive refutation is an interval-width
calculation absent from every author engine: `T0 > 3^46`, `XSTAR < 2*3^46`, so
`x = 3^46 + (x mod 3^46)` throughout the corner window.
