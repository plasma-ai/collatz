---
name: freund_2026_ordinary_collatz_trajectories/rigidity
title: "Uniform blocks of fixed total duration"
desc: |
  A family of composition blocks gives square integrable
  offsets above the entropy threshold.
tags: []
sources: []
created: 2026-12-24T21:17:15Z
updated: 2026-12-24T21:17:15Z
---

# Uniform blocks of fixed total duration

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** [RIGIDITY](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/RIGIDITY.md#L1-L17)
treats blocks of $b$ positive gaps of total $t$ with first pair
$(1,2)$ or $(2,1)$ and the remaining composition uniform.
Independent uniform blocks give a ternary offset with square
integrable density for all sufficiently large $b$, at
$t=\lfloor b/\theta\rfloor$ for any fixed $0<\theta<p_*$.
Here $p_*$ is the positive root of $H_2(p)=p\log_2 3$.

The [Fourier reduction](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/TRANSFER.md)
yields an obstruction if the square bound fails.
[DELAY](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/DELAY.md) and the remaining
argument in RIGIDITY exclude it using information retained
when revealing parts of a real sum. The article gives a
separate deduction for any alphabet at a common count.
In this example its test compares $2\binom{t-4}{b-3}$ with
$3^b$. The strict inequality needed for the square bound
follows by Stirling's formula. The proof in the article
does not assume the transfer from absolutely continuous
blocks to inverse counting.
