---
name: theory/g2_divergence/L11081_value_zero_source_erasure
title: "Value-zero charges are already determined by finite words"
desc: "An exact author result with its full primitive content and source scope."
tags: []
sources: []
id: L11081
statement: |
  Fix a finite parity word of length N>=h+K+1, odd g>=3 and
  sign in {-1,1}. Force its affine branches from a variable seed z,
  with y_t(z)=(g^O(t)*z+C_t)/2^t. For every integer weighted-contact
  vector beta of L11076, its charge is
  u(z)=(q*z+c_beta)/2^(h+K+1),
  c_beta=sum_i beta_i*2^i*C_(h+1-i). If q=0, this is an integer
  independent of z, including at nonintegral rational shadows. Hence
  every nonzero value-zero charge has Abel price at least one on every
  finite word. Bounded formal pd depth, nonperiodicity and positive
  forced real growth alone do not force that price below one: the
  Thue-Morse coding by 110 and 101 is a counterexample with unbounded
  nonzero Delta-X normal orders. No infinite ordinary integer
  realization of that tape is asserted.
status: proved
tier: 0
depends_on: ["L11076", "L11077", "L11080"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:09:13Z
---

# Value-zero charges are already determined by finite words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11081_value_zero_source_erasure/_proof|_proof]]: The complete author argument and its exact limits.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/L11076_variable_multiplier_source_price/_index|L11076 supplies actual weighted transport and the midpoint price]]. [[theory/g2_divergence/L11077_full_tape_normal_source_classes/_index|L11077 supplies the nonrationality and normal-index argument]]. [[theory/g2_divergence/L11080_value_zero_normal_abel_price/_index|L11080 supplies the value-zero Abel identity and normal classes]].

**How to verify.** Read the [complete argument](_proof.md) and run the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|exact finite evidence]]. The evidence checks finite identities and witnesses; the displayed infinite deductions require the written proof.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/_index|selected-source price sketch]] retains the missing ordinary-source inequality, all three literal exclusions and unrestricted-H2 coverage.

## Roadmap

The stated result is closed at author standing. Its consuming infinite supplier remains open.
