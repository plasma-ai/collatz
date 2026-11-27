---
name: theory/models_computation/burst_compression/L11441_adaptive_native_consumers/_proof
title: Proof of L11441
desc: "Exact argument and limitations for two cofinal sufficient native suppliers."
tags: []
sources: []
created: 2026-10-29T14:33:47Z
updated: 2026-10-29T14:33:47Z
---

# Proof of L11441

***

Use the original binary word, series and native matrix of
[[theory/models_computation/burst_compression/L11432_paid_anchor_interval/_index|L11432]].
Put $\Lambda=\ker A(8/9)\cap\mathbb Z^{2n-c+1}$ and
$R_n=9^{n^2+1}2^{16n^2}$. For one fixed ordinary $w=F(z)$,
that claim forces $B_rw-A_r=0$ for every $r\in\Lambda$ of height at
most $R_n$, at all sufficiently large allowed orders. The entire
remainder is rationally linear in $r$. If the paid vectors span
$\Lambda\otimes\mathbb Q$, its vanishing extends to every vector
of that space. The normalized pivot construction of
[[theory/models_computation/burst_compression/L11430_eventual_odd_image/_index|L11430]]
supplies an ordinary vector with odd terminal coordinate: set that free
coordinate to one, solve the normalized Cramer system over the rationals
with odd denominator, and clear a common odd denominator. L11432 then
makes its entire remainder nonzero. This is a contradiction even
if that last vector itself is not priced. This proves the span implication.
A rational spanning family is not assumed to generate the integral lattice.

For the second implication first fix $M=18n$ and $c=2$. Strictness is
$\epsilon_{M-1}\ge\epsilon_{M-2}$. If it fails, those bits are $0,1$
respectively, and at $M+1$ the condition is
$\epsilon_M\ge\epsilon_{M-1}=0$, which always holds. For $n\ge2$
both anchors lie in $[16n,20n]$. The shift changes neither the word
nor its original source.

At this same anchor assume both stated bounds. The scalar construction
of [[theory/models_computation/burst_compression/L11433_complete_scalar_gluing/_index|L11433]]
produces the complete integral polynomial image $gr$. Its terminal
coordinate remains odd. All divisions must take place in
$\mathbb Z[Y]$ and their factors must be nonzero at $8/9$; no
post-specialization primitive division is permitted. If
$C_n=\prod_{d=1}^{2n}(9^d-8^d)$, then

$$gH(r)\le C_n9^{4n^2}<9^{6n^2+n}\le R_n\qquad(n\ge24).$$

For the final inequality, $9^{23}<2^{73}$ and
$3n^2-73n+73\ge0$ for $n\ge24$ imply
$73(5n^2+n-1)\le368n^2$, hence
$9^{5n^2+n-1}\le2^{16n^2}$. The polynomial is positive at 24
and increasing thereafter. L11432 now contradicts the nonzero entire
remainder cofinally.

For completeness, a general exact common-factor gluing retains its
coefficient cost. For each pivot $B$ put
$D_B=\det A_B$, $R_B=\operatorname{adj}(A_B)A_F$, and choose
$f_B=\gcd(D_B,\text{all entries of }R_B)$ with integral quotients.
Let $L_B$ be their largest degree and $H_B$ their largest coefficient.
If $\sum b_Bd_B=g$ and $L=\max L_B$, then the construction gives

$$H(T)\le(m-n)H(r)\sum_B|b_B|2^{L-L_B}H_B,\qquad
9^LT(8/9)=gr.$$

At $8/25$, replace $2$ by $4$ and the padding $1-Y$ by $1-3Y$,
retaining $25^L$. Exact evaluated cancellation is justified by this
entire polynomial expression, even when its coefficient bound is large.

Neither prime support nor odd image index implies either sufficient
supplier. Multiplicities and the specified odd height must be bounded
at the same anchor. The ordinary-source consumer still carries the full
original prefix and $3^E$ denominator. Its five-map leading margin is
negative, so the same local lift algebra does not exclude the five-map
controls.
