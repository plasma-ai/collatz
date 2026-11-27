---
name: theory/models_computation/burst_compression/L4497_binary_ramp_source_line_selector
title: "Cofinal arithmetic classification of the binary-ramp source line"
desc: "Cofinal arithmetic classification of the binary-ramp source line."
tags: []
sources: []
id: L4497
statement: |
  For every fixed infinite binary word, use the full-support pair lattice
  and budget of L4493-L4494. Cofinally in n, either the shortest
  nonzero projected vector of Lambda_3 has squared norm greater than
  (2n+1)R_n^2, or its rational pair line has actual slope outside
  the ordinary integers at least 129, including the vertical line.
status: open
depends_on: ["L4493", "L4494"]
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:56:15Z
---

# Cofinal arithmetic classification of the binary-ramp source line

[[theory/models_computation/burst_compression/_index|..]]

***

**Statement.** For every fixed infinite binary word, use the full-support pair lattice
and budget of L4493-L4494. Cofinally in n, either the shortest
nonzero projected vector of Lambda_3 has squared norm greater than
(2n+1)R_n^2, or its rational pair line has actual slope outside
the ordinary integers at least 129, including the vertical line.

**Standing.** Open. The sufficient condition has not been proved, and no claim that it is strictly weaker than L528 has been independently confirmed.

**Evidence and scope.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/evidence/_index|The exact evidence]] retains both failed automatic rules and their tested repairs. No infinite positive ordinary source is supplied by a finite word.

**Dependency roles.** [[theory/models_computation/burst_compression/L4493_source_quotient_interface/_index|L4493 defines the original-source pair and budget]]; [[theory/models_computation/burst_compression/L4494_source_quotient_area/_index|L4494 supplies the necessary lattice and unique short-line alternative]].

## Roadmap

[[theory/models_computation/burst_compression/L4495_quotient_line_consumer/_index|L4495 proves the implication to restricted positive-source exclusion]]. The weaker fixed-w nonpersistence condition would also suffice. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/selection|Exact rational-prefix failures and adaptive odd-column repairs]] identify the remaining arithmetic. Closing this claim still leaves actual-H2 extraction, arbitrary no-33 schedules, and GE motif source exclusion.
