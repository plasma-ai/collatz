---
name: theory/models_computation/burst_compression/L9979_native_content_original_pair_price/_proof
title: "Exact native content and coordinate-sensitive original-pair pricing \u2014 argument"
desc: "Exact author argument, with its mathematical scope and controls."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-31T21:28:12Z
---

# Exact native content and coordinate-sensitive original-pair pricing — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed-word conventions]].

For a nonzero actual integral row r in the kernel of the rectangle (M,d,n), put

    e_j=j(j-1)+2C_j+5j,
    E_r=max_(r_k!=0) [(2M+5)k+e_(M-k)-v3(r_k)],
    W_r=min_(r_k!=0) [v2(r_k)+3Mk
                 +3 binom(M+n+1-k,2)+3C_(M+n+1-k)
                 +7(M+n+1)].                       (RP)

Then

    A_r=3^E_r P_r(z), B_r=3^E_r Q_r(z)

are integers and v2(B_r F_2-A_r)>=W_r. Here P_r,Q_r are the actual
original polynomials built from r. Relative to the previous pair at
3^E, this is exact division by 3^(E-E_r) when E_r<=E, or a charged
multiplication otherwise. In every finite test this division is checked
on both full original integers. It is not deletion of an evaluation
image index. The coefficient row r and all of its module constraints
remain unchanged; nonzero rational rescaling of each image pair preserves
the family's image rank.

Proof of integrality: in a column k, the largest prefix denominator is
3^((2M+5)k+e_(M-k)), since e_j is increasing. Each term is therefore
integral after the stated native-three scaling and the known factor in
r_k. The Q column has no larger denominator. The precision proof is the
tail proof of L9978, retaining v2(r_k) and the actual prefix count. Every
later tail coefficient has at least this valuation. Native-three
division is a two-adic unit, so it loses no two-adic precision.

For a polynomial row R, D=deg R, r=9^D R(q), let H be the largest
coordinate coefficient-l1 norm and put

    m_R=min_(R_k!=0) [ord_Y(R_k)+Mk].

The complete real height obeys

    max(|A_r|,|B_r|)<=5 H 3^(E_r+2D) q^m_R.          (RH)

Indeed |R_k(q)|<=H q^ord(R_k); multiply by t^k and sum the geometric
z^k weights, then bound the rational prefix by 1/(1-z). The factor
9^D has been retained explicitly as 3^(2D). This is an actual
coordinate-aware height bound, not a bound inferred from saturation.
Large input coefficients, including the retained expensive-lift K, are
still charged through H.

The same integer calculation applies at an odd multiplier b with q=8/b^2, z=128/b^5, E_r defined using v_b for b prime, and b^E_r in place of 3^E_r. It gives no positive surplus at multiplier five merely from integrality. The factor b^(2D) must remain in the price. Row-specific multiplication or division by a nonzero rational scalar preserves image rank, but every common factor used for integrality is proved explicitly.
