---
name: theory/g2_divergence/L4364_arbitrary_return_source_selector
title: "Source survival and cofinal odd values on arbitrary returns"
desc: "Dyadic denominator separation preserves a source on any cofinal return set; sparse minor circuits and parity aperiodicity give later odd shifted values, without a height bound."
tags: []
sources: []
id: L4364
statement: |
  Let S be an unbounded set of nonnegative integer times and f_1,...,f_r
  functions S->Z_(2), where Z_(2) is the rationals with odd denominators.
  For any integers b_t>=0, alpha_t=3^b_t/2^t is outside their rational
  span. Hence at most r+1 times support an integral relation killing
  every f_j but not alpha.
  For a positive divergent shortcut Collatz orbit with finite c_infinity,
  fix m>=1 and any cofinal allowed set of original times. On its
  sufficiently late tail choose m+2 times with successive gaps at least
  D_m=1+ceil(log_2 B_m), where
  B_m=max(3z_0,27)*27^m*(m+1)^ceil((m+1)/2).
  There is a primitive nonzero integral vector gamma, mu=0,
  max_i |gamma_i|<=B_m, whose normalized aligned values N_s vanish
  for 0<=s<=m and whose initial full source A_0 is nonzero.
  For T the latest supported time, v_2(A_0)=v_2(gamma_T)<D_m.
  Every primitive integral vector (gamma,mu) at distinct starts has
  odd normalized aligned values at arbitrarily large shifts whenever
  u_t mod 2 is not eventually periodic. In particular the sparse
  circuits have cofinally many odd N_j, j>m, with exact complete
  primitive precision T+j-v_2(gamma_T). No waiting-time or primitive-
  height estimate is asserted, and the shifted endpoints need not be pd.
status: proved
standing: stale
tier: 0
depends_on: ["L4358", "L4361", "L4350"]
created: 2026-10-26T19:00:00Z
updated: 2026-10-31T20:26:15Z
---

# Source survival and cofinal odd values on arbitrary returns

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4364_arbitrary_return_source_selector/_proof|_proof]]: Dyadic denominator separation preserves a source on any cofinal return set; sparse minor circuits and parity aperiodicity give later odd shifted values, without a height bound.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination
or Lean warrant is claimed. This is not a proof of L528.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]],
and on L4361, which is stale for the same reason; only an independent
re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the stated scope.

**Dependency roles.** [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 supplies the canonical quotients, integral transport and parity aperiodicity under divergence]], which its refutation as stated leaves standing; [[theory/g2_divergence/L4361_finite_deposit_shadow_alignment/_index|L4361 supplies constant alignment on every sufficiently late bank under finite deposits]]; [[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 supplies the maximum-clock transport and complete pullback convention]].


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
