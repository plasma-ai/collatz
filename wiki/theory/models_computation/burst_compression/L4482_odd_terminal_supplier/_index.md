---
name: theory/models_computation/burst_compression/L4482_odd_terminal_supplier
title: "A cofinal short odd class in the integral terminal map"
desc: "A sufficient source-avoidance supplier asks only for a short odd terminal class; the recurrence and full original price are explicit."
tags: []
sources: []
id: L4482
statement: |
  For every infinite binary sequence epsilon, for arbitrarily large n>=2,
  use M=18n, L=n^2 and the integral forward parametrization and terminal map
  Psi_L of L4480 with R_0=0. There exists an integral free input f such that
  Psi_L(f)=0, ell(f) is odd, and every coefficient of f has absolute value at most
  2^(12n^2-n-6), where ell(f) is the constant coefficient of
  sum_{k=1}^{2n}R_k^{[L]}(Y)*Y^u_{n+1-k}.
status: open
depends_on: ["L4480"]
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:44:11Z
---

# A cofinal short odd class in the integral terminal map

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4482_odd_terminal_supplier/consumer|consumer]]: A sufficient source-avoidance supplier asks only for a short odd terminal class; the recurrence and full original price are explicit.

***

**Statement.** For every infinite binary sequence epsilon, for arbitrarily large n>=2, use M=18n, L=n^2 and the integral forward parametrization and terminal map Psi_L of L4480 with R_0=0. There exists an integral free input f such that Psi_L(f)=0, ell(f) is odd, and every coefficient of f has absolute value at most 2^(12n^2-n-6), where ell(f) is the constant coefficient of sum_{k=1}^{2n}R_k^{[L]}(Y)*Y^u_{n+1-k}.

**Standing.** Open; the conditional consumer is author-recorded.

**Dependency roles.** [[theory/models_computation/burst_compression/L4480_integral_forward_lift_bound/_index|L4480 defines the integral terminal map and supplies the uniform forward coefficient bound]]
used in the conditional consumer.

The [complete conditional argument](consumer.md) states its hypotheses and limits. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/evidence/_index|Exact replayable evidence]] checks the retained finite witnesses; it does not establish a cofinal supplier.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/_index|The exact terminal map, tagged lifting obstruction and tested repairs]] isolate the unknown cofinal height. The whole L528 sketch remains open beyond this restricted class.
