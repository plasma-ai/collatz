---
name: theory/g2_divergence/L4390_selected_primitive_image
title: "Exact selected images, primitive precision and odd saturation"
desc: "The rank-two value-source image classifies odd-next membership and maximum primitive precision; odd index recovers precisely ordinary prefix pairs."
tags: []
sources: []
id: L4390
statement: |
  For an actual finite aligned bank at integer order m>=0, let K be the integer
  kernel of the coefficient-sum row and the first m innovation rows.
  Write q=N_0/2^m, T=max starts, S=T+m, and
  Lambda={(q(gamma),A(gamma)):gamma in K}, with full constant
  B=2^S q-z_0 A. Suppose Lambda has triangular basis (d,a),(0,c), d,c>0.
  An odd-next class exists iff d is odd. On q odd the primitive precision
  is max(0,S-v_2(A)), interpreting A=0 as precision zero. For d odd its
  maximum is max(0,S-min(v_2(a),v_2(c))), attained by (d,a) or (d,a+c).
  An integer target (q,A) admits a positive odd multiple in Lambda iff
  its two triangular basis coordinates have odd denominators; when d
  is odd this is d A-a q=0 mod 2^v_2(c).
  If d,c are odd, the primitive images on q odd are exactly all primitive
  integer pairs (a_*,b_*) with nonzero evaluation and
  v_2(a_* z_0+b_*)<=S. In rank one every nonzero full pair has the
  same primitive direction up to sign. No coefficient-cost bound is asserted.
status: proved
standing: stale
tier: 0
depends_on: ['L4350', 'L4358']
created: 2026-10-27T11:13:00Z
updated: 2026-10-31T20:26:15Z
---

# Exact selected images, primitive precision and odd saturation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4390_selected_primitive_image/_proof|_proof]]: The rank-two value-source image classifies odd-next membership and maximum primitive precision; odd index recovers precisely ordinary prefix pairs.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent verification or Lean warrant is claimed. L528 remains open. It is stale because it rests on [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]]; only an independent re-verification of the whole card lifts the mark.

**Dependency roles.** [[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350]], [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358]] supply integral alignment, odd-next transport and the full canonical pair.

The [proof](_proof.md) includes the exact scope and controls.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch records what remains necessary for L528]].

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the finite domains and arithmetic model]].
The infinite conclusions use the written deductions, not the samples.

## Roadmap

The stated image classification is complete at author standing.
[[theory/g2_divergence/L4394_fixed_refinement_pd_completion/_index|L4394 supplies actual pd odd-next classes with critical full height]].
The additional same-bank primitive-height saving remains open.

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]].
