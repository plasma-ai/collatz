---
name: theory/g2_divergence/pole_excursions/L4630_binomial_reset_tax
title: "An open growth tax for the exact binomial reset family"
desc: "An open growth tax for the exact binomial reset family."
tags: []
sources: []
id: "L4630"
statement: "For every k>=0, put J=113+5k and beta=(10*3^J+32)/(17*3^J). Starting at pole c=10/17 with slope (17/32)*3^J, let N be the first formal all-zero output reset whose pole is at most -1 and let A be its input odd count. Then 2^(32N-A)>=3^(32A). This all-parameter inequality is open; exact tests cover only 0<=k<=256. No actual-source acquisition, arbitrary-history decomposition or later bounded-full-depth exit theorem is included."
status: "open"
depends_on: ["L4628", "L4629"]
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# An open growth tax for the exact binomial reset family

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4630_binomial_reset_tax/_proof|_proof]]: An open growth tax for the exact binomial reset family.

***

**Statement.** For every k>=0, put J=113+5k and beta=(10*3^J+32)/(17*3^J). Starting at pole c=10/17 with slope (17/32)*3^J, let N be the first formal all-zero output reset whose pole is at most -1 and let A be its input odd count. Then 2^(32N-A)>=3^(32A). This all-parameter inequality is open; exact tests cover only 0<=k<=256. No actual-source acquisition, arbitrary-history decomposition or later bounded-full-depth exit theorem is included.

**Standing.** Open. The retained computation is a finite first test, not an all-parameter proof or an independent warrant.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4628_paid_resonance_full_depth_obstructions/_index|L4628]] supplies the positive-cycle phase and its exponent progression; [[theory/g2_divergence/pole_excursions/L4629_zero_root_and_reset_termination/_index|L4629]] proves the first formal reset is finite. Neither proves the proposed growth tax.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/_index|The original-source sketch]] places this result at the full-depth and arithmetic-coverage gap.

## Roadmap

Prove the inequality using the complete binomial numerator. Positivity, denominator size and freely chosen units are insufficient. Even a proof would leave actual guards and bridge costs open.

## How to verify

Read the [argument](_proof.md) and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/evidence/_index|the owned exact evidence]] from the repository root as documented there. The checks remain active under Python optimization. Finite successful tests do not prove an infinite ordinary realization or the open reset inequality.
