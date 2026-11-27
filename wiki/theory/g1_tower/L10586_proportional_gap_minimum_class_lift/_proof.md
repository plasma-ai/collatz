---
name: theory/g1_tower/L10586_proportional_gap_minimum_class_lift/_proof
desc: "A complete homogeneous basis and exact minimum-class witness separate the real layer distance from the integral representative price."
tags: []
sources: []
created: '2026-10-30T00:00:00Z'
updated: '2026-10-30T00:00:00Z'
---

# theory/g1_tower/L10586_proportional_gap_minimum_class_lift/_proof

***

Let P be the complete primitive 103-by-1280 coefficient basis at
h=6,a=3,d=15,g=36 from
[[theory/g1_tower/L10583_proportional_gap_full_flat_price/_index|the full flat-lattice certificate]].
Let c be its scalar constant column. Its entries have gcd k=10*3^18.
An integer unimodular Hermite transform T gives

    Tc=(k,0,...,0)^T.

The last 102 rows of T generate the entire integer kernel of c.
Reduce this small coefficient lattice by an integer unimodular basis
change and multiply by P, obtaining a complete homogeneous basis N.
The checker verifies both transformations, the constant kernel, all
source identities and the original coefficient metric. Exact integer
squares give

    max_i ||N_i||_1 < 2^192,
    max_i ||N_i||_2^2 < 2^374,
    51^2 max_i ||N_i||_2^2 < 2^386.

[[theory/g1_tower/L10585_proportional_gap_homogeneous_covering/_index|The homogeneous covering bound]]
therefore gives mu(L0)<2^193. Its full rational span, rather than an
unpaid saturation, is the relevant input.

Put G=PP^T. The least-norm real preimage x of scalar constant 1 has

    ||x||^2=1/(c^T G^-1 c).

At 4096-bit Arb precision the inverse Gram calculation rigorously
encloses 2^4<||x||^2<2^6 and 2^68<k^2||x||^2<2^70. Thus
2^34<k||x||<2^35. Numerically log2||x|| is approximately 2.37.
This real distance is compatible with the much larger integer-vector
lower bound of L10583; it is not a free integral lift.

For the actual minimum-class construction, let v be the first row of
TP. It is an exact integer representative of k. Its projection onto
span(N) has coefficient row

    alpha=v N^T (NN^T)^-1.

Round the entries of alpha to integers and subtract that integer
combination of N from v. The result retains the minimum scalar
constant k. The entire resulting input is retained at
`wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/assets/covering/minimum_class_h6_d15_g36.json`.
The proof of the bound uses this exact witness, not an assumption about
the quality of a lattice-reduction algorithm.

The checker substitutes its 1280 integer coefficients into all five
[[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|formal source equations]],
checks F(0)=k and coefficients 1 through 35 equal to zero, and checks
the exact inequalities

    H<2^192,  ||U||_2^2<2^374.

Multiplication of both scalar evaluations by the ENTIRE factor
2*3^508 from
[[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_index|the original normalization]]
gives integers. Divide their complete gcd. The resulting pair has
one-norm bit-height 966 and value at the original bank of valuation
816. A 4096-bit bank residue determines that valuation exactly because
the residue has valuation below 4096. The primitive margin is -150.
The exact sum of absolute scalar-tail coefficients is at least |k|,
so constant-tail dominance fails for this witness.

The input equations are unchanged when eta is negated; the numerator
and bank change sign. No a=5 lattice price is inferred. This finite
minimum-class upper bound is distinct from the better any-nonzero-class
input upper bound of L10583, and neither supplies a cofinal estimate.
The same fixed positive integer bank remains the downstream consumer's
necessary integrality hypothesis.
