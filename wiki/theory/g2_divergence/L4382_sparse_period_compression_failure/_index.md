---
name: theory/g2_divergence/L4382_sparse_period_compression_failure
title: "Sparse compression fails with the complete integer period"
desc: "Two literal original-pd banks distinguish rational target membership, integral unit membership and the full primitive source class."
tags: []
sources: []
id: L4382
statement: |
  For the exact twenty-column order-eight original-pd banks in zero-based
  records 4 and 5 of weighted_completion/evidence/assets/refined_banks.json,
  both on x_0=1980976057694848447, impose sum gamma=0,
  sum gamma_i u_i(s)=0 for 0<=s<8, and sum gamma_i u_i(8)=1,
  using every recorded original residue and individual refinement.
  Record 5 has no integral solution supported on eight or fewer columns,
  although its retained twenty-column unit lift exists. Record 4 has ten
  six-column supports with integral unit solutions, and every unit lift
  supported on at most six columns has primitive ratio below 2^(-98).
  For record 5 the least positive free target multiplier among seven-column
  supports, and also among eight-column supports, is
  271556544200041097322090638. These are finite bank statements, not an H2
  extraction obstruction or a claim about all possible free-target primitive optima.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:09Z
---

# Sparse compression fails with the complete integer period

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4382_sparse_period_compression_failure/_proof|_proof]]: Two literal original-pd banks distinguish rational target membership, integral unit membership and the full primitive source class.

***

**Standing.** Author-recorded proof, tier 0.
No independent verification or Lean warrant is claimed. This does not settle L528.



The [argument](_proof.md) states the exact hypotheses and limitations.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch explains the remaining whole-target input]].

**How to verify.** Read the argument and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the checked finite domains and arithmetic model]].
The infinite statements rest on the written deductions, not on finite samples.

## Roadmap

The specified finite support obstructions are complete at author standing. A useful sourceful completion on growing banks remains open.
