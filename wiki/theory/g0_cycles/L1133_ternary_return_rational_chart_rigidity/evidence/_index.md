---
name: theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/evidence
desc: >-
  Exact checks of the complete ternary return, all four rational chart
  pairs and their clocks, the affine candidate equations, and integer,
  rational and negative cycle controls.
tags: []
sources: []
created: 2026-10-24T15:48:21Z
updated: 2026-10-24T15:48:21Z
---

# theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/evidence

[[theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/_index|..]]

[[theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/evidence/main.py
```

The default run checks every integer $0\leq y\leq4095$, all four
chart pairs, first-return minimality and the actual simulation clocks.
It also enumerates all affine candidates under the proved cross-row
constraints: the two odd counts sum to one and the two lengths sum to
three. All six residue rows are checked for each surviving candidate.
This finite algebra check supplements the pole and degree argument;
sampling does not establish the classification of arbitrary rational
functions or of arbitrary finite clock bounds.

The control inputs are literal data in the program: the rational cycles
with denominator five starting at $19/5$ and $23/5$; the length-$73$
word from
[[theory/g0_cycles/L1105_far_cycle_spacing_counterexample/_index|the far-spacing control]];
the positive $3x-1$ cycles through $5$ and $17$; the positive $5x+1$
cycles through $13$ and $17$; and negative $3x+1$ return states.
The length-$73$ word is independently reconstructed into its rational
cycle before checking its return. No conclusion or saved output of that
other claim is used as a premise.

The program uses exact integers and fractions and the shared checker.
It has no reduced-coverage mode, writes no files and normally takes
seconds or less. All checks remain active under `python -O`. The printed
summary is diagnostic output, not an input to later verification. The
universal theorem relies on the written proof and is author-recorded.
