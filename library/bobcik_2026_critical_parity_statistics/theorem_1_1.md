---
name: bobcik_2026_critical_parity_statistics/theorem_1_1
title: "Theorem 1.1. Critical frequencies"
desc: |
  A line segment gives the attainable vectors at the critical weight.
tags: []
sources: []
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# Theorem 1.1. Critical frequencies

[[bobcik_2026_critical_parity_statistics/_index|Source digest]]

***

Give each path of length $k$ in the pruned inverse shortcut
tree weight $(3/2)^m$ for $m$ odd steps. Normalize within the
level at a ternary unit root. For a finite nonempty list of
nonempty binary words, count each word's overlapping occurrences
inside an interval and divide by the number of possible starts.
For words of length $r$ with $h$ ones put
$B_p(u)=p^h(1-p)^{r-h}$, with $0^0=1$.

Theorem 1.1 on p. 2 gives
the following for every fixed tolerance $\epsilon>0$ and
$0<\delta\le1$.

- At all sufficiently large $k$, the probability of sup
  distance above $\epsilon$ from the segment joining $B_{1/3}$
  to $B_1$ on any interval of at least $\delta k$ steps is at
  most $e^{-ck}$ with $c>0$ uniform over roots.
- At $-1$ the probability of a whole-path frequency vector
  within $\epsilon$ of any fixed point on this segment has
  $k$th root tending to one.
- At almost every unit root, the interval conclusion holds with
  the single vector $B_{1/3}$. The starting depth can depend
  on the root.

The argument of §5 passes from the stationary
equality cases to exceptional word counts by retaining a small
cell of frequency vectors. It uses a run of odd moves at $-1$
for attainment and an average over roots for the last part.
