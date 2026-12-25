---
name: subbarao_2026_two_windows_of_inverse_mass/equation_3_3
title: "Equation (3.3), clipping one window"
desc: |
  A threshold tending to zero more slowly than the inverse
  window length separates the two exceptional densities.
tags: []
sources: []
created: 2026-12-24T16:29:47Z
updated: 2026-12-24T17:27:56Z
---

# Equation (3.3), clipping one window

[[subbarao_2026_two_windows_of_inverse_mass/_index|Source digest]]

***

**Read status: claims checked.**

## Statement and argument

Report II, §3.2, p. 6. In the notation of
[[subbarao_2026_two_windows_of_inverse_mass/theorem_3_1|Theorem 3.1]], let $A_n=QU_n$.
For $\tau_n\to0$ with $n\tau_n\to\infty$, the sum of
$(A_n(y)-\tau_n)^+$ tends to $\kappa\delta_c$ and the sum of
$\min(A_n(y)^+,\tau_n)$ tends to $\kappa\delta_e$.
Here $u^+=\max(0,u)$.

Replacing $A_n$ by its comparison measure costs at most the
first-norm error. Every moving atom is eventually below the
threshold. The fixed atoms have finite total mass. The
[[../wiki/theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|window estimate]] allows a
common forward shift as well.
