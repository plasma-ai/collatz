---
name: theory/models_computation/burst_compression/L4664_torsion_annihilator_lifting
title: "Integral lifting with the torsion annihilator retained"
desc: "Integral lifting with the torsion annihilator retained."
tags: []
sources: []
id: L4664
statement: |
  For the adjacent terminal matrix of L4498, let E be its homogenized kernel over P^1_Z_(2), B_2 the kernel after reduction modulo two, and T=B_2/(E tensor F_2). Write B_2 as the direct sum of O(-d_j). If an effective divisor D annihilates T, then every free constant vector modulo two lifts to an integral polynomial relation of degree at most L whenever L>=max_j d_j+deg D. One may choose deg D<=length T=S_Q-sum_j d_j. No coefficient-height estimate is asserted.
status: proved
tier: 0
depends_on: ["L4498"]
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:16:09Z
---

# Integral lifting with the torsion annihilator retained

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4664_torsion_annihilator_lifting/_proof|_proof]]: Bundle base change, annihilator degree and exact finite tests.

***

**Statement.** For the adjacent terminal matrix of L4498, let E be its homogenized kernel over P^1_Z_(2), B_2 the kernel after reduction modulo two, and T=B_2/(E tensor F_2). Write B_2 as the direct sum of O(-d_j). If an effective divisor D annihilates T, then every free constant vector modulo two lifts to an integral polynomial relation of degree at most L whenever L>=max_j d_j+deg D. One may choose deg D<=length T=S_Q-sum_j d_j. No coefficient-height estimate is asserted.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is claimed.

The degree estimate is unconditional in its stated form. Bounding its right-hand side uniformly and controlling the coefficient height at the same order remain open.

**Dependency roles.** [[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|L4498 supplies the integral unit graph near zero and identifies the free-coordinate fiber]].

**Evidence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/evidence/_index|Exact retained inputs and polynomial checks test the displayed constructions and counterexamples]].

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/_index|The cofinal degree, parity and height problem remains at its exact integral residual]].
