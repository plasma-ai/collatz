---
name: theory/g1_tower/L3836_same_sign_split_budget/_proof
desc: Proof and scope of L3836.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:30:00Z
---

# theory/g1_tower/L3836_same_sign_split_budget/_proof

***

All logarithms are base two. For a nonzero integer zero relation x,
let g be its full gcd, H=max_i |x_i/g|, W=product_i out_q(x_i/g), and
Phi=log(H/W), where out_q removes factors two and q. We write R=H/W.
Nondegenerate means that no nonempty proper subsum vanishes.

Put a=t/q^h. The new coordinates a and a(q^h-1) have the same sign
as t. Thus M'<=M and neither is zero. At any prime outside {2,q},
the common valuation is unchanged because q^h is a unit and one
piece is a. The common dyadic valuation is unchanged for the same
reason. Only the common q valuation can fall, by r with 0<=r<=h.
The outside parts of the two new coordinates are c and
c out_q(q^h-1). Taking the ratio of the complete primitive H/W values
therefore gives

    R'/R=(M'/M)q^r / [(c/d)out_q(q^h-1)].            (1)

This proof does not discard the endpoint, signs, or original ancestry.
It remains valid if the relation is degenerate, although the arithmetic
upper theorem would then need separate nondegeneracy checks.

Since c/d>=1 and out_q(q^h-1)>=1, the sum of gains is at most
log2(q) times the total common-phase drop, hence at most log2(q)P.
For the second bound use

    v2(q^h-1)<=2+log h,
    -log(1-q^(-h))<1.

For q=3 these follow from v2(3^h-1)=1 for odd h and
2+v2(h) for even h; for q=5 the values are 2 and 2+v2(h).
They give log out_q(q^h-1)>=h log2(q)-3-log h.
Let T be the sum of the s chosen phase drops. Sum (1), use
sum r<=min(P,T), and apply the arithmetic-geometric mean inequality:

    total gain <= 3s+s log(T/s)-log2(q)(T-P)_+.

Here T>=s. Below P this bound increases with T. Above max(P,s)
its derivative is at most 1/ln(2)-log2(q)<0. Its maximum is therefore
bounded by s(3+log^+(P/s)). When P=O(N) and s=o(N),
(s/N)log^+(P/s) tends to zero. If P=o(N), the first bound already
suffices with no condition on the number of splits.

The example (27,9,-36) -> (27,1,8,-36) gains log2(9), consistent
with the formula. Thus even a paid same-sign split need not decrease
Phi. What is controlled is its total available common-phase gain.
