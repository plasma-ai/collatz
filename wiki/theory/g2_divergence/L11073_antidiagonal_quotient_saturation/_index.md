---
name: theory/g2_divergence/L11073_antidiagonal_quotient_saturation
title: "Primitive saturation split between the source image and its kernel"
desc: "Exact author result with a complete argument and its source-price scope."
tags: []
sources: []
id: L11073
statement: |
  For the ordinary binary path of L11065 and integers h,K>=0, let Lambda
  be its degree-h integer contact lattice, ell=h+K+1, q=a^h B(b/a)
  and u=S_(h+1)/b^K.
  If the image I={(q,u):B in Lambda} has rank two, its index in Z^2 is
  M*t0*gq, where gq generates q(Lambda) and t0 generates the parameter
  t=-u/M on Lambda intersect ker q. For a genuine integer degree-(h,h+1) Pade
  pair at contact ell=2h+1 with determinant kappa*X^(2h+1), kappa nonzero,
  and 1<=m<=h, the shifted integer bank at degree h+m has image index
  M*abs(kappa) in Z^2. Its complete saturation index splits exactly as
  the product of its image index in I and its index in the double-zero
  kernel. In particular the quotient gain is abs(kappa)/(t0*gq), at most
  abs(kappa), independent of m on this fixed-contact antidiagonal.
status: proved
tier: 0
depends_on: ["L11065", "L11071"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:44:45Z
---

# Primitive saturation split between the source image and its kernel

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11073_antidiagonal_quotient_saturation/_proof|_proof]]: Complete author argument with its hypotheses, contents and scope.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/L11065_complete_weighted_source_price/_index|L11065 supplies the complete source price and integer consumer]]; [[theory/g2_divergence/L11071_evaluation_kernel_charge/_index|L11071 supplies the evaluation-zero integer charge]].

**How to verify.** Read the [complete argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/evidence/_index|exact finite evidence]] checks the stated constructions and witnesses. Finite checks do not certify an infinite source-selection theorem.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/_index|source-class price sketch]] retains the same-source quantitative gap, all three literal exclusions and unrestricted H2 coverage.

## Roadmap

The stated result is closed at author standing. The consuming sketch records the separate unresolved supplier.
