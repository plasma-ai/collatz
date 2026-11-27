---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/interior
title: "Supported interior supplier"
desc: "A complete original-rank reduction, proved volume bound and open lower product."
tags: []
sources: []
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:00Z
---

# Supported interior supplier

***

The full original map has rank two on every supported rectangle delta,...,2n-delta for 0<=delta<=floor((n-2)/2), by the shifted application of L9978 in [[theory/models_computation/burst_compression/L12748_interior_weighted_covolume/_index|the interior rank and volume proof]]. Any affordable full rational span of one such integral sublattice therefore contains an original off a fixed rational pin. No strict weakening of the full target is asserted.

No Vaaler or unexamined sharp transference statement is needed. For an r-row
3/4-LLL basis b_i, put d_i=||b_i^*||_2. The usual Lovasz inequality gives
d_j^2<=2^(i-j)d_i^2 for j<i; size reduction gives
||b_i||_2<=2^((i-1)/2)d_i. Therefore

    product_(i<=r)lambda_i(sup)<=product_i||b_i||_2
       <=2^(r(r-1)/4) Delta.

Existence and the needed LLL facts are rederived in L12744. With r=n-1,
L12748 and L12757 would give

    log2 lambda_r <= (4+1/4+log2(3)/2)n^2+O(n),

whose leading coefficient is about 5.0425, below 13.8924. Each resulting point
row has the complete integral bounded-digit lift of L12738. Original rank two
on the whole supplied span then proves the nonzero-source-integer consumer.
This is a conditional implication; L12757 has not been smuggled into the proof.

### Exact finite lower certificates

A useful finite lower bound is available without confusing LLL upper bounds
with minimum certificates. For ANY lattice basis with GS lengths d_1,...,d_r,
the wedge of i independent lattice vectors has a last nonzero integral
Pluecker coefficient in GS coordinates. Its absolute value is at least the
product of the corresponding i GS lengths, hence at least the product of
the i smallest d_j. Hadamard and ||x||_2<=sqrt(2n-1)||x||_infinity give

    product_(j<=i)lambda_j(sup)
      >=(2n-1)^(-i/2) product_(j<=i)d_(j),

where d_(j) denotes the increasing rearrangement, not an original GS index.
This argument uses the leading nonzero wedge coordinate; it does NOT assume
that individual minima are bounded by correspondingly sorted GS lengths.

The retained thirty labeled complete bases at n=8,12 represent 27 distinct profiles. Exact rational Gram-Schmidt calculations certify the proposed inequality for these inputs only. The finite checker verifies that each retained basis is the complete saturated kernel, using its canonical row HNF, before applying the exterior lower bound. A failed reduction search would not certify a negative minimum.

The coordinate-ideal spanning repair is false by [[theory/models_computation/burst_compression/L12751_priced_exterior_coordinates_span/_index|the complete exterior counterexample]]. A constant word also refutes the content-free product bound: the Gaussian directions give product_(i=1)^(n-2)lambda_i <=2^(n(n-2))9^(-n(n^2-1)/6+n-1), which decays cubically. The content g cannot be dropped. The mask28454158366 at n=12 has g=17 and a very short direction from its long constant block; a small-content heuristic cannot replace the complete product bound.
