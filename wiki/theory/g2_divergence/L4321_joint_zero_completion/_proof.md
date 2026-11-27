---
name: theory/g2_divergence/L4321_joint_zero_completion/_proof
title: Joint odd completion with all raw zero-row costs — proof
desc: |
  Joint odd completion with all raw zero-row costs.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Joint odd completion with all raw zero-row costs — proof

***

For a nonzero row F=(A,B), write H=|A|+|B|, g=gcd(A,B)>0 and
Q(F)=2^{v2(F(z)/g)}/(H/g). Here odd(n)=|n|/2^{v2(n)} for n!=0.
The source is fixed throughout each application.

## Completion and the exact primitive height

Since each Ki vanishes at z, the resulting row is

$$
J=(A',e-zA'),\qquad A'=A+t_1\kappa_1+t_2\kappa_2.
$$

Its full content is gcd(A',e). Its primitive value has odd part one
exactly when q divides A'. The possible increments to A are precisely
k times the integers, so this happens exactly when gcd(q,k) divides A.
If d=gcd(q,k) divides A, division by d makes q/d invertible modulo k/d;
hence A'=q a' with a' in the stated residue class. The remaining common
factor is a power of two. Removing it from numerator and height gives

$$
Q(J)=\frac{2^\nu}{|a'|+|\sigma2^\nu-za'|}.
$$

Choose x*kappa1+y*kappa2=k. For a selected a' put h=(q*a'-A)/k.
Every integer solution, without a free saturation step, is

$$
t_1=xh+(\kappa_2/k)\ell,\qquad
t_2=yh-(\kappa_1/k)\ell,\qquad \ell\in\mathbb Z.
$$

Its cost is |u|+|v|+|t1|+|t2|. A particular Bezout representative need
not minimize this norm.

## Exact residual prime powers

At an odd prime ell dividing q, put n=vell(q), b=vell(k), a=vell(A),
with vell(0)=infinity. If a<min(n,b), every A+kh has valuation exactly
a, leaving ell^{n-a} in the primitive odd value. Otherwise A+kh can
be made zero modulo ell^n: when b>=n this already holds, and when
b<n divide by ell^b and invert the remaining unit. The Chinese
remainder theorem makes all the removable prime powers disappear
simultaneously. This is existence with no asserted small raw cost.

## A genuine counterexample to extending the single-row content law

The complete orbit from z=704 has global-pd banks
(d;a,b,c)=(1;13,22,46) and (2;12,37,41), with contacts (2,5) and (4,6).
Using the original-prefix first-failure and zero rows of
[[theory/g2_divergence/L4316_two_failure_fork_precision/_index|L4316]],
their full rows are

```text
F1=(16443895162808087073,2711814514643707200),
F2=(4515128601514317,13275700432759872),
K1=5887061188981281*(1,-704),
K2=-4825434855987*(1,-704).
```

Every underlying return word has g_w=1. Nevertheless

```text
J=2F1-17F2-K1+2K2
 =(32805136427331737502,9349227411250548096),
content(J)=41041242=2*3^7*11*853,
primitive J=(799321239531,227800791488),
primitive J(704)=2^49,
Q=562949953421312/1027122031019.
```

The raw cost is 22. In the completion equations q=20520621,
k=531441, d=2187, nu=50, and a'=0 mod 243. The least zero-row cost
is three, attained by (-1,2); the evidence checks all pairs of cost
at most three. In particular the prime 853 need not occur in any
local return-word content to disappear from a charged mixture.

At the separate positive source z=704+2*2^53 the same two banks are
also globally pd and all four g_w are one. Now

```text
q=13285287457471743075374765419140993,
k=531441, d=81, nu=50, a'=0 mod 6561.
```

Odd completion is possible, but every pure completion for these fixed
(u,v)=(2,-17) has Q<=1. Indeed z>2^{nu+1}; for every nonzero integer
a', |a'|+|sigma*2^nu-z*a'|>=z+1-2^nu>2^nu, while a'=0 gives Q=1.
No zero-row representative of cost at most five exists in this case.
Thus successful odd completion by itself does not pay the primitive
height. These are different convergent sources, not an infinite
subsequence of one orbit, and they do not refute L528.
