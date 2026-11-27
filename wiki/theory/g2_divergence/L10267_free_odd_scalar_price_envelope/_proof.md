---
name: theory/g2_divergence/L10267_free_odd_scalar_price_envelope/_proof
title: Proof of L10267
desc: |
  Complete author argument, original-source accounting and scope limits.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L10267

***

**Standing.** Author-recorded proof, without independent review or Lean
verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/evidence/_index|The finite checks]] support the
stated identities and examples, not an infinite exclusion.


## Fixed source, target and integer consumer

Use literal prefixes P_t=(a_t,E_t) at one fixed shifted ordinary z>=2.
Fix an anchor T, an available final index and the primitive target
f=(p,-2^nu-zp), p odd. Its value is -2^nu. For a coefficient row c,

    F_0(z)=0 and F_1=sigma f
      iff A c=sigma b,
    A_j=(P_(T+j)(z),a_(T+j+1),P_(T+j+1)(z)),
    b=(0,p,-2^nu).

An odd sigma makes the leading output odd. All a_t are odd, so the
coefficient sum and initial leading coefficient are odd as well. Since f
is primitive, sigma is the complete output gcd. The first failure is exactly
1, and its primitive precision is nu.

The actual last active index j gives the valid triangle certificate

    Q(f) >= 2^nu*sigma / [(a_(T+j+1)+E_(T+j+1))*||c||_1].  (1)

Both original coordinates and the clock are charged. Dividing by a
coefficient-row gcd changes sigma and ||c||_1 by the same factor.
The separate integer consumer is Q<=z: a nonzero value of valuation nu
has absolute value at least 2^nu, whereas |p z+f_2|<=z(|p|+|f_2|).
This consumer does not forbid proving a contradictory supplier under the
hypothetical DIV+H2 antecedent.

## Odd scaling and the rational optimum

Every integer row gives x=c/sigma with A x=b and normalized price ||x||_1.
Conversely assume a particular c_0 and odd sigma_0 satisfy A c_0=sigma_0 b.
Let x be any real solution. The rational homogeneous nullspace ker A is
spanned over the reals by its full integer kernel lattice. For each positive
odd k, the vector k sigma_0 x-k c_0 lies in ker A. Round its coordinates
in a fixed integer basis of that lattice; the rounding error is bounded
independently of k. Adding the rounded vector to k c_0 gives an integral
row c_k with A c_k=k sigma_0 b and

    c_k/(k sigma_0) -> x.

The output scalar remains odd. This proves equality of the infimum and the
real l1 minimum. Since the constraints are rational, a rational optimizer
exists. An arbitrary rational optimizer may have an even clearing
denominator; equality of infima alone does not assert attainment.

## Three active columns and the actual endpoint

Write x=x^+-x^- with both vectors nonnegative. The minimum l1 problem is
a linear program with three equalities. A minimal solution can be chosen
with at most rank(A)<=3 active signed columns: if more are active, a
nonzero null direction on that support can be followed until a coefficient
vanishes; optimality forces a direction preserving cost, or there was no
minimum. Repeating gives an independent support. In rank three any smaller
support can be extended to a nonsingular triple with zero added coefficients.
Exact Cramer's rule therefore finds an optimizer by enumerating triples.

For each feasible triple, let j be its actual last nonzero index and set
K_j=a_(T+j+1)+E_(T+j+1). Minimize K_j||x||_1. For any competing row on
a prefix ending j, an l1 optimizer on that prefix has at most three active
columns and no later endpoint. Because K_j is nondecreasing, it has no
larger endpoint-paid cost. Thus exhaustive triples give the exact relaxed
minimum. The resulting reciprocal of (1) is an upper envelope for every
integer row's triangle certificate. If its optimizing prefix admits odd
rows it is the infimum on that prefix as above; if the displayed optimizer
has odd clearing denominator, the global envelope is attained exactly.

A rational dual y with |A_j dot y|<=1 on a prefix proves
||x||_1>=b dot y. Equality with a feasible row certifies its l1 optimum
on that prefix. The global endpoint comparison additionally requires the
enumeration or a certificate for every later available endpoint. A dual
for the selected prefix alone is not that global comparison.

## Finite exact attainment and the failed fixed-dual transport

The retained inputs are:

| z | T | available end(s) | nu | attaining active support |
| --- | --- | --- | --- | --- |
| 61356 | 0 | 5,26 | 42 | 1,3,4 |
| 69026 | 0 | 4,25 | 41 | 0,2,3 |
| 4592 | 0 | 34 | 50 | 3,4,5 |
| 6812 | 0 | 21 | 37 | 1,2,3 |
| 397066 | 0 | 33 | 49 | 0,1,2 |
| 695043993217074413482397858526745180 | 126 | 133,136 | 152 | 128,129,130 |

For each input choose p among the odd integers minimizing the target height
near -2^nu/z. The exact input choices, sparse rows, scalars, duals and
fractions are in the retained assets. All 11850 nonsingular triples are
checked by rational arithmetic. Every optimizer has an odd clearing
denominator, so all nine displayed envelopes are attained. These are fixed
direction, fixed window results, not optima over all directions or times.

A possible all-future certificate would fix beta=K_j y and require

    |beta dot A_i| <= a_(i+1)+E_(i+1) for every later i.  (2)

It would control all future endpoints since the endpoint norms increase.
Put C_i=E_i/a_i and R_i=2^i/a_i. Dividing by a_i, the expressions on E
and C respectively become

    (beta_0+3beta_2)(z+C_i)+3beta_1,
    (beta_0+beta_2)(z+C_i)+beta_1+beta_2 R_i,

against bounds 3(1+C_i) and 1+C_i+R_i. At a positive ordinary C state,
z_i is an odd integer at least 3, so 0<R_i<=(z+C_i)/3. This gives a
polyhedral sufficient condition by checking the two R endpoints and the
initial and limiting slopes in C_i. The proposed certificate fails this
test in every retained main case.

More decisively, at z=61356 the optimum ending at 4 has

    beta=(-55/1656616,-5061925/9,15185665/1656616).

The next actual E step has i=5,z_5=51770 and

    (beta dot A_5)/(a_6+E_6)=5/3.

Thus fixed reuse is false even on its own ordinary trajectory. The finite
early plateau may use different duals as the window grows. It does not
prove an all-window plateau, nor rule out a changing-dual transport law.
