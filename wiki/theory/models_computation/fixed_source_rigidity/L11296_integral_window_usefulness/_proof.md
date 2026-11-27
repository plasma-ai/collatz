---
name: theory/models_computation/fixed_source_rigidity/L11296_integral_window_usefulness/_proof
title: "L11296: proof"
desc: "Small integral coefficient mass excludes source-zero rows on a positive ordinary infinite path; a genuine infinite control refutes the rational-coefficient extension."
tags: []
sources: []
created: "2026-10-29T12:30:00Z"
updated: 2026-10-29T12:52:21Z
---

# L11296: proof

***

The window recurrence and divisibility are supplied by
[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|L11295]].

## Ordinary survival excludes periodic digits

If two infinite tails of an ordinary path have the same digits,
subtract their recurrences over any length m. Their fixed initial
difference is divisible by q^m because both terminal states are
integers and gcd(p,q)=1. It is therefore zero. Positive states
strictly increase for p>q, so distinct indices cannot have equal
infinite tails. In particular the digit word is not eventually
periodic. The argument also works after multiplying a rational
path of fixed odd denominator by that denominator.

## Small integral mass

Suppose W<q^k. Divisibility and |Phi_0|<=W force Phi_0=0.
If Phi_i=0, the recurrence gives q Phi_(i+1)=c g_i. Since
gcd(c,q)=1, integrality forces q to divide g_i. The mass bounds
put -(q-1)<=g_i<=q-1, hence g_i=0 and Phi_(i+1)=0. Induction
gives every convolution g_i=0. The nonzero final coefficient of
lambda is then a deterministic finite-memory recurrence for the
binary word. There are finitely many binary memory states, so the
word is eventually periodic, a contradiction.

For a path with fixed odd denominator D the same argument uses
D Phi_i, gcd(D,q)=1, and the floor q^k/D. On a finite word the
propagation continues only while all needed endpoints exist. The
infinite conclusion and any bound on its first failure cannot be
silently asserted for a finite prefix.

On the genuine positive infinite p=3,q=2 path from y0=1 the states
start 1,2,3,5,8,12,18,27,41 and the digits start 10110001. The
rational row lambda_1=-4/101,lambda_4=1/101 has g_0=0, Phi_0=0,
W=16/101, and positive/negative masses 1/101 and 4/101. But
g_1=-4/101 is nonzero. Thus small odd rational coefficient mass
does not retain the integral propagation argument. At q=2 the
integral theorem includes coincidences of two nonzero windows,
not just a zero window.

## Exact terminal remainder

The recurrence gives
theta=y0+(c/p)sum_(j>=0)e_j beta^j and
t_r=(c/p)sum_(j>=0)e_(r+j)beta^j. Thus 0<=t_r<=1;
the preceding nonperiodicity makes both inequalities strict.
For a length-k relation, Phi_k=rho^k Phi_0. Substituting
y_(r+k)=theta rho^(r+k)-t_(r+k) proves the exact formula in the
statement. Its strict triangle bound proves the nonvanishing test;
replacing theta by the smaller positive y0 is also sufficient.
Every source-zero row consequently lies in the stronger slab

    theta |Lambda(rho)| <= beta^k sum |lambda_r|.

For an integral nonroot Lambda of degree R, the elementary bound
|Lambda(rho)|>=q^(-R) does not make this test affordable when R
is comparable to k at the native ratios. No minimum-recurrence
height theorem or useful-row upper bound is asserted.

The signed and quinary controls fail the positive p>q chart
hypotheses as described in L11295. The infinite 3/2 control proves
that the rational-coefficient distinction is essential. Fixed
signed points 0,-1 remain outside the positive conclusion.

## Verification record

This statement, its complete written argument and the stated finite
computations are author-recorded. No independent verification or Lean
construction is claimed. The only external implementation dependencies
are the repository's integer/rational Python, python-flint and SymPy
environment; no external mathematical theorem is imported. The finite
checks are rerun by the command on the claim card and write only disposable
output. The remaining eventual source-price and whole-orbit consumer gaps
are not part of this theorem.
