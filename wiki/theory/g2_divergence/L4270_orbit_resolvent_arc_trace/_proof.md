---
name: theory/g2_divergence/L4270_orbit_resolvent_arc_trace/_proof
title: Proof of the integer orbit trace criterion
desc: A coefficient resolvent identity, a local quadratic reflection argument, and the fixed-integer periodicity step.
tags: []
sources: []
created: 2026-10-26T07:10:52Z
updated: 2026-10-26T07:10:52Z
---

# Proof of the integer orbit trace criterion

***

## The marked orbit and its transfer identity

Use the map and the fixed positive integer n in the statement. All iterates
x_t are positive integers. For |s|,|u|<1 the series

$$
F_n(s,u)=\sum_{t\geq0}s^t u^{x_t}
$$

converges normally on compact subsets, by the bound 1/(1-|s|).
For fixed |s|<1 it also converges uniformly for |u|<=1. Thus it has the
parity trace

$$
A_n(s)=F_n(s,-1)=\sum_{t\geq0}(-1)^{x_t}s^t.
\tag{1}
$$

On functions of u define, with the same square root throughout,

$$
(\mathcal L_{a,c}f)(u)=
\frac{f(\sqrt u)+f(-\sqrt u)}2+
u^{c/2}\frac{f(u^{a/2})-f(-u^{a/2})}2.
\tag{2}
$$

For a power series with no constant term the apparent roots and, when
c=-1, the apparent negative power cancel. On each positive integer
monomial, the first summand selects even exponents and the second selects
odd exponents, giving

$$
\mathcal L_{a,c}u^m=u^{T(m)}.
$$

Normal convergence justifies applying (2) to F_n, locally in the bidisk.
Shifting the time index proves

$$
(1-s\mathcal L_{a,c})F_n(s,u)=u^n.
\tag{3}
$$

For F_{n,N}=sum_{0<=t<N} s^t u^{x_t}, the exact finite identity is

$$
(1-s\mathcal L_{a,c})F_{n,N}=u^n-s^N u^{x_N}.
\tag{4}
$$

The last term cannot be discarded in a finite example. Equations (2)-(4)
are derived directly; no operator-index assertion is used.

The use of positive integer exponents is already essential here:
it supplies single-valued holomorphy at u=0 and makes the even/odd
selectors literal. Prescribed real affine branches do not have this
property. Nor does a sequence of finite integer completions supply the
one forcing monomial u^n in (3) for all times.

## A local quadratic reflection lemma

Let f(s)=sum_{t>=0} a_t s^t, with bounded complex coefficients. Suppose a
nonempty open arc I satisfies

$$
\sup_{0<\rho<1}\int_I |f(\rho e^{i\theta})|^2
                    \frac{d\theta}{2\pi}<\infty.
\tag{5}
$$

A right limit is a two-sided sequence b_k obtained from
a_{N_j+k}->b_k for every fixed integer k, with N_j->infinity.
We prove that each such limit is reflectionless on I: the functions

$$
B_+(s)=\sum_{k\geq0}b_k s^k,\qquad
B_-(s)=\sum_{k<0}b_k s^k
$$

analytically continue across I with B_+=-B_- outside the unit disk.

Here is a direct derivation of the consequence needed. Bounded
coefficients define a distribution F on the circle with Fourier
coefficients a_k for k>=0 and zero for k<0: pairing its Fourier series
with a smooth test function converges absolutely. Its radial series
converges to F as a distribution. By weak compactness in L^2 on each
smaller arc compactly contained in I, (5) represents F there by an L^2
function g. Uniqueness of the distributional limit identifies every such
local representative.

The distributions exp(-i*N_j*theta)F converge to the distribution B with
Fourier coefficients b_k. Indeed, their coefficients are a_{N_j+k}
for k>=-N_j and zero otherwise; boundedness and the rapid decay of
test-function Fourier coefficients justify termwise convergence.
For a smooth test function phi supported in I their pairings also equal
the integrals of exp(-i*N_j*theta)g*phi. These tend to zero by the
Riemann–Lebesgue lemma. Consequently B vanishes on I.

The Cauchy transform of B is holomorphic off its support, which lies in
the complement of I on the circle. The kernel 1/(1-s*exp(-i*theta))
gives B_+(s) inside the disk by its geometric expansion; outside it gives
-B_-(s). A smooth cutoff equal to one near the support defines the same
pairing near I, where the kernel has no singularity on that support.
This proves the asserted analytic continuation and reflection identity.
Only elementary distributional Fourier convergence, weak L^2
compactness, the Riemann–Lebesgue lemma and the identity theorem enter.

If the a_t take values in a finite set, (5) forces eventual periodicity.
For completeness, suppose otherwise. For every length p, two equal
length-p blocks occur, and their subsequent tails eventually differ,
since equality of both entire tails would give eventual periodicity.
Shift both blocks to the first following mismatch. The two shifted
sequences agree in at least the preceding p places and differ at place
zero. Pass to a subsequence keeping the unequal symbol pair constant and
then take simultaneous right limits. They have the same negative half
and different values at zero. Reflection makes their positive halves
analytic continuations of the same negative-half function, a
contradiction. This also proves that any bounded coefficient sequence
with a right limit equal to zero at all negative indices and one at all
nonnegative indices cannot satisfy (5) on any arc.

**Source and scope.** This is a re-derivation of the local L^2 consequence
of the right-limit method of Jonathan Breuer and Barry Simon,
[Natural boundaries and spectral theory, arXiv:1002.0823v2](https://arxiv.org/abs/1002.0823v2),
8 August 2010: definitions (1.4)-(1.7), printed p. 3; Theorems 1.3-1.4,
p. 4; the two-limit obstruction, Theorem 2.3, p. 9; and the
finite-alphabet argument in Theorem 5.1, p. 13. The statements on pp. 4
and 13 were visually compared with this edition. The source's stronger
uniform local L^1 theorem and its Section 3 proof are not claimed as
audited here. No random or almost-everywhere theorem is consumed.

## Applying the lemma to the trace

Assume the mixed bound in the claim. For each fixed rho<1, uniform
convergence of F_n(rho*exp(i*theta),u) on |u|<=1 lets r increase to one.
The resulting bound is (5) for the finite-alphabet series A_n in (1).
Its coefficients are therefore eventually periodic.

Choose K,p with the same infinite parity sequence at
y=x_K and y'=x_{K+p}. For every m, the two length-m branch compositions
have the same affine part, and subtraction gives

$$
2^m\bigl(T^m(y)-T^m(y')\bigr)=a^{o_m}(y-y'),
$$

where o_m counts odd branches in that common word. Both iterates are
integers and a is odd, so 2^m divides the same integer y-y' for every m.
Thus y=y'. Determinism makes the orbit eventually periodic and bounded.
This deduction compares two fixed values on one fixed orbit for all m;
different positive completions at different m cannot be substituted.

Conversely, a bounded positive integer orbit is eventually periodic,
say after K steps with period p. Then

$$
F_n(s,u)=
\sum_{t<K}s^t u^{x_t}
+s^K\frac{\sum_{j=0}^{p-1}s^j u^{x_{K+j}}}{1-s^p}.
$$

Choose a nonempty arc whose closure avoids the p-th roots of unity.
The denominator is uniformly separated from zero for s=rho*exp(i*theta)
on this closed arc and 0<=rho<=1. The finite numerators have uniformly
bounded absolute value for |u|<=1. This proves the mixed bound and
completes the equivalence.
