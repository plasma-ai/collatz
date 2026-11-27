---
name: theory/models_computation/burst_compression/L12744_primitive_coordinate_dual_span_criterion/_proof
title: "Primitive coordinate dual bounds supply an affordable full span \u2014 argument"
desc: "Complete author argument and exact scope of the stated result."
tags: []
sources: []
created: 2026-10-30T03:56:16Z
updated: 2026-10-30T03:56:16Z
---

# Primitive coordinate dual bounds supply an affordable full span — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/full_spans/conventions|the common conventions]].

Use the profile conventions of L12738: n>=2, M=8n, h=9, q=8/h,
Lambda=ker A intersect Z^(2n+1), w_k=s_k-o_k,
F(Z)=max_k |Z_k|/h^w_k. Let L=Lambda diag(h^-w_k), of rank r=n+1.

The full ORIGINAL image has rank two by L9978's zero-block argument.
The gcd of A's maximal minors concerns the image of A, not the rank of
Omega. If r independent integral rows have F<=B(n), their rational span
is the whole point kernel; hence two original images are independent.
An integral basis of Lambda is unnecessary for this implication.

For one fixed rational F_2(z)=u/v, let ell(Z)=v A_original-u B_original.
It is a nonzero integer linear form on Lambda, since Omega has rank two.
L12738 and L9978 give

    v2(ell(Z)) >= W0+v2(v),
    |ell(Z)| <= (|u|+|v|) 5 F(Z) 3^E q^(n^2).

Thus a bound log2 B(n)<=c n^2+O(n log n), with
c<118.5-66 log2(3), forces ell=0 on all supplied rows at sufficiently
large orders. It cannot vanish on a full span. This proves the conditional
supplier implication. Cutoff-zero integral polynomial lifts cost at most
F+4n^2 by L12738; all original denominators are retained.

The formal tail congruence holds for every binary word. Replacing F_2(z)
by the same ordinary rational u/v uses the actual unchanged eligible source.
For increasing ramps m_j=j+1+epsilon_j, L4467's product is exactly
q^(binom(j,2)+C_j) z^j. Signed three has pin 1-b_0; its periodic cycles
do not supply these increasing ramps. Neither the lattice nor the congruence
alone distinguishes ordinary sources from arbitrary two-adic words.

## The primitive-coordinate criterion

Put m_coord=min_k ||chi_k||_2 and w_max=floor(n^2/2). Two sufficient,
profile-specific statements are

    (C1) lambda_1(L*) >= 2^(-n) m_coord;
    (C2) m_coord >= 2^(-n) 9^(-w_max).

C1 says that mixing primitive coordinate characters cannot hide a much
shorter integer character. C2 prices the COMPLETE coordinate projection
ideals together with the real projections. Neither follows from rational
rank, a small determinant, or an endpoint-only computation.

These two bounds imply the required full-span supplier using an elementary
LLL estimate, so no unexamined sharp transference theorem is needed. For a
3/4-LLL-reduced basis b_1,...,b_r of L, the dual vector
b_r*/||b_r*||^2 has norm 1/||b_r*||. Thus

    ||b_r*|| <= 1/lambda_1(L*).

Size reduction gives |mu_ij|<=1/2, and the 3/4 Lovasz condition gives
||b_(i+1)*||^2>=||b_i*||^2/2. Summing the orthogonal components proves
||b_i||^2<=2^(r-1)||b_r*||^2 for every i.

For existence, clear the common rational profile scale to start with an
integer basis. Nearest-integer size reductions preserve the lattice. At an
adjacent swap where the Lovasz condition fails, the product of the Gram
determinants of all nonempty basis prefixes decreases by a factor below3/4;
the other prefix determinants are unchanged. This product is a positive
integer. Hence finitely many swaps suffice, and size reduction between swaps
terminates. Rescale to the original lattice. This proves the reduction
property used here without an external sharp transference bound.
Therefore C1 and C2 yield a full span with

    F <= 2^(5n/2) 9^w_max.

Its quadratic price log2(3)n^2 is paid by the ternary consumer. The LLL
estimate is only a deduction from C1/C2, not their proof.

First tests certify C1 and C2 for 135 distinct profiles at n=4,6,8: the zero,
structured, terminal-double-bit, every single-bit word, and seeded random
words. There are 138 labeled cases because three labels repeat a word.
For a full dual basis, every nonzero dual vector has norm at least the
smallest Gram--Schmidt length (use its last nonzero integral coefficient).
Exact rational Gram--Schmidt lower bounds, not an unsuccessful shortest-vector
search, certify C1 in these tests. The same runs retain exact squared
coordinate norms for C2. The largest observed coordinate-to-candidate ratios
have binary logarithms 1.860,2.831,3.438. No finite test establishes either
universal lemma or any actual-H2 acquisition.

A generic lattice theorem cannot prove C1. For Lambda=ker(1,64,81) in Z^3
with no profile weights, all coordinate ideals are one. The smallest
squared coordinate projection is 4097/10658. But projection of (0,4,5)
is a dual vector of squared norm 57/10658. Thus even the rank-two factor-two
analogue fails, since 4*57<4097. These coefficients are S-units. The literal
quadratic exponents and the coupled binary prefix, beyond prime support,
must enter any proof for the target profiles.
