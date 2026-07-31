# Lot 2 independent harness

Run from the repository worktree root:

```sh
/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot2/independent_period15_boundary.py
```

Only exact Python standard-library integers are used; no float enters a
comparison. The leg independently checks the period-15--32 pattern and class
columns by recursive subtraction of repeated roots. It then reproduces the
entire period-15 three-branch row (including all 250 exact pairs and 4,176
candidate orbits) from brute enumeration of all `2^15` masks.

**Structural disjointness.** The pinned `t7_main.py` generates necklaces from
depth-2 combinations and walks the first-coordinate HNF box. This leg brute
forces masks, uses period subtraction for the table, eliminates the second CRT
coordinate first to obtain a reverse-coordinate transversal, and advances an
orbit by modular multiplication by `B^{-1}` before recovering its digit. An
exhaustive auxiliary audit compares that reverse transversal with literal orbit
partitions on thousands of small artificial product groups. These routes do not
share the author's necklace generator or HNF-box direction.

The leg fails on a falsified table input:

```sh
/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot2/independent_period15_boundary.py --expect-l15-patterns 1934
```

That command must exit nonzero before the boundary walk, so the census is
exit-determining rather than decoration. Pinned-author gate logs, with exact
commands, input SHA-256 values, runtime, printed output, and exit status, are
also preserved in this directory.

Scope is explicit: this verifier reproduces pattern/class accounting through
32 and the complete period-15 decision row. It does **not** independently run
the page's uncommitted heavy decision sweeps for periods 16--32.
