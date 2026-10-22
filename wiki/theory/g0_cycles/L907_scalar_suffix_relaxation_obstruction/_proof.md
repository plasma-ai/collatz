---
name: theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/_proof
desc: |
  A fixed rational density and a fake return from one to one retain
  the original prefix mass and real cut, giving an explicit exponential
  lower bound incompatible with a subcritical scalar estimate.
tags: []
sources: []
created: 2026-10-21T09:40:05Z
updated: 2026-10-21T09:40:05Z
---

# theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/_proof

***

We prove the
[[theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/_index|stated
relaxation obstruction]] at author standing.

## What is relaxed

The exact formula in
[[theory/g0_cycles/L906_compact_positive_phase_lattice_bound/_proof|L906's
proof, equation (7)]] has one predecessor `z_v(y)` for each actual
suffix `v`. For fixed `b,y`, these predecessors are distinct positive
odd integers. Each satisfies `beta_v=y-lambda_v*z_v(y)>=0` and
the original real restriction. Hence every exact summand occurs in
`R_tau`, with exactly the same factor `q/N`, proving `G_tau<=R_tau`.

Equivalently, at each length `b` the coefficient of the uniform prefix
expectation remains `binom(A-b,K-m)/N`. No probability is renormalized
after the real cut. The removed condition is that
`2^b*y-q*z` be the carry of a binary suffix beginning with one,
of length `b` and weight `m`. Requiring this numerator merely to be
a nonnegative integer does not restore that condition.

## A family with no asymptotic domain exception

Set

\[
 a_0=1000000,\quad k_0=630929,\quad p_0=k_0/a_0,
 \qquad \rho_0=3^{k_0}/2^{a_0}.
 \tag{1}
\]

Exact rational logarithm bounds give

\[
 \kappa<p_0<p_c=\ln2/\ln3,
 \qquad a_0\ln2-k_0\ln3>\ln2,
 \qquad \rho_0<1/2.                                    \tag{2}
\]

The retained checker evaluates
`2 sum_(j=0)^95 z^(2j+1)/(2j+1)` with
`z=(x-1)/(x+1)` and error at most
`2|z|^193/(193(1-z^2))`, at `x=2,3`. This certifies both
inequalities in (2) using rational comparisons only.

For any integer `t>=64` put

\[
 b=a_0t,\quad m=k_0t,\quad
 A=b^2,\quad K=bm,\quad
 a=A-b,\quad k=K-m,\quad \rho=\rho_0^t.
 \tag{3}
\]

Then `K/A=p0`, `m^2<=K`, and
`lambda=3^K/2^A=rho^b<1/2`. The chosen length `b` lies in
`m<=b<=A-K+m`, so it is an allowed cut. Both the full cell
and prefix cell are deep, since their slopes are `rho^b` and
`rho^(b-1)`. Finally,

\[
 8A\rho<8a_0^2t^2 2^{-t}<1.                            \tag{4}
\]

The last inequality holds at `t=64` by exact integer comparison and
continues to hold because `(t+1)^2<2t^2` for `t>=3`.
Thus the adaptive radius is uncapped and obeys

\[
 8A\rho\le\tau<16A\rho,\qquad
 H_b=\delta\tau/\rho\ge4A.                             \tag{5}
\]

Here `lambda^(m/K)=rho` exactly. No sufficiently-large-parameter
exception remains hidden in this construction.

## Prefix mass survives the fake return

Every prefix rotation class contains a word with real fixed point

\[
 0<x(u)\le k/(3\ln2)<A.                                \tag{6}
\]

For completeness, all rotated fixed points are positive. Composing
their formal branches around the word gives
`ln(1/lambda_u)=sum_(odd steps) ln(1+1/(3x_i))>=ln2`.
If every odd point exceeded `k/(3ln2)`, the strict inequality
`ln(1+s)<s` would contradict this. Each rotation orbit has at
most `a` distinct words, repetitions included. At least
`binom(a,k)/a` prefixes therefore satisfy (6).

For such a prefix, `F_u(1)=lambda_u+(1-lambda_u)x(u)` lies in
`(0,A)`. Select the single relaxed endpoint and predecessor

\[
 y=z=1,\qquad \widehat\beta=1-\rho>0.
 \tag{7}
\]

Their tent has value at least `3/4`, by (5) and
`|F_u(1)-1|<A`. The associated real fixed point is

\[
 \widehat x=1+\frac\rho\delta\bigl(F_u(1)-1\bigr),
 \qquad |\widehat x-1|<2A\rho<1/4.                    \tag{8}
\]

Thus it satisfies the original real restriction. Its affine carry
numerator is the positive integer `2^b-3^m`. However it cannot be
a literal suffix: the actual orbit from one alternates `1,2`, so
a return to one with `m` odd steps has length `2m`, whereas
`b/m=1/p0<2`. This is precisely the condition removed by the
relaxation, not a discarded prefix or real-cut constraint.

## Original weights and the contradiction

Writing `r0=1-p0`, the exact suffix coefficient satisfies

\[
 \begin{aligned}
 \frac{\binom ak}{\binom AK}
 &=\frac{(K)_m(A-K)_{b-m}}{(A)_b}\\
 &\ge(1-1/b)^b p_0^m r_0^{b-m}
 \ge\tfrac14p_0^m r_0^{b-m}.                           \tag{9}
 \end{aligned}
\]

Every falling numerator factor loses at most a factor `1-1/b`,
and `(A)_b<=A^b`. The last bound follows from
`(1-1/b)^b>=1/4` for integers `b>=2`; its logarithm is
increasing, by `-ln(1-u)<u/(1-u)`.
Since `b=m/p0`, equations (5)--(9) yield

\[
 R_\tau\ge\frac{3q}{4a}\frac{\binom ak}{\binom AK}
       \ge\frac3{16A}\,q^{\alpha(p_0)}.                \tag{10}
\]

The derivative of `alpha` is `-ln(1-p)/(p^2 ln3)>0`, so
`alpha(p0)>alpha_star`. This proves the claimed family lower bound.

There is also an explicit parameter defeating any proposed constants
`C>=1,d>=0,epsilon<alpha_star`. Put

\[
 g=(\alpha_*-\epsilon)k_0\log_2 3>0,\qquad v=d+1,
\]

and choose an integer `h>=1` with
`2^h>=(16C/3)a0^(2v)`. Any integer

\[
 t\ge\max\{64,\lceil64v^2/g^2\rceil,\lceil4h/g\rceil\}
 \tag{11}
\]

satisfies `gt>h+2v log2(t)`. Indeed `log2(t)<=sqrt(t)` for
`t>=16`; the last two bounds put each term on the right at most
`gt/4`. Since `A=a0^2 t^2`, (10) then exceeds
`C A^d q^epsilon`. The contradiction concerns only `R_tau`.
The fake suffix in (7) supplies no lower bound for the actual phase.
