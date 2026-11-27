---
name: theory/g2_divergence/L4385_bounded_gap_pd_preconditioning
title: "Bounded-gap pd banks and exact support preconditioning"
desc: "H2 supplies arbitrarily large original-pd banks with an orbit-dependent bounded gap; small source circuits precondition their exact periods, while mask equations repair a real pd index defect."
tags: []
sources: []
id: L4385
statement: |
  If a positive shortcut orbit has cofinal original pd times of depth at most
  some V, then there is an integer G>=1 such that arbitrarily late,
  arbitrarily large finite original-pd banks have consecutive gaps at most G.
  No finite-deposit premise or onset rate is asserted. For such a bank with
  one common refinement available throughout the full interior interval
  and the shifted rows in use, primitive adjacent source-and-sum
  circuits have l1 norm at most C_G=2(3^G+2^G)^2 and span the real
  source-and-sum kernel. With alignment over the full interior interval,
  their value on row s has absolute value at most
  C_G 3^(D_s+1)((3/2)^(2G)-1), where D_s is the spread of
  k_(t+s)-k_t over that full interior interval and k is L4358's clock.
  Their integer lattice need not be saturated: all 67 original pd starts
  in [150,249] on x_0=8^150-5 give local index 5^8. Keeping the full
  consecutive saturated circuit basis and imposing zero coefficients at
  the non-pd coordinates produces exactly the full pd-supported integer
  source-and-sum kernel, with no denominator clearing.
status: proved
standing: stale
tier: 0
depends_on: ["L4367", "L4358", "L4384"]
created: 2026-10-27T08:30:00Z
updated: 2026-10-31T20:26:15Z
---

# Bounded-gap pd banks and exact support preconditioning

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4385_bounded_gap_pd_preconditioning/_proof|_proof]]: H2 supplies arbitrarily large original-pd banks with an orbit-dependent bounded gap; small source circuits precondition their exact periods, while mask equations repair a real pd index defect.

***

**Standing.** Author-recorded proof, tier 0, stale.
No independent verification or Lean warrant is claimed. This does not settle L528.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]],
and on L4367 and L4384, which are stale for the same reason; only an
independent re-verification of the whole card lifts the mark.

[[theory/g2_divergence/L4367_clean_pd_bank_extraction/_index|L4367 supplies the deposit-free score and depth dichotomy]]. [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 supplies the modified clock]], which its refutation as stated leaves standing. [[theory/g2_divergence/L4384_ternary_source_circuit_basis/_index|L4384 supplies local circuits, their exact index and the saturated full-interval basis]].

The [argument](_proof.md) states the exact hypotheses and limitations.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch explains the remaining whole-target input]].

**How to verify.** Read the argument and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the checked finite domains and arithmetic model]].
The infinite statements rest on the written deductions, not on finite samples.

## Roadmap

The bounded-gap extraction and exact support repair are complete at author standing. Cofinal useful odd-next classes and their selected coefficient costs remain open.

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]], once L4367 and L4384 are re-verified.
