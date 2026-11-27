---
name: theory/g1_tower/L12293_native_scalar_product_escape/_proof
title: "Scalar contact products give cofinal native escape without a price bound: proof"
desc: "Four products preserve the literal native caps; adjacent determinants imply cofinal escape, while the integral recurrence keeps every odd denominator."
tags: []
sources: []
created: 2026-10-29T15:55:00Z
updated: 2026-10-29T15:55:00Z
---

# Scalar contact products give cofinal native escape without a price bound: proof

***

This proves [[theory/g1_tower/L12293_native_scalar_product_escape/_index|L12293]] at author standing.

A nonzero scalar contact necessarily has \(B_m\ne0\): otherwise
its polynomial \(A_m\), of degree below the required contact order,
would vanish. Such contacts exist because there are \(m-1\) denominator
coefficients and only \(m-2\) high-contact equations. After choosing
\(B_m\), take \(A_m=-[B_mF]_{<m}\).

## Four factors and cofinal escape

For \(\sum_{i=1}^4m_i=n+3\), contact orders add to
\(2\sum m_i-8=2n-2\). A coefficient of \(Y^j\) selects \(j\)
denominators and \(4-j\) numerators, so its degree is at most
\[
\sum_{i=1}^4(m_i-1)-j=n-1-j.
\]
These are at least as restrictive as the native caps. Evaluation scales
multiply correctly because \(\sum(m_i-1)=n-1\). In particular, with
\(s_m(C)=3^{m-1}\Theta_m(2/3,-C)\), the fourth power at
\(n=4m-3\) has original value \(s_m(C)^4\).

For clarity, rederive
[[theory/g1_tower/L10462_normal_fixed_source_escape/_index|the scalar escape mechanism]].
The adjacent cross product has order at least \(2m-2\) and degree
at most \(2m-2\), hence
\[
A_mB_{m+1}-A_{m+1}B_m=a_mz^{2m-2}.              \tag{1}
\]
If both adjacent evaluations vanish at \((2/3,-C)\), the left side
vanishes there, so \(a_m=0\). This conclusion does not divide by
an evaluated denominator, and permits common factors vanishing at \(2/3\).
If all sufficiently late evaluations vanished, consecutive equalities
would give one rational function \(-A_m/B_m\). Cancelling the common
power \(z^{e_m}\), where \(e_m\le m-2\), shows that this function
matches \(F\) to order at least \(2m-2-e_m\ge m\). Thus \(F\)
would be rational. Infinitely many \(s_m(C)\) are nonzero, proving
the claimed cofinal escape in the product module. No height estimate
enters this proof.

## Use actual orders and all allowable shifts

Strip a common power of \(z\) from selected scalar contacts, keeping
their resulting integral polynomials \(\phi_i\) and residual orders
\(\nu_i=\operatorname{ord}\phi_i(z,F)\). A certified lower bound
for \(\nu_i\) is sufficient. For a product \(H\) of one through
four such factors, let \(H_j\) be its coefficient of \(Y^j\).
With \(b_0=n-1\), \(b_j=n-2\) for \(j\ge1\), every shift obeying
\[
\max\{0,2n-2-\textstyle\sum_i\nu_i\}
 \le a\le\min_{H_j\ne0}(b_j-\deg H_j)             \tag{2}
\]
gives a native integral contact \(z^aH\). Its full coefficient
1-norm is at most the product of the factors' full coefficient 1-norms.
All integer combinations remain native. Including the chosen contact
at \(m=n\) and restoring its stripped power of \(z\) also gives
qualitative cofinal escape for this enlarged module. Equation (2) is
a construction from a specified library, not a proof that the library
generates the entire native lattice.

## Adjacent recurrence denominators are paid

Define \(t_m=3^{m-2}B_m(2/3)\in\mathbb Z\). Evaluation of (1) gives
\[
s_m(C)t_{m+1}-s_{m+1}(C)t_m=a_m2^{2m-2}.          \tag{3}
\]
For integral \(C\), the gcd of the two scalar values divides this
integer. This constrains a value divisor; it does not price a Bezout lift.

Suppose a three-term relation is written integrally as
\[
d\Theta_{m+1}=(a+bz)\Theta_m+c z^2\Theta_{m-1}.
\]
Cross multiplication with \(\Theta_m\) gives \(d a_m=-c a_{m-1}\).
When both determinants are nonzero, \(d\) must be divisible by
\[
\frac{|a_{m-1}|}{\gcd(a_{m-1},a_m)}.             \tag{4}
\]
A dyadic unit need not be an ordinary integer unit. On the retained
literal fixture, \(m=12\) gives
\[
a_{11}=12835653305344,\quad
a_{12}=-19613162255625000000000000000000,
\]
and (4) equals the odd integer \(12534817681\). The complete primitive
relation in the ordered columns
\((\Theta_{13},\Theta_{12},z\Theta_{12},z^2\Theta_{11})\) is
\[
(12534817681,-61978753040625000000,
3159267277206215182319,-19153478765258789062500000000).
\]
At \(m=48\), (4) has 431 binary digits. The
[[theory/g1_tower/L12295_filtered_native_image_witness/evidence/_index|finite evidence]]
checks all factor coefficients, determinants and the full one-dimensional
relation kernel. These denominators obstruct a unit-denominator local
recurrence; they do not lower-bound every full image fiber or every
integral combination of products.
