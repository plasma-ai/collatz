---
name: theory/g2_divergence/L4882_actual_return_center_correction/evidence
title: "Actual signed centers and complete quiet-window evidence"
desc: "Actual signed centers and complete quiet-window evidence, its exact domain and finite limitations."
tags: []
sources: []
created: 2026-10-28T01:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Actual signed centers and complete quiet-window evidence

[[theory/g2_divergence/L4882_actual_return_center_correction/_index|..]]

[[theory/g2_divergence/L4882_actual_return_center_correction/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4882_actual_return_center_correction/evidence/main.py`.
Full and quick modes use the same finite domain. The checks use exact
integers and rational fractions, tools.Checker, and explicit exceptions
that remain active under python -O. They need no optional dependency
or private input and write no cached success artifact.

For each c=0,...,4095 the checker constructs a positive local pair
X,Y with X+1-3(Y+1)=c and the fixed input residue for A. It then directly
iterates both ordinary integers for twelve clocks, checking the output
guard, the 495 equal-weight returns and distinct centers, and both extrema.
These local pairs serve the residue enumeration only; they are not claimed
to descend from a common half-source original.

The separate exact originals 4680482815 and the 276-bit original in the
claim are literal constants in util/checks.py. Both are replayed from n and
(n-1)/2 through every specified cut. The entire displayed input floors,
different actual output words, changing centers and residual valuation one
are checked. The large original is iterated completely to its first one
at clock 1558. Backward recursion from the known 1,2 cycle checks D=1
at input clocks 251,263,275. Cap exhaustion is a failure. No search is run,
and no finite window is labeled divergent or an infinite source selector.

`util/README.md` describes the files in `util/`.
