---
name: theory/g2_divergence/L4770_paid_two_coordinate_valuation
title: "A paid two-coordinate valuation bound"
desc: "A classical Subspace-Theorem specialization charges both parts coprime to six and closes its exceptional rational lines."
tags: []
sources: []
id: L4770
statement: |
  Assume the classical rational Subspace Theorem for the places infinity,
  two and three. For every epsilon>0 there is a real C_epsilon such that
  all nonzero integers X,Y with X+Y nonzero satisfy
  v_2(X+Y)-v_2(X) <= log_2 kappa(X)+log_2 kappa(Y)
  +epsilon*log_2 max(|X|,|Y|)+C_epsilon,
  where kappa(h)=|h|/(2^v_2(h)*3^v_3(h)).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:36:00Z
updated: 2026-10-27T20:36:00Z
---

# A paid two-coordinate valuation bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4770_paid_two_coordinate_valuation/_proof|_proof]]: The exact three-place product reduces the possible exceptions to finitely many rational slopes, each with bounded dyadic cancellation.

***

**Standing.** Author-recorded conditional proof, tier 0. The classical
Subspace Theorem is an explicit premise; its proof is not reconstructed.
No independent verification is asserted.

For nonzero integer h, put kappa(h)=|h|/(2^v_2(h)*3^v_3(h)). This is
the complete part coprime to six, not the squarefree radical. All logarithms
in the bound are base two. The constant is uniform in X and Y.

The [proof](_proof.md) uses two fixed coordinates and explicitly handles
every exceptional line. The
[[../library/corvaja_zannier_2005_height_sunit_points/subspace_theorem|imported rational Subspace-Theorem interface]]
is the only external premise; no higher-dimensional bank induction is used.

## Roadmap and verification

The stated conditional inequality has a complete author argument.
[[theory/g2_divergence/L4771_charged_periodic_power_bound/_index|The exact-power application]] retains its moving target
and reduced periodic denominator. It does not establish arbitrary-switch
separation. Read the proof and the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/periodic_targets/evidence/_index|finite product and literal-cut checks]];
the checks do not certify the external theorem or an ineffective constant.
Focused independent scrutiny remains appropriate before substantial use.
