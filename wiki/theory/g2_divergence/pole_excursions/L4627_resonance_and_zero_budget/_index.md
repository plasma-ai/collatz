---
name: theory/g2_divergence/pole_excursions/L4627_resonance_and_zero_budget
title: "Dyadic resonance and the zero budget of pole returns"
desc: "Dyadic resonance and the zero budget of pole returns."
tags: []
sources: []
id: "L4627"
statement: "Put P_J(x)=(17/32)*3^J*(x+1)-1. A first output-even departure from P_J has pole -1-48/(17*3^J), with own depth r(J)=v2(17*3^J-243)-1 at offset five. For every R>=2 exactly one odd residue J modulo 2^(R-1) gives r(J)>=R, although no integer J satisfies 17*3^J=243. Every literal pole-to-pole return from P_J containing an output zero has N output zeros with 2^N-1>=17*3^(J-5). The owned length-258 word pair of weights 137 and 218 returns P_0 to P_81; 70 common initial ones give a positive ordinary original pair m=(17n-15)/32<n, all input prefix multipliers at least one through the entrance, K_m(328)=(17/32)K_n(328), and full depths D_x(329)=12,D_y(329)=21 with d_y(329)=7. This is a finite witness, not acquisition on an arbitrary source."
status: "proved"
tier: 0
depends_on: ["L4625"]
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# Dyadic resonance and the zero budget of pole returns

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4627_resonance_and_zero_budget/_proof|_proof]]: Dyadic resonance and the zero budget of pole returns.

***

**Statement.** Put P_J(x)=(17/32)*3^J*(x+1)-1. A first output-even departure from P_J has pole -1-48/(17*3^J), with own depth r(J)=v2(17*3^J-243)-1 at offset five. For every R>=2 exactly one odd residue J modulo 2^(R-1) gives r(J)>=R, although no integer J satisfies 17*3^J=243. Every literal pole-to-pole return from P_J containing an output zero has N output zeros with 2^N-1>=17*3^(J-5). The owned length-258 word pair of weights 137 and 218 returns P_0 to P_81; 70 common initial ones give a positive ordinary original pair m=(17n-15)/32<n, all input prefix multipliers at least one through the entrance, K_m(328)=(17/32)K_n(328), and full depths D_x(329)=12,D_y(329)=21 with d_y(329)=7. This is a finite witness, not acquisition on an arbitrary source.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4625_exact_pole_shadows/_index|L4625]] supplies the sufficient local-depth estimate. The resonance, return identity and finite ordinary witness are derived in the argument.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/_index|The original-source sketch]] places this result at the full-depth and arithmetic-coverage gap.

## Roadmap

The stated result is complete at author standing. The separate original-source acquisition and later full-depth exit obligations remain open.

## How to verify

Read the [argument](_proof.md) and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/evidence/_index|the owned exact evidence]] from the repository root as documented there. The checks remain active under Python optimization. Finite successful tests do not prove an infinite ordinary realization or the open reset inequality.
