---
name: theory/g2_divergence/L4577_coherent_five_row_occupancy
title: "Uniform coherent occupancy on a five-row resonance"
desc: "Exact sliding averages bound the original three-digit phase occupancy of a resonant five-row support for every scale above 81."
tags: []
sources: []
id: L4577
statement: |
  Put rho=log_3 2 and S={t,t+1,t+2,t+7,t+8} for any integer t>=0.
  For k>=1 define c_k(x)_j=(floor(3^(j+1)x)-3 floor(3^j x)) mod 2,
  0<=j<k. For H>0 let B_k(H) be the set of theta in [0,1) such that
  XOR_(s in S) c_k(H 3^frac(theta-s rho))=0.
  If H>=81, meas B_3(H)<=5111/13122<2/5.
  If H>=27, meas B_6(H)<=13940/59049<2/5.
  Thus H=3^h R with any R>=1 is covered respectively by h>=4 and h>=3.
  The two bounds use respectively three and six digit layers.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T12:08:07Z
---

# Uniform coherent occupancy on a five-row resonance

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4577_coherent_five_row_occupancy/_proof|_proof]]: Exact sliding averages bound the original three-digit phase occupancy of a resonant five-row support for every scale above 81.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.

The [proof](_proof.md) states the complete hypotheses and the scope of its exact finite component, when one is used.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/_index|The coherent occupancy account places this result in the paid occurrence and original-source sketch]].

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/evidence/main.py`.
The evidence covers the stated finite reductions and controls; it does not replace the infinite arguments.

## Roadmap

The displayed statement is proved at author standing. Uniform growing-support occupancy and the selected nonzero original-source surplus remain separate open requirements in the linked research account.
