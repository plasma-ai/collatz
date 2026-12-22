---
name: theory/g2_divergence/L14020_middle_minimum/evidence
desc: |
  Check the finite cut, word counts and the periodic
  coefficients by exact arithmetic.
tags: []
sources: []
created: 2026-12-16T17:10:09Z
updated: 2026-12-16T17:24:22Z
---

# theory/g2_divergence/L14020_middle_minimum/evidence

[[theory/g2_divergence/L14020_middle_minimum/_index|..]]

[[theory/g2_divergence/L14020_middle_minimum/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14020_middle_minimum/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14020_middle_minimum/evidence/main.py --quick
~~~

The checks use exact integers and take a few seconds.
The full run compares direct iteration with the cut of
[[theory/g2_divergence/L14020_middle_minimum/_proof|the proof, (5)]]
through $N=10$, keeping every pair of start and middle site.
The denominator of the tilt is 128 and the extra choices
2, 3 and 4 exercise the finite cut with larger caps.
The finite argument for (5) works with $q$ in place of
128 and cap $\lfloor2^{N/q}\rfloor$. The limiting inputs
are used only at 128.

A count by prefixes checks the coefficient identity from
the logarithmic derivative of $F_+(t,t)$ through degree 96.
The full run compares one complete period of high starts
at each length through $N=8$ with the product of the two
word counts. For $N$ through 6 it checks the period mean
and compares $2^N a_N(y)$ with the sum of $3^k$ over actual
admitted inverse paths at every site of a high period.
Both high periods start at $2^{6N}$. For $N$ through 6
it also compares the coefficients with the multiplier
test on every site from 1 through $6^N$. Quick mode uses
limits 6, 24, 5 and 4 respectively. The finite comparisons
do not establish the limiting law or bound the limiting
mass above one.
