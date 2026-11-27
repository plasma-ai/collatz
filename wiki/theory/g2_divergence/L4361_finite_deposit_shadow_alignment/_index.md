---
name: theory/g2_divergence/L4361_finite_deposit_shadow_alignment
title: "Finite-deposit shadow and uniform late alignment"
desc: "Finite total affine deposit gives a rotation shadow outside a density-zero event set and count spread at most two on every sufficiently late bank, without a return-gap bound."
tags: []
sources: []
id: L4361
statement: |
  Use the positive shortcut Collatz normalization of L4358: z_t=x_t+1,
  2^t z_t=3^O(t) z_0+E_t, c_t=E_t/3^O(t), Q_t=log_3(1+c_t),
  a_t=floor(log_3((3^O(t)+E_t)/2^t)), and O'_t=O(t)-a_t.
  Assume c_t increases to a finite c_infinity. Set rho=log_3 2,
  xi=z_0+c_infinity, beta=log_3(1+c_infinity),
  R=xi/(1+c_infinity)>1, Obar_t=ceil(t rho-beta),
  ybar_t=xi*3^Obar_t/2^t and ubar_t=floor(ybar_t).
  Then R<=ybar_t<3R. With f_t=3^O(t)2^(-t)(c_infinity-c_t),
  z_t/3^a_t=xi*3^O'_t/2^t-f_t/3^a_t and f_t/3^a_t -> 0.
  The set where (O'_t,u_t)!=(Obar_t,ubar_t) has natural density zero.
  For every K with delta=beta-Q_K<1, every t>=K and s>0 obey
  s rho-delta-1 < O'_(t+s)-O'_t < s rho+1.
  Consequently every finite bank of starts at least K has count spread
  at most two for every shift length, alignment factors in {1,3,9},
  and aligned defect entries of absolute value at most 27.
  Neither eventual equality with the shadow nor a selected-height bound
  is asserted.
status: proved
standing: stale
tier: 0
lean: Collatz.L4361.claim
depends_on: ["L4358"]
created: 2026-10-26T19:00:00Z
updated: 2026-11-06T20:43:05Z
---

# Finite-deposit shadow and uniform late alignment

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4361_finite_deposit_shadow_alignment/_proof|_proof]]: Finite total affine deposit gives a rotation shadow outside a density-zero event set and count spread at most two on every sufficiently late bank, without a return-gap bound.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination
is claimed. The declaration named in the `lean:` field,
`Collatz.L4361.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it
re-proves the clauses of L4358 it uses. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays as recorded. This is not a proof of L528.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]];
only an independent re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the stated scope.

**Dependency roles.** [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 supplies the canonical quotients, integral transport and parity aperiodicity under divergence]], which its refutation as stated leaves standing.

The application to hypothetical divergent positive Collatz orbits is
conditional on [[theory/spine_potential/L683_garcia_tal_floor/_index|L683's retained full reciprocal-sum assertion]].
That assertion is kernel-checked and author-recorded at tier 0, with
the qualifications on its card; no stronger standing is imported.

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
