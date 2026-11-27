---
name: theory/g0_cycles/L11660_dyadic_convex_reset_values/_proof
desc: "Exact argument and scope of L11660."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11660_dyadic_convex_reset_values/_proof

***

Let g=gcd_i(X_i-X_0)>0, so g=2^v G with G odd. Necessity follows by
clearing a common power-of-two denominator in the asserted representation.
For sufficiency choose integers b_i of sum zero with sum_i b_i X_i=g;
Bezout's identity for the differences supplies them.

Since y is strictly interior, it has a real convex representation with
every coordinate positive: first give all phases small positive weights,
then use the minimum and maximum to realize the remaining value. Approximate
this vector arbitrarily closely by positive dyadic a_i of sum one. Put

    lambda=(y-sum_i a_i X_i)/g.

The congruence y=X_0 modulo G makes lambda dyadic: both y-X_0 and
sum_i a_i(X_i-X_0) are G times dyadic rationals, and the remaining divisor
is 2^v. The corrected weights a_i+lambda*b_i have sum one and give y.
A sufficiently close approximation makes lambda small and leaves every
weight positive. This proves the exact criterion.

If such arbitrary representation changes are permitted after each literal
odd Collatz step, their value graph is precisely that map restricted to
the interior odd integers in the indicated congruence class. Representation
freedom by itself supplies no cycle or recurrence assertion. The
[[research/g0_cycles/nonaffine_words/resonance_block_descent/selection_tests|complete interior graph controls]]
are acyclic for the retained native, minus and multiplier-five examples.
A restricted reset grammar could have additional content; its ordinary
source coverage remains an additional input.
