---
name: theory/models_computation/burst_compression/L12107_unimodular_profile_boundary_charts
title: "Unimodular charts at both profile boundaries"
desc: "Both boundary lattices have explicit small integral bases and uniformly bounded formal lifts, without exact joint closure."
tags: []
sources: []
id: L12107
statement: |
  For every binary word and n>=2, normalize each row of T by its minimum o_k+Phi(i-k). The bottom zero-exponent matrix has a determinant-one minor in columns 2,4,...,2n. Normalize instead by the maximum s_k+Phi(i-k), reverse the rows, and use X=Y^(-1); the top zero-exponent matrix has a determinant-one minor in columns 0,2,...,2n-2. Both inverse minors have entries in {0,1,-1}, and both integral boundary kernels have free-coordinate identity bases with entries of magnitude at most two. Each basis vector has an integral formal lift whose coordinate coefficient-l1 height through relative order L>=0 is at most 4*16^(L+n). Finite polynomial closure within both coordinate profiles is not asserted.
status: proved
tier: 0
lean: Collatz.L12107.claim
depends_on: []
created: 2026-10-29T08:30:00Z
updated: 2026-11-25T01:24:40Z
---

# Unimodular charts at both profile boundaries

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12107_unimodular_profile_boundary_charts/_proof|_proof]]: Exact author argument with the original-pair scope and controls.

***

The [argument](_proof.md) is author-recorded at tier 0. No independent review or whole-pillar conclusion is asserted. The declaration named in the `lean:` field, `Collatz.L12107.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); it states both charts in full, the weighted height estimate included, and proves them without importing another claim. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the card stays author-recorded (tier 0).

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|The conventions]] define the exact coefficient body and complete original pairs. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/evidence/_index|Executable evidence]] reconstructs the finite witnesses and checks every retained equation; it does not certify the infinite argument.

## Roadmap

The stated result is closed at its recorded scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/_index|The supplier sketch]] retains the general degree, integral-height, original-image and coverage gaps.
