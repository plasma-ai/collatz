---
name: theory/g2_divergence/L4391_fixed_source_surplus
title: "Complete surplus bound in a fixed source fiber"
desc: "Keeping a bounded source while adding source-null corrections forces surplus to zero in the stated regime; varying the source repairs only this limitation."
tags: []
sources: []
id: L4391
statement: |
  Let z_0>=1 be an integer, q odd, integer S>=0, A a nonzero integer,
  B=2^S q-z_0 A, g=gcd(A,B), (a,b)=(A/g,B/g),
  nu=v_2(a z_0+b), H=|a|+|b|, and epsilon=(z_0-1)|A|/2^S<1.
  If nu>0, then nu-log_2 H<=-log_2(1-epsilon); if nu=0 the surplus
  is at most zero. For actual canonical bank sources kept equal to that
  of a uniformly bounded-l1 sum-zero base vector at refinement h, this
  upper bound tends to zero whenever m-h log_2 3 tends to infinity,
  where S=T+m. Arbitrary source-null corrections cannot improve this bound.
  Any fixed positive surplus delta requires
  (z_0-1)|A|/2^(T+m)>=1-2^(-delta).
status: proved
standing: stale
tier: 0
depends_on: ['L4358']
created: 2026-10-27T11:13:00Z
updated: 2026-12-04T02:10:50Z
---

# Complete surplus bound in a fixed source fiber

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4391_fixed_source_surplus/_proof|_proof]]: Keeping a bounded source while adding source-null corrections forces surplus to zero in the stated regime; varying the source repairs only this limitation.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent verification or Lean warrant is claimed. L528 remains open. It is stale because it rests on [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]]; only an independent re-verification of the whole card lifts the mark.

**Dependency roles.** [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358]] supplies the actual column bound for the fixed-source corollary, which its refutation as stated leaves standing.

The [proof](_proof.md) includes the exact scope and controls.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch records what remains necessary for L528]].

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the finite domains and arithmetic model]].
The infinite conclusions use the written deductions, not the samples.

## Roadmap

The stated fixed-source bound is complete at author standing.
[[theory/g2_divergence/L4394_fixed_refinement_pd_completion/_index|L4394 supplies actual pd odd-next classes with critical full height]].
The source-varying primitive-height saving remains open.

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]].

- [ ] The fixed-source corollary uses "the actual column bound"
  |A|/2^T<3^(h+1)||gamma_0||_1 at refinement level h. No clause of L4358 or
  of L13250 states a column bound at level h. Their source-weight bound
  omega_t<4 is stated at the level h=0. That re-verification has to supply
  the bound at level h, by a proof here or by a clause in L13250's statement.
