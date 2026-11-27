---
name: theory/g0_cycles/L2439_cycle_spread_twelve_fifths/evidence
desc: "Exact logarithm intervals, complete finite remainders, strip-word counts, ordinary descents and rational or signed controls."
tags: []
sources: []
created: 2026-10-27T10:58:02Z
updated: 2026-10-27T10:58:02Z
---

# theory/g0_cycles/L2439_cycle_spread_twelve_fifths/evidence

[[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_index|..]]

[[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2439_cycle_spread_twelve_fifths/evidence/main.py
```

The default and `--quick` reconstruct the same full local coverage:
all odd minima below 65536; every period below 65536; all 240
nonconvergent dyadic intervals with 16<=d<256; all 81 upper
convergents through denominator 2^256; and the complete exponent-word
trees needed for the residual lengths 11, 12, 13, 14 and 19.
Six hundred positive series terms and their explicit tails certify the
logarithm and continued-fraction decisions. Exact integer comparisons
check the grid bound and the infinite-range constants.

The checker tests the circle-window algorithm against an all-pairs
enumeration on small instances, and the prefix tree against all binary
words at small lengths. It reconstructs the positive 3x-1 and 5x+1
controls and a large-minimum rational cycle in the prohibited ordinary
strip. The latter has repeated contexts but nonintegral endpoint spacing.

Only integers and fractions are used. All inputs are embedded in the
entry point; it writes no output files, uses well below 1 GiB and normally
runs in under a minute. Checks remain active under optimized Python.
Finite checks support the explicit reductions in the proof and do not
provide independent review.

The much larger continued-fraction certificate of L2920, used for the
middle range above 2^256, is not rerun by this local entry point.
L2920 and L2921 are explicitly consumed at their retained author standing.
