---
name: freund_2026_ordinary_collatz_trajectories/sharp
title: "Powers of the geometric offset"
desc: |
  A strict inequality characterizes the finite moments through
  order two.
tags: []
sources: []
created: 2026-12-24T19:02:43Z
updated: 2026-12-24T19:02:43Z
---

# Powers of the geometric offset

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** [SHARP, (1)](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/SHARP.md#L1-L29)
gives the following criterion. For successive one positions
$s_i$ among independent bits of bias $p$, put
$$
 X=\sum_{i\ge1}3^{i-1}2^{-s_i}\in\mathbb Z_3 .
$$
Its law has a density in $L^q$ of Haar probability precisely
when $(1-p)^q+3^{q-1}p^q<1$ for $1<q\le2$. Necessity extends
above two. At equality the strong moment fails.

[The count argument](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/SHARP.md#L57-L165)
pairs adjacent counts in a long block. Conditioning on these
labels leaves some word choices even at the two extremes.
The change of law of the label sequence must be charged on
the components with finite mean return time. For infinite
mean, [INNOVATIONS](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/INNOVATIONS.md) and
[FORWARD](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/FORWARD.md) use information in a sum of
two real variables. The article gives the argument with a
separate estimate for exact counts. Neither conditioning on
singletons nor the cutoff at block length $15$ is needed for
the statement in SHARP.
