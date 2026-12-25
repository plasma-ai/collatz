---
name: freund_2026_ordinary_collatz_trajectories/supplied
title: "Sharp inverse frequencies at specified roots"
desc: |
  The optimal limiting frequency occurs along one infinite
  inverse path from each ternary unit.
tags: []
sources: []
created: 2026-12-24T21:17:15Z
updated: 2026-12-24T21:17:15Z
---

# Sharp inverse frequencies at specified roots

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** [SUPPLIED](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/ramanujan/SUPPLIED.md#L1-L35)
uses a hypothesis on independent fixed-duration blocks as
well as a variational principle on the ternary units.
[[freund_2026_ordinary_collatz_trajectories/rigidity|RIGIDITY]] gives the prescribed block
input. The two notes address different steps.

For the inverse moves $z\mapsto2z$ and $z\mapsto(2z-1)/3$,
keep the state a ternary unit. Let $S_i$ be the time of the
$i$th move of the second kind. For $a=H/n>1/p_*$ the
[minimum over roots](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/ramanujan/SUPPLIED.md#L89-L121)
of the number of words with $S_n=H$ and small positive
real offset has logarithm

$$
       n\big(a\ln a-(a-1)\ln(a-1)-\ln3\big)+o(n).
$$

Here a fixed upper bound on the offset can be arbitrarily
small. With any fixed positive loss in the exponent, one
can keep all $S_i-ia$ bounded. Terminal unit classes modulo
$3^k=o(n)$ can be prescribed at the full exponential rate.

The [infinite word construction](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/ramanujan/SUPPLIED.md#L123-L147)
reaches every limiting frequency $0<p\le p_*$ at every root.
It gives a dimension lower bound $H_2(p)-p\log_2 3$ in
the binary prefix metric and equality at almost every
root. The article proves these conclusions directly from
the constant profile theorem. It uses no optimization over
finite policies. The uniform count estimate in the article
also allows $k=o(n)$ terminal trits, with allowance $O(1+k)$
for the deviations at any fixed loss in the rate.
