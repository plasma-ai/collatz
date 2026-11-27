---
name: theory/models_computation/burst_compression/L4473_binary_ramp_short_spanning_supplier
title: "A cofinal short-spanning supplier for binary ramps"
desc: "A larger quadratic bound would combine the paid rectangular forms and rank theorem to exclude integer values of binary ramp series."
tags: []
sources: []
id: L4473
statement: |
  For every infinite binary sequence epsilon, with C_j=sum_{i<j} epsilon_i
  and q=8/9, there are arbitrarily large n>=2 such that the rational
  kernel of sum_{k=0}^{2n} r_k*q^(-k*i+k*(k+1)/2+C_{8n+i-k}-C_{8n+i})=0,
  1<=i<=n, has n+1 rationally independent integral vectors r, each
  satisfying ||r||_infinity<=3^(4n^2+4n).
status: open
depends_on: []
created: 2026-10-27T23:06:14Z
updated: 2026-10-27T23:16:45Z
---

# A cofinal short-spanning supplier for binary ramps

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4473_binary_ramp_short_spanning_supplier/consumer|consumer]]: The proposed spanning bound pays every coefficient and denominator and would contradict rank two for a fixed integer source.

***

**Statement.** For every infinite binary sequence epsilon, with C_j=sum_{i<j} epsilon_i and q=8/9, there are arbitrarily large n>=2 such that the rational kernel of sum_{k=0}^{2n} r_k*q^(-k*i+k*(k+1)/2+C_{8n+i-k}-C_{8n+i})=0, 1<=i<=n, has n+1 rationally independent integral vectors r, each satisfying ||r||_infinity<=3^(4n^2+4n).

**Standing.** Open. Finite basis searches do not establish the uniform or cofinal assertion. The [conditional consumer](consumer.md) proves what this supplier would imply, using the author-recorded bounds and rank theorem.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/evidence/_index|exact finite checks]] retain the original local equations, full evaluated denominators and gcds, and the precise finite coverage. They do not independently verify the infinite arguments.

## Roadmap

The missing input is a uniform last-successive-minimum bound for this particular integer kernel. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/_index|selection sketch and tested repairs]] distinguish this sufficient spanning bound from the weaker one-vector cone condition, the false tight all-order bound, and the still open general no-33 and H2 coverage problems. No strictly weaker keystone claim is made.
