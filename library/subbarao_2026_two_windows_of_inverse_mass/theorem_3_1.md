---
name: subbarao_2026_two_windows_of_inverse_mass/theorem_3_1
title: "Theorem 3.1, mass on cycles and moving segments"
desc: |
  A time average of increments approaches a mixture of uniform
  measures on cycles and moving intervals on rays. The error
  tends to zero in total absolute mass.
tags: []
sources: []
created: 2026-12-24T16:29:47Z
updated: 2026-12-24T17:27:56Z
---

# Theorem 3.1, mass on cycles and moving segments

[[subbarao_2026_two_windows_of_inverse_mass/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Use the [[subbarao_2026_two_windows_of_inverse_mass/_index|odd-return notation and assumptions]] in
Report II, pp. 2–3. Put $U_n(y)=\mathbf1_{y\le3^n}
(M_{2n}(y)-M_n(y))/n$. In each cyclic component use the uniform
probability on its odd cycle. In each escaping component choose
an odd forward ray and use the uniform probability on sites of
indices $n,\ldots,2n-1$. Denote either probability by $\pi_{C,n}$.
By Theorem 3.1, pp. 4–5,
$$
      \Big\|U_n-\kappa\sum_C d_C\pi_{C,n}\Big\|_1\to0.
$$
The estimate survives applying $QL^b$ uniformly in integers $b\ge0$.
The first norm of $QL^b U_n$ tends to $\kappa(1-\rho)$, and
that of $QL^b(U_n-U_{2n})$ to $2\kappa\delta_e$. The overlap of
the positive parts has limiting mass $\kappa\delta_c$.

## Argument and range

The source at any fixed time and site eventually travels on one
of these paths. A fixed shift of the averaging interval costs
vanishing mass. Sum by absolute convergence. In §3.1, pp. 5–6,
the cycles cancel in the difference, and the two intervals on
each ray are disjoint after any common shift.

Section 7.1, p. 10, permits lengths $w\to\infty$ and cutoffs
$Y\le3^n$ with $Y(3/2)^{-n-w}\to\infty$. Use the corresponding
moving intervals and disjoint dates. The
[[../wiki/theory/models_computation/tao_power_rate/L15021_cutoff_for_reciprocal_mass/_index|cutoff for the starts]] treats
two adjacent windows with this spatial restriction.
