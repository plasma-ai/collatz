---
name: theory/g2_divergence/L4576_accurate_clock_comparison_cost
title: "Necessary costs of accurate clock comparisons"
desc: "Exact adjacent-clock relations and sparse signed resonances force large periods in accurate integer-frequency comparisons."
tags: []
sources: []
id: L4576
statement: |
  The following necessary bounds hold.
  (a) Let rho=log_3 2, theta in [0,1), a_s=ceil(s rho-theta),
  r_s=3^a_s/2^s, and select 0=s_0<...<s_d=M, M>=1, with gaps at most g.
  Suppose q>0 and positive integers m_i have
  Delta=sum_i |q r_(s_i)-m_i| and 3*2^g Delta<1.
  Then 2^M divides m_0 and q>=2^M-Delta.
  For all consecutive rows the weaker hypothesis Delta<1/3 suffices.
  (b) Let positive r_i satisfy sum epsilon_i r_i=eta>0,
  epsilon_i in {-1,1}, and min_(i!=j)|r_i-2r_j|>2Delta, 0<=Delta<1.
  If q>=1 and positive m_i satisfy sum_i |q r_i-m_i|<=Delta,
  and their lowest 3-adic group is a singleton or a pair m,2m,
  then q>=(1-Delta)/eta.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T12:08:07Z
---

# Necessary costs of accurate clock comparisons

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4576_accurate_clock_comparison_cost/_proof|_proof]]: Exact adjacent-clock relations and sparse signed resonances force large periods in accurate integer-frequency comparisons.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.

The [proof](_proof.md) states the complete hypotheses and the scope of its exact finite component, when one is used.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/_index|The coherent occupancy account places this result in the paid occurrence and original-source sketch]].

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/evidence/main.py`.
The evidence covers the stated finite reductions and controls; it does not replace the infinite arguments.

## Roadmap

The displayed statement is proved at author standing. Uniform growing-support occupancy and the selected nonzero original-source surplus remain separate open requirements in the linked research account.
