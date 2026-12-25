---
name: freund_2026_ordinary_collatz_trajectories/distance
title: "PRESSURE and DISTANCE"
desc: |
  Meetings with smaller starts suffice to test moment thresholds.
tags: []
sources: []
created: 2026-12-24T17:58:12Z
updated: 2026-12-24T17:58:12Z
---

# PRESSURE and DISTANCE

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** [PRESSURE, (1)–(2) and §§5–6](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/ramanujan/PRESSURE.md)
and [DISTANCE, (A)](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/ramanujan/DISTANCE.md#L1-L59).

Use either population from
[[freund_2026_ordinary_collatz_trajectories/clock_moments|EXPONENTS]]. For $x>2$ let $r(x)$
be the least maximum of the two dates at which paths from
$x$ and some $y<x$ meet, or infinity if absent.
For $g(x)=x^{o(1)}$ at least $g_0(x)=4\lceil(1+\log_2 x)/3\rceil$,
one can restrict the series $\sum s(x)^p/x^u$ to starts with
no descent through $g(x)$, or to $r(x)>g(x)$. The supremum
of finite positive orders is $\alpha$ at $u=1$ and that of
the unrestricted series at $u>1$.

Take $B$ with $\|q\log_2 3\|\gg q^{-B}$, the norm being
distance to an integer. Finiteness of $\sum r(x)^a/x$ over
$x>2$ with $r(x)>g_0(x)$ implies
$\sum_{k\ge1}2^{-k}S(2^k)^p<\infty$ for
$p=\min(a,(B+a)/(B+1))$, $a>0$, where $S(X)$ is the largest
time to the pair through $X$ on the chosen population.
The proof joins witnesses along a decreasing sequence and
compresses consecutive meetings with equal dates and odd counts.
