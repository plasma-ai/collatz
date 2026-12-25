---
name: subbarao_2026_two_windows_of_inverse_mass/corollary_5_1
title: "Corollary 5.1, merging before taking positive parts"
desc: |
  Transporting the average farther forward decreases its
  positive mass outside one and gives the same limiting test.
tags: []
sources: []
created: 2026-12-24T16:29:47Z
updated: 2026-12-24T17:27:56Z
---

# Corollary 5.1, merging before taking positive parts

[[subbarao_2026_two_windows_of_inverse_mass/_index|Source digest]]

***

**Read status: claims checked.**

## Statement and argument

Report II, p. 7, Corollary 5.1. With $U_n$ from
[[subbarao_2026_two_windows_of_inverse_mass/theorem_3_1|Theorem 3.1]] and $\epsilon_n$ from
[[subbarao_2026_two_windows_of_inverse_mass/theorem_4_1|Theorem 4.1]], write
$R_n(b)=\sum_{y>1}(L^b Q U_n)(y)^+$. For every integer $b\ge0$
and $n\ge12$,
$$
         \kappa(1-\rho)\le R_n(b)+\epsilon_n.
$$
For each $n$, $R_n$ is nonincreasing in $b$. For any sequence
$b_n\ge0$, $R_n(b_n)\to\kappa(1-\rho)$. Each component has positive
density, so the lower limit is zero exactly under universal
convergence.

Incoming signed weights add before the positive part is taken.
Sum over the invariant set of misses to get the bound, then apply
the [[../wiki/theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_proof|approximation by uniform measures]]
for the limit.
