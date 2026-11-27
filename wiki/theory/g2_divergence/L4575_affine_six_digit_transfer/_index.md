---
name: theory/g2_divergence/L4575_affine_six_digit_transfer
title: "Six-digit affine ternary transfer bound"
desc: "A finite causal transfer bounds every affine character with a legal lowest ternary plateau, uniformly in all higher groups."
tags: []
sources: []
id: L4575
statement: |
  For k>=1 let c_k(x) be the vector with entries
  (floor(3^(j+1)x)-3 floor(3^j x)) mod 2, 0<=j<k.
  Let n_1,...,n_d be positive integers and alpha_1,...,alpha_d real.
  Divide the n_i by their common largest power of three. Suppose the
  resulting frequencies not divisible by three consist either of one
  frequency or of two frequencies m,2m, with 3 not dividing m.
  Then the Lebesgue measure on [0,1) of
  XOR_i c_6(n_i y+alpha_i)=0 is at most 239/729, strictly below 2/5.
  In the single-lowest-frequency case it is at most 64/729.
  There is no restriction on the number, multiplicities or offsets
  of the higher frequencies. This is a full-period bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T12:08:07Z
---

# Six-digit affine ternary transfer bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4575_affine_six_digit_transfer/_proof|_proof]]: A finite causal transfer bounds every affine character with a legal lowest ternary plateau, uniformly in all higher groups.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.

The [proof](_proof.md) states the complete hypotheses and the scope of its exact finite component, when one is used.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/_index|The coherent occupancy account places this result in the paid occurrence and original-source sketch]].

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/evidence/main.py`.
The evidence covers the stated finite reductions and controls; it does not replace the infinite arguments.

## Roadmap

The displayed statement is proved at author standing. Uniform growing-support occupancy and the selected nonzero original-source surplus remain separate open requirements in the linked research account.
