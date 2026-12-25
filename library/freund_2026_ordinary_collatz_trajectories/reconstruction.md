---
name: freund_2026_ordinary_collatz_trajectories/reconstruction
title: "Parity counts from rows of numerators"
desc: |
  One table of multiplicities modulo two suffices. A longer
  table needs only the support and permits translations.
tags: []
sources: []
created: 2026-12-24T23:44:42Z
updated: 2026-12-24T23:44:42Z
---

# Parity counts from rows of numerators

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** Split the residues modulo
$2^{k+n}$ into rows by their low $k$ bits.
In [SOLENOID, §5](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/iris/SOLENOID.md#L248-L361)
at zero phase take $k\ge4$, $n+1\le2^{k-2}-k+2$.
Given the integer numerators at length $k$, the multiplicities
modulo two in $n+1$ selected rows determine $J_j(t)$,
the number of odd departures in the first $j$ steps, for
every $j\le n$ and every starting class $t\bmod 2^j$. The calculation takes place over
the group ring of the cyclic group of order $2^n$ over
$\mathbb F_2$.

[Sections 6–8](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/iris/SOLENOID.md#L362-L664)
give a support test and a linear statistic at an isolated
point. For [§10](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/iris/SOLENOID.md#L797-L966) take $n=4m$
and $k\ge16n^2$ with a prescribed phase. At sufficiently
large $m$ one can read the counts through $m$ from the
unordered support rows despite independent cyclic translations.
The article uses histograms of distinct residues reduced modulo
$2^m$ within rows. It shortens the suffix and proves a bound
for errors affecting whole histograms. The orientation of
each cycle is kept.
