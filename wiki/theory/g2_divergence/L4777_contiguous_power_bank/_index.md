---
name: theory/g2_divergence/L4777_contiguous_power_bank
title: "Contiguous grouping of the original-power bank"
desc: "Every contiguous switch grouping retains the primitive product, and a literal power witness improves the adjacent-only optimum."
tags: []
sources: []
id: L4777
statement: |
  Use the ordinary-power hypotheses and switch terms B_1,...,B_l of
  L4775, with S={infinity,2,3,11}. Let kappa_S(x) be the positive
  part of x coprime to 2,3,11. For each partition of the switch
  list into nonempty contiguous intervals I, put G_I=sum_(i in I)B_i.
  Every G_I is nonzero and retains the first two-valuation and last
  three-valuation of its interval. If there are h groups, keeping
  source and initial term separate gives a primitive vector with
  H<=7*3^(N+O) and normalized product
  7*product_I kappa_S(G_I)*2^(-q)/H^(h+2), for the forms of L4775.
  The minimum Psi_6 of sum_I(6+log_2(kappa_S(G_I))) is at most
  Phi_6. It is strictly smaller for the accepted literal word
  2323332 at the fixed admissible exponent N=1495875590:
  2^Phi_6=262144 and 2^Psi_6=189632.
status: proved
tier: 0
depends_on: ["L4775"]
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:27:54Z
---

# Contiguous grouping of the original-power bank

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4777_contiguous_power_bank/_proof|_proof]]: Opposite strict valuation orders survive contiguous sums; an exact ordinary exponent realizes a cheaper full merger.

***

**Standing.** Elementary author-recorded proof, tier 0.
[[theory/g2_divergence/L4775_paid_switch_matching/_index|L4775 supplies the switch terms, primitive normalization and adjacent functional Phi_6]].
Here every contiguous interval is allowed; its entire outside-S core is paid.
For an empty switch list the sole partition has no groups and Psi_6=0.

## Roadmap

The instrument and strict improvement are proved. Optimizing a representation
does not bound its precision. An inequality with Psi_6 in place of Phi_6
would imply W6, but is stronger and remains open. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/_index|common-slope construction]] pursues the source-sensitive
arithmetic price and its exceptional relations.

## How to verify

Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/evidence/_index|exact evidence for the literal witness and both nonpowers]].
