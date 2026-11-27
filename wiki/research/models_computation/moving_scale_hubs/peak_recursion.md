---
name: research/models_computation/moving_scale_hubs/peak_recursion
title: "Native peak recurrence and the common-ceiling gap"
desc: "The exact joint first-dip decomposition has an unrefuted quarter-power repair, but its full induction still owes the pre-dip price and larger lower-source ceiling."
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T08:45:00Z
---

# Native peak recurrence and the common-ceiling gap

***

The [[theory/models_computation/moving_scale_hubs/L5970_native_peak_decomposition/_index|complete peak decomposition]]
offers a majorant for the
[[research/models_computation/moving_scale_hubs/maximal_potential|maximal-potential route]].
Its identities are author-recorded; the proposed upper estimates remain open.

## Exact source identity and proposed repair

Let \(M_H(n)=\min(H,\sup_tT^t(n))\) and
\(C(R,H)=\sum_{1\le n<R}M_H(n)^{1/4}\). It bounds every stopped
quarter-potential cut and \(H^{1/4}N(R,H)\). Thus cofinal
\(C(R,R^3)=o(R^{45/32})\) would suffice with the uniform boxed floor.
The separately qualified fixed-root published floor would allow exponent
\(159/100\), as explained in the maximal sketch. Neither upper bound is
obtained merely by taking independent source maxima.

For dyadic \(L<R\), retain each high original source's first low entry
\(v_n\in[L/2,L)\) and its capped pre-dip peak \(a_n\). Stop a nondipping
source at its first upper hit or first repeat, keeping the whole cycle peak.
Then exactly

\[
C(R,H)=C(L,H)+P(R,L,H)+J(R,L,H),
\]

\[
P=\sum_{L\le n<R}a_n^{1/4},\qquad
J=\sum_{n\text{ dipping}}(M_H(v_n)^{1/4}-a_n^{1/4})_+.
\]

Future growth is charged only when it exceeds the same source's already
paid peak. The [[theory/models_computation/moving_scale_hubs/L5971_native_quarter_transfer/_index|open native repair]]
asks whether

\[
J\le(R/L)Z(L,H),\qquad
Z(L,H)=\sum_{L/2\le v<L}(M_H(v)^{1/4}-L^{1/4})_+.
\]

This keeps joint entry/peak information. It is not a flat-entry assertion.

## Failed stronger steps and the surviving finite test

At \(R=256,L=64\), entry 61 has 37 original sources, exceeding \(R/L=4\).
At height 253, exactly 25 sources in \([64,256)\) dip with pre-peak below
253 and later hit that height through their entry. Only the six low sources
\(41,47,54,55,62,63\) do so. Thus pointwise level domination fails:
\(25>4\cdot6\). For example source 73 enters 55 after peak 110, and
source 165 enters 62 after peak 248. Replacing fourth roots by capped linear
reward fails too: at cap 1322 the left minus right side is exactly 1840.
Neither stronger statement may be used as a premise for the quarter bound.

The quarter inequality itself passes all 104 pairs
\(R=2^k\), \(3\le k\le15\), \(L=2^\ell\), \(1\le\ell<k\),
at **every** ceiling. This is an exact finite-domain result. The difference
of the late and scaled low level counts is an integer step function
\(K(y)\), with breakpoints at pre-dip maxima and low full peaks. Between
breakpoints its signed quarter integral has derivative
\(\frac14y^{-3/4}K(y)\), of constant sign. Integer fourth-root floors
at scale \(2^{40}\) enclose its value at every breakpoint; the error of
each increment is less than \(|K|\) in that scale. All endpoint upper
enclosures are nonpositive. The tested paths are fully resolved bounded
paths. Below \(L\) both excesses are zero; above the largest peak the
integral is constant. No height sampling or unresolved time tail is used.

At \(R=256,L=64\) the full quarter comparison is approximately
\(138.7102481\le144.0223480\), despite the failed stronger statements.
All nine ternary-minus cutoffs at \(R=1024\) pass the all-ceiling test.
For the actual quinary map at \(R=1024,L=128\), the quarter inequality
fails, approximately \(74302.00274>69871.16945\); it also fails at
\(L=256\). These are finite native-cohort controls, not divergence claims.

The same complete evidence certifies \(C(R,R^3)<R^{11/8}\) at each of
the thirteen ternary-plus source cutoffs. Some approximate values are:

| \(R\) | \(C(R,R^3)\) | Largest full peak |
| --- | --- | --- |
| 32 | 78.52959 | 4616 |
| 256 | 1233.08770 | 6560 |
| 1024 | 6510.75414 | 125252 |
| 4096 | 34116.78959 | 638468 |
| 32768 | 447958.25749 | 60506432 |

Ternary-minus at 1024 has moment about 5709.94138 and no upper exits.
Quinary at 1024 has 855 finite upper exits and moment about 156276.04438,
violating the constant-one ceilings \(R^{11/8}\) and \(R^{3/2}\).
No asymptotic conclusion follows from these finite comparisons.

## Why the induction is still open

Even granting the native quarter inequality, the lower source population is
\(C(L,H)\), with the same ceiling as the larger population. For \(H\ge L^3\),
the valid crude transfer is

\[
C(L,H)\le C(L,L^3)+(H^{1/4}-L^{3/4})N(L,L^3).
\]

A diagonal hypothesis \(C(L,L^3)\le C_0L^\beta\) gives only
\(N(L,L^3)\le C_0L^{\beta-3/4}\). Bounding \(Z\le C(L,H)\)
and setting \(H=R^3\), the dominant ceiling term is at best of order

\[
R^{7/4}L^{\beta-7/4}.
\]

At \(L=R^\delta\), \(0<\delta<1\), its exponent
\(7/4+\delta(\beta-7/4)\) exceeds \(\beta\) whenever \(\beta<7/4\).
This crude induction cannot close either target exponent. That failure does
not refute the native quarter inequality or the actual maximal supplier.

The remaining inputs are a subcritical complete pre-dip price \(P\) and
a sharper joint estimate for the low sources that exceed \(L^3\), weighted
by their actual entries and already paid \(a_n\). An unweighted landing
marginal or a diagonal estimate alone supplies neither. The
[[research/models_computation/moving_scale_hubs/evidence/_index|retained checker]]
rebuilds the source tuples, breakpoint enclosures and both control maps.
