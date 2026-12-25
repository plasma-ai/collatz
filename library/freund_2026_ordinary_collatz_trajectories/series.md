---
name: freund_2026_ordinary_collatz_trajectories/series
title: "SERIES and SPIKES"
desc: |
  One odd count on square dates gives a positive series.
tags: []
sources: []
created: 2026-12-24T17:58:12Z
updated: 2026-12-24T17:58:12Z
---

# SERIES and SPIKES

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** [SERIES, (1) and §4](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/noether/SERIES.md)
and [SPIKES, (1)](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/noether/SPIKES.md#L1-L68).

Let $n=Am^2$ with a fixed positive integer $A$ and
$k=\beta n+O(1)$ with $1/2<\beta<\log_{10/3}2$.
Sum $1/x$ over $x\le2^n$ with $k$ odd inputs in $n$ steps.
Use all of them for the unrestricted version and keep just
$T^nx\le2$ for the visitor version. Write $R_m$ for the result.
The supremum (zero if empty) of $p>0$ with $\sum m^{2p-1}R_m<\infty$ is
the corresponding $\alpha$ from
[[freund_2026_ordinary_collatz_trajectories/clock_moments|EXPONENTS]]. At $p=0$ the visitor
series converges. The argument sums binomial weights over $m$.
The restriction does not require deciding eventual convergence.

A long finite delay produces mass on a nearby square by
attaching many first visits. Thus $R_m=O(m^{1-2p})$, $p>0$,
for the full sum implies the bound $O(x^{1/p})$ on every
terminating time. Little-oh also transfers.
