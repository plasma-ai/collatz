---
name: theory/g2_divergence/L4363_aligned_residue_correction
title: "Complete residue correction between aligned forms"
desc: "Raw and adaptively aligned forms differ by an explicit residue constant; matching levels preserves the full pair, while shallow pd cuts need not cancel the correction."
tags: []
sources: []
id: L4363
statement: |
  Use L4358's normalization and finite distinct starts t_i, T=max t_i,
  with integral c_i. Put C_i(s)=O(t_i+s)-O(t_i),
  C'_i(s)=O'(t_i+s)-O'(t_i), Omega_s=max_i C_i(s),
  Omega'_s=max_i C'_i(s), gamma_i=c_i 3^a_(t_i),
  and mu=sum_i c_i r_(t_i). Let F_al,s be the full polynomial for
  sum_i c_i 3^(Omega_s-C_i(s)) z_(t_i+s), and F_ad,s that for
  sum_i gamma_i 3^(Omega'_s-C'_i(s)) u_(t_i+s)+mu,
  both after multiplication by 2^(T+s). Then
  F_ad,s=3^(Omega'_s-Omega_s)F_al,s+2^(T+s)K_s, where
  K_s=mu-sum_i c_i 3^(Omega'_s-C_i(s))r_(t_i+s).
  The coefficients of both complete polynomials are integers, although
  the displayed comparison factor and K_s can be rational with odd
  denominators. If the common source direction is nonzero, the two
  polynomials are proportional if and only if K_s=0.
  Rematching the coefficients and constant at each shifted level instead
  recovers exactly the unaligned raw sum and its unchanged primitive pair.
  Original shallow pd membership does not imply K_s=0.
status: proved
standing: stale
tier: 0
depends_on: ["L4358", "L4350"]
created: 2026-10-26T19:00:00Z
updated: 2026-10-31T20:26:15Z
---

# Complete residue correction between aligned forms

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4363_aligned_residue_correction/_proof|_proof]]: Raw and adaptively aligned forms differ by an explicit residue constant; matching levels preserves the full pair, while shallow pd cuts need not cancel the correction.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination
or Lean warrant is claimed. This is not a proof of L528.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]];
only an independent re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the stated scope.

**Dependency roles.** [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 supplies the canonical quotients, integral transport and parity aperiodicity under divergence]], which its refutation as stated leaves standing; [[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 supplies the maximum-clock transport and complete pullback convention]].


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
[[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]].
