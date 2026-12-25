---
name: freund_2026_ordinary_collatz_trajectories/clock_moments
title: "CLOCK_MOMENTS and EXPONENTS"
desc: |
  The power rate at four controls the time to reach the pair.
tags: []
sources: []
created: 2026-12-24T17:58:12Z
updated: 2026-12-24T17:58:12Z
---

# CLOCK_MOMENTS and EXPONENTS

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** [CLOCK_MOMENTS, (1)](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/CLOCK_MOMENTS.md#L1-L55)
and [EXPONENTS, (1)](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/EXPONENTS.md#L1-L62).

Use $c_n,\nu,c$ from [[freund_2026_ordinary_collatz_trajectories/four|FOUR]]. Take all starts with
benchmark $L=\nu$ or the visitors with $L=c$. Write $\alpha$
for the supremum of $a>0$ with $(L-c_n)_+=O(n^{-a})$ and
$b$ for the infimum of polynomial exponents bounding time $s$
to the pair on that population. A miss has infinite time.
Here $\sup\varnothing=0$, $\inf\varnothing=\infty$,
$1/0=\infty$ and $1/\infty=0$. The proposed comparison is
$$
 (1-H_2(\log_3 2))/b\le \alpha\le 1/b
$$
with binary entropy in bits. The lower estimate uses the
descent bound of Idris Ali Shaik, Corollary 1.2, as cited in
[EXPONENTS](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/EXPONENTS.md#L74-L82).
The upper estimate uses a single delay.

For uniform $x$ through $X$, put
$Z=(s-\ln X/\nu)/\sqrt{\ln X}$. Below $\alpha$ the moments
of $|Z|$ restricted to the population converge to its density
times the corresponding absolute normal moments with variance
$(\ln 3)^2/(4\nu^3)$. Above $\alpha$ no fixed power of
$\ln X$ bounds the positive-part moments. A stopped transfer
bounds both tails. The source leaves the endpoint open.
No assertion of a positive $\alpha$ is made.
