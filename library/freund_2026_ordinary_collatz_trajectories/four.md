---
name: freund_2026_ordinary_collatz_trajectories/four
title: "FOUR and LATE"
desc: |
  The harmonic mass at four detects delays.
tags: []
sources: []
created: 2026-12-24T17:58:12Z
updated: 2026-12-24T17:58:12Z
---

# FOUR and LATE

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** [FOUR, (1)](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/FOUR.md#L1-L32)
and [LATE, (1)–(2)](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/LATE.md#L1-L65).

Give vertex $x$ weight $1/x$. The mass $c_n$ at distance $n$
from $4$ has finite total variation and tends to
$c=\nu d(V)$, with $\nu=\frac12\ln(4/3)$ and $V$ the basin of
$1$. The density in FOUR is logarithmic. The
[[../wiki/theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|first-entry theorem]]
also supplies the natural density. The ceiling $c=\nu$ is
equivalent to universal convergence and remains open.

FOUR splits into even and odd parents and compares starting
classes modulo three. The implication from density one uses
a fixed-target visiting bound. LATE uses a weighted average
$\bar c_N$ over dates from $N$ through $2N$. A single start
$x$ still outside the pair at $2N$ forces
$L-\bar c_N\ge a/x-O_{A,\theta}(N^{-A})$ with $a>0$, for every
$A>0$ and fixed $0<\theta<1$ in the weights. Use $L=\nu$
for all starts and $L=c$ if counting eventual visitors only. The estimate assumes the target-uniform supply specified
in LATE. See also [[freund_2026_ordinary_collatz_trajectories/clock_moments|CLOCK_MOMENTS]].
