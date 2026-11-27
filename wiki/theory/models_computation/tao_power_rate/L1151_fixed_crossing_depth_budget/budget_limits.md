---
name: theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/budget_limits
title: "Exact limits on stronger triangle budgets"
desc: "Periodic-height and constant-error counterexamples delimit the arithmetic crossing-budget statements without refuting exponential mixing."
tags: []
sources: []
created: 2026-10-24T10:51:25Z
updated: 2026-10-24T10:51:25Z
---

# Exact limits on stronger triangle budgets

***

The [[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_proof|proved budget]] has a height restriction and an
arbitrarily small linear error. Both qualifiers matter. The following are
exact integer constructions, with executable checks in
[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/evidence/_index|the evidence directory]].

## Unrestricted height

Take xi=1 and epsilon=1/1024. Let P=2*3^(n-1), so 2^P=1 modulo 3^n. For each
integer t, there is a maximal black triangle with corner

    (1,1+tP),       size s = n log 3 - log 1024.

Its phase at the corner is 1/3^n. The point immediately above has phase of
absolute value close to 1/2, and the left boundary is j=1, proving maximality.
For sufficiently large n the increasing path through

    (2,1+P), (4,1+2P)

meets two distinct such triangles, with the second point above the first
triangle's top. These are even actual marked renewal points: take the four
Pascal increments P-2,3,P-3,3, so b_j=3 at both displayed points. All four
increments have positive probability. The size sum is

    2 n log 3 - 2 log 1024,

which exceeds n log 3 + 2C + o(n) for every fixed C. Thus a budget quantified
over every monotone path with no height control is false, including with the natural ordering that
requires exiting above the preceding triangle.

This path has exponentially large height and extraordinarily small probability.
It does not contradict any exponential-mixing estimate. Its purpose is to fix
the quantifier: a usable budget must have a height restriction or a probability
exception, not merely monotonicity.
## Removing the error term

The zero-error variant of the three-triangle bound is false even with three
corners. In fact, for every sufficiently large even n and xi=1, take

    (j,l,N,rho) = (1,1,n,1),
                  ((n-10)/2,272,12,41),
                  ((n-12)/2,424,14,-55).

These are distinct maximal corners. Their size sum exceeds n log 3 by the
positive constant

    log(3^26 / (1024^3 * 41 * 55)) = 0.0485988... .

Their top-height span is the constant 423. The modular numerator and left
maximality checks occur at conductors 12,14,16 and do not depend on n. This
counterexample is consistent with the eta n allowance in the three-triangle bound. It does not
give a growing error or a low-cost random path through all three triangles.
