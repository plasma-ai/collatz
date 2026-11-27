---
name: theory/g2_divergence/L4770_paid_two_coordinate_valuation/_proof
title: "Proof of the paid two-coordinate bound"
desc: "The exact three-place product reduces the possible exceptions to finitely many rational slopes, each with bounded dyadic cancellation."
tags: []
sources: []
created: 2026-10-27T20:36:00Z
updated: 2026-10-27T20:36:00Z
---

# Proof of the paid two-coordinate bound

***

For a nonzero integer h define

    kappa(h)=|h|/(2^v2(h) 3^v3(h)).

This is the part coprime to six, not the squarefree radical.

**Moving-target lemma.** For every epsilon>0 there is C_epsilon such that
all nonzero integers X,Y with X+Y nonzero satisfy

    v2(X+Y)-v2(X)
      <=log2 kappa(X)+log2 kappa(Y)
        +epsilon log2 max(|X|,|Y|)+C_epsilon.                 (MT)

The constant is uniform in both integers. If Y=0, its needed consequence
is immediate and the expression kappa(Y) is not used.

**Proof.** If v2(X) differs from v2(Y), the left side is at most zero.
Otherwise divide both integers by their common two-power. It suffices to
treat odd X,Y; this changes neither kappa and only decreases the height
on the right. Let g=gcd(X,Y)>0, P=(X/g,Y/g), and H=max(|X|,|Y|)/g.
Use coordinate forms at infinity and three, and (X+Y,Y) at two. These are
fixed independent rational forms. The normalized product is exactly

    kappa(X) kappa(Y) / kappa(g)^2 * 2^(-v2(X+Y)) / H^2.   (MT1)

Here X,Y denote the odd pair after the initial division. The valuation
in the formula is unchanged by division by the odd g. If the asserted
bound fails with zero constant, this product is less than H^(-2-epsilon),
because H<=max(|X|,|Y|). The classical Subspace Theorem puts all such
primitive points in finitely many rational lines. A line with X nonzero
has Y=cX for a fixed rational c. The line c=-1 is excluded by X+Y nonzero;
on every other line v2(X+Y)=v2(1+c), since X is odd. Those finitely many
values are bounded and absorbed in C_epsilon. Restore the common
two-power to obtain (MT). This also explains explicitly why there is no
uniformity-in-arity or unbounded exceptional-hyperplane induction here.

The premise is the
[[../library/corvaja_zannier_2005_height_sunit_points/subspace_theorem|classical rational Subspace Theorem at infinity, two and three]].
Its proof is not reconstructed. The forms and their dimension are fixed.
No solution-count estimate is converted to a height estimate, and no
uniform higher-dimensional exceptional-space bound is assumed.

The nonvanishing hypothesis is essential: the signed Collatz fixed point
z=4 produces a zero sum in the periodic application. The analogous
two-coordinate statement at the places infinity, two and five is compatible
with the five-map control; this arithmetic lemma alone is not a
Collatz-specific orbit exclusion.
