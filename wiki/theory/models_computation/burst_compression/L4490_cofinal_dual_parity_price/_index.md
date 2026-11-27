---
name: theory/models_computation/burst_compression/L4490_cofinal_dual_parity_price
title: "A cofinal lower price for the terminal dual parity class"
desc: "An explicit sufficient arithmetic supplier for binary-ramp exclusion, with the entire original prefix price retained."
tags: []
sources: []
id: L4490
statement: |
  For every infinite binary sequence epsilon and arbitrarily large n>=3
  divisible by 3, take the terminal lattice Lambda and nonzero character
  psi(r)=r_{c+n} mod 2 of L4486. Let D_psi and mu_psi be as in L4489.
  Then mu_psi>=2^(-16n^2).
status: open
depends_on: ["L4485", "L4486", "L4489", "L4467"]
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# A cofinal lower price for the terminal dual parity class

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4490_cofinal_dual_parity_price/consumer|consumer]]: An explicit sufficient arithmetic supplier for binary-ramp exclusion, with the entire original prefix price retained.

***

**Statement.** For every infinite binary sequence epsilon and arbitrarily large n>=3 divisible by 3, take the terminal lattice Lambda and nonzero character psi(r)=r_{c+n} mod 2 of L4486. Let D_psi and mu_psi be as in L4489. Then mu_psi>=2^(-16n^2).

**Current verification record.** Open; its conditional consumer is author-recorded.

The [complete argument](consumer.md) states the scope and limitations. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/terminal_blocks/evidence/_index|The exact evidence]] rechecks finite instances; it does not establish a cofinal supplier.

## Roadmap

The cofinal inequality is open. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/terminal_blocks/selection|Exact content bounds, dual certificates and adaptive packet repairs]] identify the arithmetic cost still to be controlled. Even proving this supplier would leave arbitrary no-33 schedules and actual H2 extraction open.
