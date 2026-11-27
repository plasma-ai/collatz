---
name: theory/g2_divergence/L4313_phase_eliminant_contact/_proof
title: Formal-series proof of the phase contact identity
desc: |
  The first unequal digit supplies the unique lowest Y term; multiplicativity controls every formal factor.
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# Formal-series proof of the phase contact identity

Work in the ring of formal power series in $Y$ with coefficients in
$\mathbb Z[X,X^{-1}]$. For a periodic tape $w^\infty$, let $O_i$
count its ones strictly before position $i$. Since the
constant coefficient of $a_w$ is $X^{O(w)}$, it is a unit in this
series ring. Expanding the geometric series gives

$$
-\frac{E_w}{a_w}
=-\sum_{\substack{i\ge0\\w^\infty_i=0}}Y^iX^{-O_i}.
$$

If the tapes agree, their series agree, and multiplication by $a_ua_v$
gives $H_{u,v}=0$. Otherwise let $k$ be their first differing index.
Their contributions before $k$ agree. At $k$, exactly one tape has a
zero, so the difference has lowest coefficient $\pm X^{-O_k}$.
Multiplication by $a_ua_v$ gives lowest coefficient
$\pm X^{O(u)+O(v)-O_k}$. The product is the polynomial $\pm H_{u,v}$;
therefore the exponent is nonnegative. All its remaining terms have
$Y$ degree at least $k+1$. This proves the claimed expansion and its
nonvanishing.

At $(X,Y)=(p,2)$ for odd $p$, its leading term has exact valuation $k$
and all remaining terms have larger valuation. Thus the value is
nonzero with valuation $k$. This is also the minimum valuation among
the collected monomials: the leading coefficient is a unit.

If $H=FG\ne0$, the lowest $Y$ coefficients of $F$ and $G$ multiply to
$\pm X^a$ in $\mathbb Z[X]$. Each is consequently a signed monomial.
The same argument applies to each factor or quotient. Removing formal
factors cannot produce a residual expansion with hidden two-adic
cancellation. This assertion does not control the odd gcd of evaluated
coefficients or all possible alternative expansions.

For its return interpretation, write $A_w=X^{O(w)}$ and
$B_w=Y^{|w|}$. The formal prefixes at cuts $0,|u|,|uv|$ are
$(1,0)$, $(A_u/B_u,E_u/B_u)$ and
$(A_vA_u/(B_vB_u),(A_vE_u+B_uE_v)/(B_vB_u))$.
Align the differences from the first cut at scale $B_uB_v$.
Their determinant is exactly $B_uB_vH_{u,v}$, by direct expansion.

## Scope and controls

The identity is formal and holds for every odd multiplier, including
five. Reversing the sign of every affine deposit merely changes the
eliminant's sign. No positive-integer nonvanishing assertion follows
for an unrelated source form. The theorem is a diagnostic for this
phase elimination, not a proof of L528.

The evidence reconstructs 150 adjacent-level cases from the retained
Thue--Morse, de Bruijn and distinct-tail selectors. Multiplication by
$(Y-1)(X^2-Y^3)$, whose value at $(3,2)$ is one, shortens these
particular expansions but leaves their normalized dyadic excess zero.
The exhaustive short-word check contains 15,876 ordered pairs, with
210 polynomial zeros and 15,666 nonzero cases; the largest first
mismatch index is nine. These checks illustrate the series proof and
do not establish a lower bound on every sparse representation.
