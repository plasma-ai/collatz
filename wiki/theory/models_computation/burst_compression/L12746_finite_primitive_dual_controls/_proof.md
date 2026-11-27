---
name: theory/models_computation/burst_compression/L12746_finite_primitive_dual_controls/_proof
title: "Finite primitive dual certificates and exact endpoint controls \u2014 argument"
desc: "Complete author argument and exact scope of the stated result."
tags: []
sources: []
created: 2026-10-30T03:56:16Z
updated: 2026-10-30T03:56:16Z
---

# Finite primitive dual certificates and exact endpoint controls — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/full_spans/conventions|the common conventions]].

An interior bit epsilon_M=1 multiplies the entries i>k by q. Its difference
from the zero matrix has rank n, and its restriction to the zero kernel has
rank n. Thus only one old kernel direction survives. This is L9982. It
refutes retaining n old directions and adding one correction. It does not
refute an entirely new cheap full span, or the conjecture that only one
successive minimum becomes expensive.

Exact full saturated replacements for this SAME interior-bit word at
n=4,6,8 have largest reduced log2 F at most 0.284,0,0.030. Their two
retained independent original lifts have coefficient-price surpluses above
224,501,891 respectively. Native five is reconstructed separately and all
these pair prices are negative (below -690,-1453,-2493). There is no uniform
height theorem here; each finite replacement retains the complete prefix,
unimodular HNF, polynomial lifts and actual original pairs.

## Dual endpoint counterexamples and saturation repair

Let W be the Euclidean span of L, Pi its orthogonal projection, and let

    g_k=gcd {Z_k: Z in Lambda},
    chi_k=Pi(h^w_k e_k)/g_k.

The vector chi_k represents the primitive integer functional Z -> Z_k/g_k
on Lambda, so chi_k belongs to L*. The division by the COMPLETE coordinate
image ideal is essential. Computing g_k from a mere spanning sublattice
would not suffice.

For the right-edge ternary profiles, exact n=4,6,8 checks find dual vectors
with log2 norm -16.603,-42.708,-82.311, whereas the shortest vector in
Z Pi(e_0)+Z Pi(e_(2n)) has log2 norm -1.584,-1.740,-1.947. The latter
minima are certified by exact two-dimensional Gauss reduction, and the
former vectors have explicit integral pairings with a full saturated basis.
Thus restricting the integer ambient representative to the two endpoints
misses shorter dual vectors.

The repair divides the head character by its coordinate ideal. In those
same cases g_0=9 product_(j=1)^(n-1)(9^j-8^j), and chi_0 has exactly the
norm of the displayed short dual candidate. This is a finite equality of
norms, not a claim that the candidate is globally shortest. The explicit
terminal span above already gives a rigorous all-order lower bound for every
nonzero dual vector by pairing it with one of the spanning rows.

## Exact finite certificate coverage

The input file evidence/assets/cases.json lists all 138 labels with their complete prefixes; they represent 135 distinct order/word pairs. Reconstruct the full HNF with its unimodular transformation, then the weighted lattice and its dual. For any full dual basis, its shortest Gram--Schmidt length is a lower bound for every nonzero dual vector: use the last nonzero integral coefficient. Exact rational comparisons give C1. The exact coordinate ideals and projection diagonals give C2. This does not claim a shortest vector or infer a lower bound from a failed search.

The raw endpoint counterexamples retain a shorter integral dual vector and an exactly Gauss-reduced rank-two endpoint lattice. The reduction inequalities certify its minimum. The interior-bit rows retain their complete integral lifts and original images. Ternary surplus thresholds are checked by integer-power comparisons (>224, >501, >891 bits at n=4,6,8), and native five by the opposite strict inequalities (<-690, <-1453, <-2493).

The formula and perturbation legs replay all the finite Gaussian and terminal calibrations and the full-rank interior-bit obstruction. The latter is the already-held L9982. Every retained exact integer or rational field is compared with a fresh reconstruction. Floating logarithms are display aids only.

For the generic control, Lambda=ker(1,64,81) has all coordinate ideals one. Orthogonal projection of (0,4,5) gives squared norm 57/10658, whereas the smallest squared primitive coordinate norm is 4097/10658. Since 4*57<4097, the rank-two factor-two comparison fails outside the literal profiles even for S-unit coefficients.


## Minor-budget scope

The unweighted max-minor/gcd bound is a stronger sufficient bound, not an
equivalent form of weighted full-span affordability. Cauchy--Binet gives

    max_minor/I >= sqrt(det(A A^T)/binom(2n+1,n))/I.

For the structured word, exact lower bounds for its logarithm are
118.118,366.652,837.729,1590.117,2717.571 at n=4,6,8,10,12. The last two
already exceed the bare corresponding credits, approximately 1400 and 2012.
This rules out that bare numerical minor budget at those instances. It does
not prove cubic asymptotics, refute a bound with an unspecified O(n log n)
allowance, or prove that a useful minimum is expensive. The weighted
construction on the same words remains cheap. No asymptotic minor theorem
is retained.
