---
name: theory/g2_divergence/L4582_finite_fourier_phase_occupancy_criterion
title: "Direct-window and finite Fourier criteria for phase occupancy"
desc: "A direct maximum suffices at a fully charged phase scale; a finite Fejer criterion implies that maximum with an explicit smoothing error."
tags: []
sources: []
id: L4582
statement: |
  Let M>=1, rho=log_3 2, and S subset {0,...,M} contain 0 and M.
  Let c_6(t) give the parities of the first six ternary digits of frac(t).
  On each open clock sector set n_s=3^ceil(s rho-theta)2^(M-s)
  and g(u)=1_{XOR_(s in S)c_6(n_s u/2^M)=0}.
  If every length-U interval has g-average at most beta<2/5,
  uniformly over sectors, then for every H>0 the phase measure of
  XOR_(s in S)c_6(H 3^frac(theta-s rho))=0 is at most
  beta+(M+1)U/(H log 3).
  In particular beta=1/3 and H>=20(M+1)U give measure below 23/60.
  For U>=1, put r=|S|, N=2^26 r^2, and replace each Walsh factor
  by its order-N Fejer mean. Write the resulting polynomial as
  F_N(u)=sum_omega C_N(omega)exp(2 pi i omega u), grouping all equal
  physical frequencies. If on every sector
  sum_(omega!=0)|C_N(omega)|min(1,1/(pi U |omega|))
  <=1/3-64/729-1/500, then the required beta=1/3 bound holds.
  This finite Fourier inequality is a hypothesis, not a uniform conclusion.
status: proved
tier: 0
depends_on: [L9433]
created: 2026-10-28T14:45:00Z
updated: 2026-10-28T14:53:02Z
---

# Direct-window and finite Fourier criteria for phase occupancy

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4582_finite_fourier_phase_occupancy_criterion/_proof|_proof]]: A direct maximum suffices at a fully charged phase scale; a finite Fejer criterion implies that maximum with an explicit smoothing error.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [complete argument](_proof.md) proves the stated
scope; the actual growing-support clock estimate and the original integer
certificate supplier remain open.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/resonance_components|The resonance account explains the application and its missing comparison]].

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/evidence/main.py
```

The deterministic evidence recomputes the finite carry counts, correlation
integrals, model fibers and original-source controls. Infinite implications
are the written arguments; finite tests do not supply their open hypotheses.

**Dependency role.** [[theory/g2_divergence/L9433_ternary_refinement_character_law/_index|L9433 supplies the coherent conditional digit law]],
iterated to six layers in the proof.

## Roadmap

The displayed implications are proved at author standing. Their hypotheses, the direct window maximum and the finite Fourier inequality on the actual clock, remain open in the linked resonance account.
