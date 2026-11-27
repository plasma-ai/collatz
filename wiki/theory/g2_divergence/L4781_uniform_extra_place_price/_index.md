---
name: theory/g2_divergence/L4781_uniform_extra_place_price
title: "A generic extra-place linear price is false"
desc: "A formal power-source family with height-one interval forms earns a k log k eleven-adic gain; it refutes a generic price, not the literal supplier."
tags: []
sources: []
id: L4781
statement: |
  Proposed uniform price for formal original-power banks: there is
  a real C such that for every integer k>=1, with m=2k, N=20,
  A=805*3^(20+5m), I=2187*3^(5m),
  X_i=91080*128^(2i)*243^(m-1-2i) for 0<=i<k,
  S_j=A+I+sum_(i<j)X_i, and H=A/3^7, one has
  q_2+J_k*log_2(11)<=(1/20)*log_2(H)+12k+C.
  Here q_2=v_2(S_k), h_j=1 for j<5 and otherwise the largest
  5*11^e<=j, and J_k=v_11(S_0)+sum_(j=1)^k v_11(S_j-S_(j-h_j))-k.
  These are formal banks, without the hypothesis that the code
  (1,0)^k is a literal future of Z_20. The forms at eleven are
  I,S_0,S_j-S_(j-h_j), all of height one and determinant of
  absolute value one in the original coordinate basis.
status: refuted
tier: 0
depends_on: ["L4778"]
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:27:54Z
---

# A generic extra-place linear price is false

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4781_uniform_extra_place_price/_refutation|_refutation]]: Geometric pulse relations produce an unbounded extra-place fee without large form coefficients; the formal source does not have the asserted literal code.

***

**Standing.** Author-recorded refutation, tier 0. The exact family
has q_2=3 and J_k=k log_11(k)+O(k). Its height has logarithm
O(k), so no C exists. The same counterfamily defeats any fixed
linear coefficient and fixed logarithmic-height allowance.

The [[theory/g2_divergence/L4778_common_slope_power_bank/_index|common-slope bank supplies the coordinate product and source gap]].
These formal codes are not literal futures of their fixed source:
their total sum has only three bits of dyadic precision. Therefore
this is not a refutation of D12, W6, or L528.

## Roadmap

The displayed generic price is refuted. Its bank-only geometric
relations can be quotiented with the paid period difference in
L4778. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/_index|open continuation]] must handle those
exceptional branches before counting an extra-place gain; it
also needs coefficient-height control for source-involving
relations. Fixed-dimensional Subspace-Theorem conclusions are
not contradicted by this growing-dimensional family.

## How to verify

Read the [refutation](_refutation.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/evidence/_index|formal-vector and valuation checks]], which
explicitly distinguish this family from literal power fixtures.
