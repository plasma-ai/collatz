---
name: theory/g2_divergence/L4362_adaptive_inverse_admissibility
title: "Exact inverse admissibility of adaptive residues"
desc: "The normalized quotient, clock and digit sequence with its initial positive seed uniquely reconstructs the original Collatz orbit when the residue and level tests hold."
tags: []
sources: []
id: L4362
statement: |
  Let u_t be positive integers, u_0=z_0>=2, e_t in {0,1}, and
  d_t=2u_(t+1)-3^e_t u_t. Initialize a_0=r_0=0 and w_0=1.
  Recursively set epsilon_t=(1-u_t-r_t) mod 2,
  a_(t+1)=a_t+epsilon_t-e_t,
  r_(t+1)=(3^epsilon_t r_t+1-epsilon_t-3^a_(t+1)d_t)/2,
  w_(t+1)=(3^epsilon_t w_t+1-epsilon_t)/2.
  Call the data admissible if at every step a_(t+1)>=0,
  0<=r_(t+1)<3^a_(t+1), and
  3^a_(t+1)<=w_(t+1)<3^(a_(t+1)+1).
  Such indefinitely admissible data are exactly the canonical normalized
  data of the unique positive shortcut Collatz orbit from x_0=z_0-1.
  Its original coordinate is z_t=3^a_t u_t+r_t. In particular its
  original dyadic depths and pd predicate are recoverable. The ideal
  code u=(2,3,4,2,3,5,...), e=(1,1,0,1,1,...) from beta=0,R=2
  fails admissibility at the second step, where a_2=-1.
status: proved
standing: stale
tier: 0
depends_on: ["L4358"]
created: 2026-10-26T19:00:00Z
updated: 2026-10-31T20:26:15Z
---

# Exact inverse admissibility of adaptive residues

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4362_adaptive_inverse_admissibility/_proof|_proof]]: The normalized quotient, clock and digit sequence with its initial positive seed uniquely reconstructs the original Collatz orbit when the residue and level tests hold.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination
or Lean warrant is claimed. This is not a proof of L528.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]];
only an independent re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the stated scope.

**Dependency roles.** [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 supplies the canonical quotients, integral transport and parity aperiodicity under divergence]], which its refutation as stated leaves standing.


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
