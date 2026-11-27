---
name: theory/models_computation/burst_compression/L4665_eventually_alternating_ramps
title: "Eventually alternating binary ramps have no ordinary source"
desc: "Eventually alternating binary ramps have no ordinary source."
tags: []
sources: []
id: L4665
statement: |
  Let epsilon be any fixed eventually alternating infinite binary word, C_j=sum_(a<j)epsilon_a, q=8/9 and z=128/243. The two-adic value F(z), where F(X)=sum_(j>=0)q^(binom(j,2)+C_j)X^j, is not an ordinary integer. Consequently no positive binary-ramp shortcut source with burst sizes m_j=j+1+epsilon_j has this eventually alternating word.
status: proved
tier: 0
depends_on: ["L4467", "L4485", "L4493"]
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:16:09Z
---

# Eventually alternating binary ramps have no ordinary source

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4665_eventually_alternating_ramps/_proof|_proof]]: An explicit folded product with full price and entire nonzero tail.

***

**Statement.** Let epsilon be any fixed eventually alternating infinite binary word, C_j=sum_(a<j)epsilon_a, q=8/9 and z=128/243. The two-adic value F(z), where F(X)=sum_(j>=0)q^(binom(j,2)+C_j)X^j, is not an ordinary integer. Consequently no positive binary-ramp shortcut source with burst sizes m_j=j+1+epsilon_j has this eventually alternating word.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is claimed.

This excludes a restricted infinite class. The construction has a direct nonzero-tail certificate and need not satisfy L4662's specified odd character. No extraction of arbitrary H2 originals into this class is proved.

**Dependency roles.** [[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|L4467 identifies the ordinary source of the ramp series]]; [[theory/models_computation/burst_compression/L4485_weighted_tail_certificate/_index|L4485 turns the unique weighted minimum into nonvanishing of the entire tail]]; [[theory/models_computation/burst_compression/L4493_source_quotient_interface/_index|L4493 supplies the fully charged original-integer consumer]].

**Evidence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/evidence/_index|Exact retained inputs and polynomial checks test the displayed constructions and counterexamples]].

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/_index|The cofinal degree, parity and height problem remains at its exact integral residual]].
