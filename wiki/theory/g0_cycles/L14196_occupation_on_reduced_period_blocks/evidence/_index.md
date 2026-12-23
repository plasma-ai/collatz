---
name: theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/evidence
desc: |
  Integer polynomial coefficients and rational logarithm bounds
  for the two moment orders and all six occupation thresholds.
tags: []
sources: []
created: 2026-12-22T21:35:02Z
updated: 2026-12-22T21:37:26Z
---

# theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/evidence

[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_index|..]]

[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/evidence/main.py --quick
~~~

Both modes run the same checks in about a second or less with
Python integers, fractions and the repository checker. The
inputs are the six rows of
[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_index|L14196]]
and the proposed constants in
[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_proof|Sections 5 and 7 of the proof]].

For $h=6,10$ the program multiplies out $(10^{12}W)^{2h-1}$,
extracts the four coefficients indexed by $7h-x$ for
$x=0,3,4,7$ and computes the central coefficient of the next
power. It checks the two floors of $10^{16}p$ and the strict
bounds on $-\log_2 p$ for single bits and pairs. All logarithms
use the twenty-term enclosure in Section 7.

For each threshold the program checks the inequalities for the
eligible arc, the limiting high fraction and all three exponent
bounds $B_j<U_j$. It tests the three comparisons in Section 6
on the stated upper bounds. It also checks the slack in (3)
and the exponent for the first high visits in the first row.

The estimate has no numerical period cutoff and no cycle is tested.
The computation checks finite constants only. It does not check
the logarithmic linear form, the decoupling or moment estimates,
the counting argument or the passage to the limit.
