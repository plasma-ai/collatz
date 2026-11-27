---
name: theory/g2_divergence/L4389_bounded_gap_source_basis
title: "A uniformly bounded saturated source basis on bounded gaps"
desc: "Bounded legal gaps admit a saturated source-and-sum basis with an explicit bound independent of bank length; all original rows have bounded carry images."
tags: []
sources: []
id: L4389
statement: |
  Let n>=3,G>=1 be integers, with integer t_0<...<t_(n-1) and k_i. Put g_i=t_(i+1)-t_i in [1,G],
  and a_i=k_(i+1)-k_i in [0,g_i]. Put
  A_i=3^(k_i-k_0)2^(t_(n-1)-t_i), C_i=3^a_i e_i-2^g_i e_(i+1),
  D_i=3^a_i-2^g_i, D=max|D_i|, L_D=(2D)^(1+floor(log_2 D)).
  The C_i are a Z-basis of ker_Z A. There is a Z-basis B of
  ker_Z[ones;A] obtained from ker_Z D, with every l1 norm at most
  (3^G+2^G)(2D_G)^(1+floor(log_2 D_G)), D_G=3^G-2^G.
  For actual canonical quotient rows at one common available refinement,
  use alignment over all interior positions and let Delta_s be the spread
  of k_(t+s)-k_t there. Then |B_j v(s)|<=L_D 3^(Delta_s+1)D_G,
  including s=0. This gives no bound after imposing selected innovations.
  On the 67 global pd starts in [150,249] of x_0=8^150-5 at h=0,
  all sum-zero original pairs have form A(1,4), and the gcd of their
  initial period values has exact two-valuation 201. No odd-next selector
  of order m<201 exists on that bank.
status: proved
standing: stale
tier: 0
depends_on: ['L4358', 'L4384']
created: 2026-10-27T11:13:00Z
updated: 2026-10-31T20:26:15Z
---

# A uniformly bounded saturated source basis on bounded gaps

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4389_bounded_gap_source_basis/_proof|_proof]]: Bounded legal gaps admit a saturated source-and-sum basis with an explicit bound independent of bank length; all original rows have bounded carry images.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent verification or Lean warrant is claimed. L528 remains open. It is stale because it rests on [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]], and on L4384, which is stale for the same reason; only an independent re-verification of the whole card lifts the mark.

**Dependency roles.** [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358]], [[theory/g2_divergence/L4384_ternary_source_circuit_basis/_index|L4384]] supply the canonical quotients and exact spatial carry identity.

The [proof](_proof.md) includes the exact scope and controls.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch records what remains necessary for L528]].

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the finite domains and arithmetic model]].
The infinite conclusions use the written deductions, not the samples.

## Roadmap

The stated result is complete at author standing. The same-bank cofinal odd-next and selected-height inputs remain open.

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]], once L4384 is re-verified.
