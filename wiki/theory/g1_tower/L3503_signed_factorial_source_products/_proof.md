---
name: theory/g1_tower/L3503_signed_factorial_source_products/_proof
title: Signed factorial products with literal source cost — proof
desc: |
  Growing signed products have exact contact and primitive costs, but the pair retains the original common roots.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Signed factorial products with literal source cost — proof

The shift coefficient $t$ is an integer by hypothesis. The $j=0$
factor has contact at least $M+1$ and q-degree at most $L$; every
other factor has contact at least $L+1$ and q-degree at most $L+1$.
Their product has q-degree at most $d(L+1)-1$, Z-degree at most $dD$,
and contact at least

$$
M+1+(d-1)(L+1)=M'+1.
$$

Thus the constant-in-$Z$ coefficient is precisely the actual numerator
truncation required by this contact. The conclusion uses no new word
coefficients beyond those establishing the base contact.

At $q=2/p$ each shifted factor evaluates to
$g p^{-L}(z-\epsilon j2^k)$. Multiplying and clearing $p^{L'}$ gives
$p^{d-1}g^d S_\epsilon$. Since $z$ is nonconstant, this is a nonzero
polynomial and its full content is exactly $p^{d-1}g^d h$.

For $u=z(\alpha)/2^k\in\mathbb Z_2$, the product
$\prod_{j=0}^{d-1}(u-\epsilon j)$ is divisible by $d!$ in
$\mathbb Z_2$. This follows from the integer-valued falling or rising
binomial polynomial and continuity. Hence the order before division by
$h$ is at least $dk+v_2(d!)$, proving the primitive-order assertion.
Only $v_2(d!)$ is dyadic precision; no odd factor of the factorial is
credited without appearing in the actual polynomial content $h$.

By the [[theory/g1_tower/L3498_graded_source_ceiling/_index|graded product norm]],
the full cost satisfies

$$
U'_B\le p^{d-1}\prod_{j=0}^{d-1}(U_B+jg2^k).
$$

Indeed each factor, charged at q-degree $L+1$, has norm at most
$p(U_B+jg2^k)$; using $L'=d(L+1)-1$ instead of $d(L+1)$ removes
one factor $p$. Put $A=dk+v_2(d!)$. For
$k'=\max(0,A-v_2(h))$ one has $2^{k'}h\ge2^A\operatorname{oddpart}(h)$.
Insert this inequality, the exact full content, and the cost bound
into the primitive gain. The factors $p^{d-1}g^d2^{dk}$ cancel,
yielding the stated ratio.

Finally, two factors $z-j2^k$ and $z+l2^k$ are coprime over
$\mathbb Q[Z]$ unless $j=l=0$, since their difference is a nonzero
constant otherwise. Thus $\gcd(S_+,S_-)=z$ up to constant factors;
primitive normalization gives the asserted gcd up to sign. The product
which supplies extra formal contact retains the base root.

This is a controlled growing auxiliary, not an elimination of the old
root obstruction. The 3x+1 bank $28$ supplies a concrete warning: the
retained cubic $347596+980875Z+732920Z^2+168210Z^3$ takes value $2^{32}$
there. Its product with $z-2^{32}$ vanishes at that bank and may have
large certified gain; the opposite product is nonzero and keeps the
integer ceiling. Minus-map and multiplier-five witnesses retain the
corresponding signed root, and the bank-seven polynomial $7-Z$
remains a common factor of both orientations.
