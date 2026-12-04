---
name: theory/g2_divergence/L4384_ternary_source_circuit_basis
title: "A small saturated basis for the ternary source clock"
desc: "Adjacent source circuits have entries at most five and form the whole integer source-and-sum kernel for every legal consecutive ternary clock; the original period becomes a bounded carry row."
tags: []
sources: []
id: L4384
statement: |
  Let n>=3 and k_0=0 with k_(i+1)-k_i in {0,1}. Put
  A_i=3^k_i 2^(n-1-i), d_i=A_(i+1)-A_i,
  g_i=gcd(d_i,d_(i+1)). The n-2 adjacent vectors C_i supported on
  i,i+1,i+2 with entries (d_(i+1),-d_i-d_(i+1),d_i)/g_i form an
  integer basis of ker_Z(ones,A). Every entry has absolute value at most
  five and every l1 norm is at most ten, giving l1 covering bound 5(n-2).
  For any integer A with adjacent differences nonzero, the same local
  circuits have index gcd(d_0,...,d_(n-2)) product_(i=1)^(n-3)|d_i|
  /product_(i=0)^(n-3)g_i in the saturated kernel.
  On an actual positive shortcut orbit use L13250's canonical levels ell_t,
  k_t=O(t)-ell_t, and u_t^h=floor((x_t+1)/3^(ell_t-h)).
  For an integer h>=0 available at all consecutive starts and shifted times in use,
  align v_t(s)=3^(Omega_s-k_(t+s)+k_t) u_(t+s)^h with
  Omega_s=max_t(k_(t+s)-k_t), and D_s the spread of those counts.
  Then every such consecutive circuit satisfies |C_i v(s)|<=6*3^D_s,
  including the complete original integer period row s=0.
status: proved
standing: stale
tier: 0
depends_on: ["L4358", "L13250"]
created: 2026-10-27T08:30:00Z
updated: 2026-12-04T02:10:50Z
---

# A small saturated basis for the ternary source clock

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4384_ternary_source_circuit_basis/_proof|_proof]]: Adjacent source circuits have entries at most five and form the whole integer source-and-sum kernel for every legal consecutive ternary clock; the original period becomes a bounded carry row.

***

**Standing.** Author-recorded proof, tier 0, stale.
No independent verification or Lean warrant is claimed. This does not settle L528.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]];
only an independent re-verification of the whole card lifts the mark.

[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 supplies the actual modified clock and integral bounded residue carries]], which its refutation as stated leaves standing; [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250 defines the canonical levels that the statement uses]].

The [argument](_proof.md) states the exact hypotheses and limitations.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch explains the remaining whole-target input]].

**How to verify.** Read the argument and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the checked finite domains and arithmetic model]].
The infinite statements rest on the written deductions, not on finite samples.

## Roadmap

The saturated basis and carry-row bound are complete at author standing. Affordable representatives of the selected sourceful odd-next coset remain open.

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]].

- [ ] The proof uses the quotient recurrence at refinement level h,
  2u_(t+1)^h=mu_t u_t^h+epsilon_t with -1<=epsilon_t<=3, and calls it the
  normalization of L4358. L4358 and L13250 state the recurrence only for
  u_t=(z_t-r_t)/M_t, which is the level h=0. That re-verification has to
  supply the recurrence at level h, by a proof here or by a clause in
  L13250's statement.
