---
name: theory/g2_divergence/L1015_order_image_odd_saturation/_proof
title: Proof of complete order images and odd scalar saturation
desc: |
  L1015: evaluated order modules have a rank-one degree threshold; a
  rank-two image of odd index becomes the whole seed lattice after odd
  content division. Neither fact supplies a height bound.
tags: []
sources: []
created: 2026-10-24T21:23:56Z
updated: 2026-10-24T21:23:56Z
---

# Proof of complete order images and odd scalar saturation

***

Use the conventions of [[theory/g2_divergence/L1015_order_image_odd_saturation/_index|the statement]].

The two-adic substitution X=2 is legitimate: all coefficients of
P,Q and F have only odd denominators, so each order-M tail term has
valuation at least M and the tail converges. Since F(2)=-nu,
`Q(2)nu+P(2)` is divisible by 2^M. This proves containment in
Lambda_M, directly and without a premise about nu's arithmetic type.

For two order pairs, `PQ'-P'Q` is divisible by X^M. Its degree is
at most p+q. If p+q<M, this polynomial is zero, so its evaluation
is the determinant of two collinear pairs. All pairs in Gamma are
therefore collinear. At p+q=M the determinant may be a nonzero
multiple of X^M; rank two is then possible.

## Computing the full image

Put `G=3^O_M F mod X^M`, an integer polynomial. The coefficient
vector of Q_0 must solve the homogeneous integer equations

```text
sum_i (Q_0)_i G_(k-i)=0,        p<k<M.                (1)
```

Each integer kernel vector defines
`P_0=(Q_0 G) mod X^(p+1)`. The integral pairs
`(3^O_M Q_0(2),P_0(2))` are valid order images. The complete image
Gamma is the 3-saturation of their integer span. Indeed, multiplying
any R-coefficient pair by a sufficiently large power of three makes
it of this form, and every 3-saturation step corresponds to division
of both polynomials by three. Keeping the evaluated pair integral is
exactly the intersection with Z^2. Successive unimodular gcd
eliminations produce the saturated integer kernel in (1); ordinary
integer image reduction followed by 3-saturation therefore computes
the full image; zero-evaluation directions contribute no image vector.

## Odd saturation

Let `G_0=Lambda_M/Gamma`, a finite abelian group of order J. If an
odd c satisfies cv in Gamma, then cv in Lambda_M and the congruence
for v follows because c is a two-adic unit. Thus Gamma^odd is still
inside Lambda_M. Its quotient by Gamma is the subgroup of G_0
killed by some odd integer, namely its odd-primary subgroup of order
j. Hence `[Lambda_M:Gamma^odd]=2^e`. The remaining quotient has
order 2^e, so multiplication by 2^e kills every element. This proves
`2^e Lambda_M subset Gamma^odd` and the asserted equality when e=0.

More concretely, multiplication by J kills every element of G_0.
For any v in Lambda_M, Jv lies in Gamma. In the order-module case
choose its R-polynomial lift and clear denominators by 3^k. This
gives integer polynomials evaluated at `3^k Jv`. If J is odd, division
by this entire scalar loses no dyadic precision. If its 2-part is
nontrivial, that many factors of two must be charged. Large polynomial
coefficients are allowed by this argument; no small-height conclusion
has been inserted into it. ∎
