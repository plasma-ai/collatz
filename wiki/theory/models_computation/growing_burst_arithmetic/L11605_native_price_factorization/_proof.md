---
name: theory/models_computation/growing_burst_arithmetic/L11605_native_price_factorization/_proof
title: "Proof of L11605"
desc: "Complete author argument at the displayed scope."
tags: []
sources: []
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# Proof of L11605

***

The exact native updates are

    2Y_(j+1)=3Y_j+d_j,
    g_(j+1)=3g_j-2d_j.

The original affine bank gives C_(j+1)-C_j=eps_j*2^j/3^(S_j+1)>=0. Hence for each source coordinate j=b-i,

    (3/2)^L Y_j <= Y_(j+L) <= R_N*(3/2)^L Y_j.

Sum with weights |a_i| to obtain 1/R_N<=F0<=1. Endpoint transport of the annihilated g windows gives

    sum_i a_i*g_(M-i)=3^L*Gamma.

The triangle inequality gives X>=1. Finally W is the mean of n_(M-i) with positive weights |a_i|g_(M-i), so W>=mu_N. Multiplying the three displayed factors cancels F_Y,F_G and gives the exact homogeneous price.

The scope matters. Bounded W alone gives no upper bound on X. At a fixed scale, adding an unbounded multiple of a nonzero row in the joint kernel of the digit matrix and Gamma keeps Gamma fixed while B_Y grows; W remains between the finite endpoint minimum and maximum. Likewise, rational rescaling of an optimal primitive row to a fixed source value preserves the homogeneous ratio but need not preserve integrality. The retained original 27,N24 and 837799,N80 examples both have nonintegral scaled rows when moved to the canonical row's source value.

On distinct divergent prefixes, a finite bound for R_N may be consumed through L6000 only at its recorded author standing. The factorization itself is unconditional and finite. It does not show R_N tends to1: its windows include the fixed early coordinate j=1. The lower bill does not prove that all possible source-aware constructions are incapable of an upper estimate.

The positive carry is used in C monotonicity. For negative carry that inequality changes. The two native algebraic updates have the corresponding multiplier m and actual affine carry on the control maps, but those identities do not exclude their cycles. All tested 3x-1 and 5x+1 cycle examples remain in the exceptional joint-rank case.
