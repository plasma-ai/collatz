---
name: theory/models_computation/annular_gluing/L5729_joint_critical_bounds/_proof
title: "Joint rank and signed-suffix bounds for a critical source \u2014 proof"
desc: "Necessary joint source, gain, depth and rank inequalities retain one original source and every positive-time suffix profile."
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:00:00Z
---

# Joint rank and signed-suffix bounds for a critical source — proof

Use the notation and hypotheses of
[[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_index|L5724]].
The [[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_index|finite core]]
gives \(m\ge3080831\) and \(n_i\ge33\) through \(T\). Therefore, for
every positive time \(t\le T\),
\[
 b_t/m=\prod_{i<t}(3+1/n_i)\le(100/33)^t<2^{8t/5},
\]
since \(100^5<256\,33^5\).

## Original window and tilted floor

Set \(e=j_0+1\). The new support is beyond \(j_0\), so \(e\le s\le T\).
Since \(2^{A_e}>m^{16}\) and \(n_e\ge1\), we have
\((100/33)^e>m^{15}\). The exact integer inequality
\(100^{1563}<2^{2500}33^{1563}\) gives
\[
 e>(4689/500)\log_2m,\qquad
 \mu_0\ge19(e-1)-10H(m)>(9091/500)\log_2m-19.
\]
Also \(3s<\lambda(z)+g\) and \(g\le99\), so
\(\lambda(z)>(14067/500)\log_2m-99\).
The weaker decimal bound \(\log_2(100/33)<1.5995\) alone does not
justify the coefficient 9.378; the exact integer comparison does.

For any nondropping time put
\(d=\log_2(n_t/m)\) and \(q=\log_2(b_t/m)=A_t+d\).
The boundary envelope is
\(\mu_t-\mu_0\le9\max(0,K_t-K_0)\): each extra valuation unit can add
at most nine weight units. If \(K_t\le K_0\), the drift already forces
rank descent. Otherwise,
\[
 K_t-K_0<16q-15A_t+1,\qquad
 19t\le10q+\mu_t-\mu_0
 <19q+135d+9<152t/5+135d+9.
\]
Rearrangement gives \(225d+19t+15>0\), or
\(n_t^{225}2^{19t+15}>m^{225}\).
This is necessary, not sufficient: sources 12235060455 and
1008932249296231 stay at least \(m\) through \(T\), but drop in rank
at time 1.

## Common gain and every visited profile

If \(B_j\ge11\), then \(A_{s-j}=A_s-B_j\le H(m)\). Hence
\(g=w_s-\mu_0\le w_s-w_{s-j}=c_j\).
A partial inverse state retains the single bound
\[
4\le g\le G=\min\bigl(\{99\}\cup\{c_j:B_j\ge11\}\bigr).
\]
A value \(G<4\) excludes that path.

For \(j<s\), set \(r=s-j>0\). The exact rank ratio and drift give
\[
\frac{R(x_j)}{R(m)}
 =(b_r/m)^{10}2^{\lambda(x_j)-c_j+g-19r}
 <2^{\lambda(x_j)-c_j+g-3r}.
\]
A nondrop requires \(3s<\lambda(x_j)-16j+10B_j+g\).
Retaining the minimum \(L\) of \(\lambda(x_j)-16j+10B_j\) over
eligible states gives \(s\le\lfloor(L+G-1)/3\rfloor\).
Do not apply this strict inequality at \(r=0\): test the current
state as a possible original source before installing its rank cut
for strict reverse extensions.

## Combining the suffix with a minimum rank

Write \(x=x_j,B=B_j,c=c_j,A=A_s,k=A-B\).
Drift gives \(2^kx/m<2^{8r/5}\), whereas
\[
R(m)=m^{10}2^{19(r+j)-10(k+B)-g}.
\]
It follows that \(R(m)>x^{10}2^{c+3r-g}\).
Raising the displayed rank to the eighth power, using
\(152r>95k+95\log_2(x/m)\), and then \(2^A>m^{16}\), yields
\[
R(m)^8>m^{-15}x^{95}2^{15A+152j-95B-8g}
       >m^{225}x^{95}2^{152j-95B-8g}.
\]
Every allowed positive-time rank is at least \(R(m)\) under failure,
so their minimum \(Q\) is also at least \(R(m)\).
Replacing \(g\) by the same upper bound \(G\) proves
\[
 x^{10}2^{c+3r}<Q2^G,\qquad
 m^{225}x^{95}2^{152j-95B}<Q^8 2^{8G}.
\]
For \(j=0\), the second bound is \(m^{225}z^{95}<Q^8 2^{8G}\).
Integer cross multiplication and an exact 225th-root floor give a
source cap. The largest integer \(e\) with \(x^{10}2^e<Q2^G\)
gives \(s\le j+\lfloor(e-c)/3\rfloor\). Negative powers of two are
moved to the opposite side, without rounding.

A further reachability cut follows from
\(x_{\rm new}+1=(2^a x+2)/3\ge(2/3)(x+1)\).
If at most \(D-j\) letters remain and the source is at most \(M\), then
\((x+1)2^{D-j}\le(M+1)3^{D-j}\).

## Integrality and controls

Every rank and suffix belongs to the same original orbit. These
inequalities also hold for rational paths satisfying their premises;
they alone do not supply integer exclusion.
Native \(3n-1\) supports 7 and 91 retain their cycle failures using
their own inverse rule \((2^ax+1)/3\). The literal finite-core
supplier does not apply to those cycles. The \(5n+1\) controls on the
cycles through 13 and 17 violate the literal drift or shell hypotheses.
Uniform closure still needs the literal multiplier-three and
positive-unit-carry arithmetic.

**Verification.** Author proof with exact checks of the logarithm
enclosure, all displayed inequalities and their reversed exclusion
implications on eight declared literal sources and the native cycles.
No all-anchor conclusion follows from these finite checks.
