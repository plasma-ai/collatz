---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/one_bank_limit
title: The shallow-period bank can fail while a second bank succeeds
desc: An all-stage upper bound below 16 for fully primitive 110-continuation forms on the four-deep-block
  tape has a strictly limited scope.
tags: []
sources: []
created: '2026-10-26T05:52:49Z'
updated: '2026-10-26T05:52:49Z'
---

# The shallow-period bank can fail while a second bank succeeds

***

Take k_j=4 in the stage grammar of
[[theory/g2_divergence/L4900_balanced_excursion_two_period_supply/_index|L4900]].
Let beta=log_2 3 and `theta_j={(6D_j+3)beta}`. Exact balancing gives
`log_2 lambda_j=2-beta+theta_j`. Put `alpha=6beta-9` and
`eta=5-3beta=(1-alpha)/2`. The inequalities `3^12>2^19` and
`3^3<2^5` imply alpha in (1/2,1). Therefore

```text
theta_(j+1)={theta_j+alpha},
theta+{theta+alpha}>=1-alpha,
eta*j-sum_(i<j)theta_i <= 0 for even j, <=eta for odd j.
```

At the first shallow cut q, complete gcd nine gives primitive height
`h_j>=3^O_q/9`. Its exact precision is M_j=q+3r_j. Thus

```text
M_j-log_2 h_j <=3r_j-log_2 P_q+log_2 9
 =eta*j-sum_(i<j)theta_i+63-30beta
 <=68-33beta<16.
```

This statement includes all previous stages and complete odd content.
It bounds only the indicated 110-continuation family. It says nothing
about other cuts or periods, Hankel forms or optimal joint-lattice
vectors. In fact L4900's deep-period family proves this tape's seed
irrational. The example therefore refutes a one-bank extension while
also demonstrating why that failure is not a barrier to stronger supply.
