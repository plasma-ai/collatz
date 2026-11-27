---
name: theory/models_computation/L7718_positive_product_tuple_obstruction/_proof
title: "Proof: Finite positive-product min-plus tuples cannot pay all unit edges"
desc: "Full author argument and its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Proof: Finite positive-product min-plus tuples cannot pay all unit edges

***

Use [[theory/models_computation/L7716_joint_radix_windows/_index|L7716]] through its
[[theory/models_computation/L7716_joint_radix_windows/derivation/concentration|min-plus concentration estimate]],
[[theory/models_computation/L7716_joint_radix_windows/derivation/periodic_tails|periodic-tail rates]], and
[[theory/models_computation/L7716_joint_radix_windows/derivation/literal_blocks|literal-block construction]].
Let theta=log_3 2. The low-prefix length r is fixed, with r=1 sufficient
when all machines read most significant first. The head means use their
actual widths H=L-theta K_i+O(1), preserving their linear corrections.
Every finite min-plus transition, initial and final cost is a natural number;
infinity means no path. A terminal override at one is permitted.

Proof. For each coordinate let alpha_a=mu_a+beta_a log_2 3. It is
nonnegative. If alpha_a=0, mu_a=beta_a=0. The min-plus concentration derivation bounds H_a
globally, and the literal-block construction fixes all the valuation depths at the measured
endpoints. Thus that entire coordinate takes values in one finite set at
all of these endpoints, uniformly in the long block lengths. Let B be the
number of possible tuples of the zero-alpha coordinates; take B=1 if
there are none.

Use M=B measured macroblocks. Choose j_i=R^(i-1) s0 with R a sufficiently
large fixed integer, and choose all h_i from the finite set of the literal-block construction,
with h_min large enough that, for every positive-alpha coordinate,

```text
rho_(a,h)-theta mu_a+beta_a(log_2 3-1) > delta_a > 0.
```

This is possible because the left side tends to
(1-theta)alpha_a. The minimum positive delta_a is fixed before s0 grows.
The whole word has K=O(s0), since M and R are fixed.

At the source of B_i, the already prescribed ternary tail has length
J_(i-1)+r. Its cost is at most C_a(J_(i-1)+r). At the target, the newest
j_i digits contribute at least rho_(a,h_i)j_i-O(1); every older part has
nonnegative free cost. The head estimate in the min-plus concentration derivation, the change

```text
bitlen(n_i)-bitlen(n_(i-1))
   =(o+j_i)log_2 3-(o+1+j_i+h_i)+O(1),
```

and bounded endpoint budget corrections give

```text
F_a(n_i)-F_a(n_(i-1))
   >= delta_a j_i-C'_a(J_(i-1)+r)-O(1)+o_P(s0).
```

Choose R so the positive first term dominates the preceding tail for all
positive-alpha coordinates and all i. The union bound over finitely many
heads and coordinates supplies a *single positive integer* for which every
positive-alpha coordinate increases on every measured macroblock.

Strict lexicographic payment on each native edge implies strict payment
on every macroblock. Since all positive-alpha coordinates increase, the
first changing coordinate on any strictly decreasing macroblock must be a
zero-alpha coordinate. Hence the subtuple consisting of zero-alpha
coordinates strictly decreases on each of the B macroblocks. It has only
B possible values but has B+1 measured endpoints. This is impossible.

There is no assumption that an earlier coordinate is identically constant,
no restriction to an internal zero-weight loop, and no conditioning on
earlier zero drops. Its finite set of possible endpoint values is spent
directly. This proves the finite-tuple exclusion under the stated boundary hypotheses.

A finite minimum of positive-product components with finite boundaries is
also covered: its generic rate is the minimum of their rates, zero rate
supplies a bounded component, and the preceding upper/lower head estimates
hold for a finite minimum. More explicitly, components with a larger head
rate lose by a fixed positive multiple of L, while all prescribed tail
costs are O(s0) and L/s0 tends to infinity. Only minimum-rate components
can attain the minimum on the selected high-probability set. The same
tail estimate applies to each of those finitely many components, and a
union bound makes it simultaneous. A component with missing boundary paths does
not meet that extension merely because a separate fallback makes its
minimum total.

## Verification record

Author-recorded argument, tier 0. The full argument on this page has been
checked by its author, with exact finite controls in the linked evidence.
There is no independent examination, Lean proof, or external mathematical
premise. The finite checks do not prove the limiting estimates or the
universal exclusion. The Collatz conjecture remains open.
