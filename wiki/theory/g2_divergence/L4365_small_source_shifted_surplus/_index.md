---
name: theory/g2_divergence/L4365_small_source_shifted_surplus
title: "Small source bounds every shifted primitive surplus"
desc: "A small normalized source gives an upper bound on actual all-content surplus at every nonzero shift; long unit-coefficient repeated windows therefore cannot be a supplier."
tags: []
sources: []
id: L4365
statement: |
  Use L13250's normalized maximum-clock forms at fixed starts, with mu=0
  and N_0=0. Write their complete initial source as A_0=2^T S.
  At any nonzero shifted value N_j, remove the entire gcd from the
  pair (A_j,B_j); let nu be its exact evaluation precision and H its
  coefficient l1 height. If 3z_0|S|<1, then
  nu-log_2 H <= -log_2(1-3z_0|S|).
  This bound holds simultaneously at every nonzero shift, without
  assuming earlier shifted values vanish. If c_t -> c_infinity<infinity,
  any two starts with m equal normalized clock increments satisfy
  |alpha_t-alpha_u| -> 0 uniformly as m -> infinity, where
  alpha_t=3^O'(t)/2^t. More precisely, for k=floor(m/2) and l=m-k,
  |log_3(alpha_t/alpha_u)|<=beta-Q_k+G_l,
  where beta=log_3(1+c_infinity) and G_l is the largest circular gap
  among {s log_3(2) mod 1:0<=s<=l}. Consequently the relations
  (gamma,mu)=((1,-1),0) on identical length-m normalized windows
  have limsup primitive surplus at most zero at every choice of
  nonzero shifted images. This does not cover non-scalar weighted
  changes of the image direction.
status: proved
standing: stale
tier: 0
depends_on: ["L4358", "L4361", "L13250"]
created: 2026-10-26T19:00:00Z
updated: 2026-10-31T22:10:48Z
---

# Small source bounds every shifted primitive surplus

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4365_small_source_shifted_surplus/_proof|_proof]]: A small normalized source gives an upper bound on actual all-content surplus at every nonzero shift; long unit-coefficient repeated windows therefore cannot be a supplier.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination
or Lean warrant is claimed. This is not a proof of L528.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]],
and on L4361, which is stale for the same reason; only an independent
re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the stated scope.

**Dependency roles.** [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 supplies the canonical quotients, integral transport and parity aperiodicity under divergence]], which its refutation as stated leaves standing; [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250 defines the normalized maximum-clock forms and transport that the statement uses]]; [[theory/g2_divergence/L4361_finite_deposit_shadow_alignment/_index|L4361 supplies constant alignment on every sufficiently late bank under finite deposits]].


The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/return_images|return-image analysis explains the application and the remaining primitive-height gap]].

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page states the finite inputs, arithmetic and limitations]].
Infinite conclusions rest on the written argument, not the finite checks.

## Roadmap

The proposition is proved at author standing. A uniform primitive-height
estimate using the original bounded-depth pd condition remains open.

Lifting the stale mark needs an independent re-verification of the whole
card, with L4358's clauses taken from
[[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]],
once L4361 is re-verified.
