---
name: theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/evidence
desc: |
  Exact checks of eight polynomial tests, the Hermite
  coefficients and 15 joins, and the two determinant
  identities for the uniform bound.
tags: []
sources: []
created: 2026-12-22T23:07:45Z
updated: 2026-12-22T23:10:33Z
---

# theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/evidence

[[theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/_index|..]]

[[theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. The program
uses integer and rational arithmetic. The coefficient lists
and the four special denominators from the
[[theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/_proof|proof]]
are included in the program. It reads no data files.

## Both modes

At $(h,X)=(5,2^{42}),(7,2^{71})$ expand (3) in all eight
rows through the two stated orders. Test each vanishing
coefficient, $A$ and $2B$, the two strict margins using
(4), and the overlaps from (2) through (5) to (9).

Convolve the two inverse powers in (6) at each node.
Check denominator divisibility for every row and the four
exact least common denominators at five. At $h=5,n=10$
check $b_{10}$, both leading coefficients off the zero
node, both absolute sums divided by $X^3$ and the error
comparison for $L_{10}=256$. Check (10) with ratio above
three for $h=5$, degrees 8 and 10 through 20, and above
five for $h=7$, degrees 10 through 12. At both cuts test
the strict growth inequality used for the degree induction.

## Full mode

For $h=0,\ldots,21$ check the fourth-order formulas,
including the polynomial margin, and both determinants in
(11) by elimination. Check the sextic separately at five
and seven. The degree bounds in the proof make the 22
evaluations conclusive for these polynomial identities.

The checks cover finite algebra and inequalities. The
field reduction, the analytic error bounds, induction in
degree and the existence of one constant for all $h$
require the proof. The program does not search for pairs
of starts or compute the uniform constant.
