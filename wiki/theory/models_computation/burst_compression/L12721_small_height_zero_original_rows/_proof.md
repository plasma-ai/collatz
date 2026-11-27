---
name: theory/models_computation/burst_compression/L12721_small_height_zero_original_rows/_proof
title: "Small integral coefficients can have zero complete originals \u2014 argument"
desc: "A polynomial shift encoding gives paid ternary zero-image controls at linear cutoff."
tags: []
sources: []
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:15:00Z
---

# Small integral coefficients can have zero complete originals — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]].

The Gaussian product identity shows that W kills rows 0,...,n.
Indeed after removing the common monomial its row-i product is
product_(a=0)^n(1-Y^(a-i)). Shifting W right preserves equations
1,...,n because it uses the vanished rows 0,...,n-1. The support ends
at j+n+1<=2n-1, so the shift loses no coordinate.

At q_b,z_b put tau_b=q_b^(8n)z_b=(2/b)q_b^(8n+2). For Q the shift
identity is immediate. For P, the difference between P(SW) and tau_b P(W)
is the terminal coefficient sum proportional to Lambda_0(W), which is
zero. Thus

    (P,Q)(SW)=tau_b(P,Q)(W),
    (P,Q)((bS-2Y^(8n+2))W)=0.

This is the complete original map with its full zero-word prefix.

For W at k=j+m, its lowest exponent minus o_k is

    j+1-(j+1)m+floor((j+m)^2/4),

which is nonnegative (put u=m-j-2 to get floor(u^2/4)).
The maximum shifted degree of W is j+1-j(n-j), by inserting
deg[n+1,m]=m(n+1-m). Multiplication by Y^(8n+2) gives
8n+j+3-j(n-j). The shifted-coordinate summand also meets the lower
profile, and its upper-degree cost is smaller; hence the stated t
suffices. The triangle inequality for coefficient l1 norms gives the
height bound. At b=3, t<=8n+3 and log2 H<=n+1+log2(5); the positive
quadratic leading coefficient of Credit proves the price assertion.

The first coordinate is a nonzero monomial, so ordering by j proves
point independence. Its order is above o_j, and the later actual orders
drop too rapidly for the adaptive cone hypothesis. At n=8,j=3 the exact
cutoff is 55 and the heights are 630 and 882 for b=3 and b=5. The evidence
checks that both fully cleared original pairs are exactly zero.

This defeats inference of useful originals from small polynomial
coefficients or partially independent point vectors. It says nothing
against the existence of other paid useful directions in the same lattice.
