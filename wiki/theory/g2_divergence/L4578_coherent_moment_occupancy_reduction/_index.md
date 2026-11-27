---
name: theory/g2_divergence/L4578_coherent_moment_occupancy_reduction
title: "A growing-moment sufficient condition for phase occupancy"
desc: "A centered moment of order comparable to the clock span controls every short-window maximum and pays all logarithmic phase sectors."
tags: []
sources: []
id: L4578
statement: |
  Let rho=log_3 2, M>=1, and S be a subset of {0,...,M} containing
  0 and M. On each open clock sector put
  n_s=3^ceil(s rho-theta)2^(M-s),
  f(y)=1_{XOR_(s in S)c_6(n_s y)=0}, and mu=integral_0^1 f(y)dy,
  where c_6 gives the six ternary digit parities.
  Let p be even with p>=max(M,6) and p+1<=U<=2^(M-1).
  Put w=U/2^M and h_w(t)=w^(-1) integral_t^(t+w) f(y)dy.
  Suppose on every such sector integral_0^1 |h_w(t)-mu|^p dt<=16^(-p).
  Then for every H>=10(M+1)U the phase measure of
  XOR_(s in S)c_6(H 3^frac(theta-s rho))=0 is at most
  5693/23328+1/10, strictly below 2/5.
  The displayed moment inequality is a hypothesis, not an unconditional
  conclusion for legal clocks.
status: proved
tier: 0
depends_on: [L9433]
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T12:08:07Z
---

# A growing-moment sufficient condition for phase occupancy

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4578_coherent_moment_occupancy_reduction/_proof|_proof]]: A centered moment of order comparable to the clock span controls every short-window maximum and pays all logarithmic phase sectors.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.

The [proof](_proof.md) states the complete hypotheses and the scope of its exact finite component, when one is used.

**Dependency roles.** [[theory/g2_divergence/L9433_ternary_refinement_character_law/_index|L9433 supplies the coherent conditional digit law]], iterated explicitly in the proof to six layers.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/_index|The coherent occupancy account places this result in the paid occurrence and original-source sketch]].

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/evidence/main.py`.
The evidence covers the stated finite reductions and controls; it does not replace the infinite arguments.

## Roadmap

The displayed statement is proved at author standing. Uniform growing-support occupancy and the selected nonzero original-source surplus remain separate open requirements in the linked research account.
