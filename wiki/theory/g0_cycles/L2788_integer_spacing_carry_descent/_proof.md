---
name: theory/g0_cycles/L2788_integer_spacing_carry_descent/_proof
desc: "Convergent prefix atoms, finite crossing corrections, and the original primitive-rank comparison."
tags: []
sources: []
created: 2026-10-27T13:22:00Z
updated: 2026-10-27T13:22:00Z
---

# theory/g0_cycles/L2788_integer_spacing_carry_descent/_proof

## Exact crossing formula

Put a_j=2^S_j/3^(j+1) and u_j=Z_j/3^(j+1). Their ratio across K
positions is rho=2^A/3^K>1. The sums from minus infinity therefore
converge. The fixed-point formulas, or a geometric sum over periods, give

\[
 x_j=\frac{\sum_{i<j}a_i}{3a_j},\qquad
 \bar x_j=\frac{\sum_{i<j}u_i}{3u_j}
 =\sum_{t=0}^{K-1}\omega_{j,t}x_{j-t}.
\]

The carry equation identifies u_j with the target atom
2^H_(sigma(j))/3^(sigma(j)+1). Subtracting the predecessor sets in the
source order and target order yields exactly

\[
 y_{\sigma(j)}=\bar x_j+E_j.
\]

The full integer lifts of sigma are essential. If R=max c-min c,
a crossing requires |i-j|<R, so the correction is a finite sum.

For a positive crossing put l=sigma(j)-sigma(i)>0. Since i>j,
l<=R-1. Its contribution u_i/(3u_j) equals
3^(l-1)2^(H_(sigma(j)-l)-H_(sigma(j))), and is at most (3/2)^l/3
because target exponents are at least one. Distinct crossings have
distinct target labels. Discarding negative corrections gives, for R>=1,

\[
 E_j\leq\sum_{l=1}^{R-1}\frac{(3/2)^l}{3}
       =(3/2)^{R-1}-1.
\]

For R=0 the correction is zero. In particular R<=3 gives E_j<=5/4<2.

If R=4, at most two positive crossings contribute at most
3/4+9/8=15/8. Three positive crossings must have target distances
3,2,1. The constraints (i-j)+l<=4 force their source positions to be
j+1,j+2,j+3 in that order. If any of the three intervening target
exponents is at least two, their total is at most
1/2+3/4+9/16=29/16. If all three are one, the row at j+1 has carry
c_j+4 and target label sigma(j)-3. Thus Z_(j+1)/Z_j=3^4/2^3=81/8.
A positive convolution of source exponents at most three has
Z_(j+1)/Z_j<=8, a contradiction. This proves E_j<2 in the qualified
span-four case.

## Integer spacing and strictness

The primitive source has K distinct odd integer phases. Its r-th largest
value is at most M-2r. The rearrangement inequality therefore gives
bar x_j<=M-delta_j. If the actual source ordering is used instead, the
same termwise bound gives bar x_j<=M-delta^ord_j. Rearrangement also
shows delta^ord_j>=delta_j. Under either stated guard,
y_(sigma(j))<M+2. Both y and M are odd integers by
[[theory/g0_cycles/L2787_positive_cyclic_convolution_transport/_index|L2787's full-conductor transport]],
so every target value is at most M. The automatic small-span cases use
delta_j>=0.

If any target value equals M, its deterministic forward orbit is the
source orbit. Since the source word is primitive of length K and the
target has a length-K presentation, the target word is a rotation of the
source word. Thus a nonrotation output has strictly smaller maximum.
Its actual primitive odd period divides K; the original lexicographic
rank (K,M) decreases. A smaller primitive period is independently enough
for that rank comparison, even without the guard.

Finally, all source phases exceed one: a cycle containing one is the
trivial cycle. Multiplying the source edges gives

\[
 2^A=\prod_j(3+1/x_j)<4^K.
\]

Thus A<2K. The target cannot be a repetition of the trivial odd word
(2), whose totals would satisfy A=2K. This argument uses the original
primitive traversal and never treats repeating a presentation as a
smaller cycle.

## Controls and scope

The integer spacings apply to a single whole ordinary orbit. They do
not apply to rational phases merely because those phases are distinct
and ordered. At positive forcing d the crossing formula is
y=bar x+d E, so the guard becomes d E-delta<2. Negative forcing changes
the signs and the positive-cycle argument must be reconsidered. Changing
the multiplier changes the atom ratios. No exclusion for 3x-1 or 5x+1
follows without its own supplier; the retained controls have none that
would lower the rank of their least cycle.
