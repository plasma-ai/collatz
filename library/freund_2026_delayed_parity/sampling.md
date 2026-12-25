---
name: freund_2026_delayed_parity/sampling
title: "Joint observation of parities and a residue"
desc: |
  The last parity bits and the terminal ternary coordinate
  use a common sequence of bits.
tags: []
sources: []
created: 2026-12-25T00:23:32Z
updated: 2026-12-25T00:23:32Z
---

# Joint observation of parities and a residue

[[freund_2026_delayed_parity/_index|Source digest]]

***

**Read status: claims checked.** In [SAMPLING, §2](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/local/SAMPLING.md#L41-L144)
a reciprocal sample on an interval of ratio three separates
into a short evolution and the paths from fixed sites with
normal weights. For uniform input there are also bounds
on the contribution of the visited sites.

[EARLIER, §§1–4](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/local/EARLIER.md#L40-L247)
keeps a word of $l$ departures immediately before date $n$
and the state at that date modulo $M$. Write
$$
 \nu=\ln 2-\tfrac12\ln 3,\quad a=\tfrac12\ln3,\quad
 s=(\ln X-\nu n)/(a\sqrt n).
$$
For $0\le s\le C\sqrt{\ln n}$ and
$l+\ln M=o(\sqrt n/(1+s))$ the error for bounded tests
is $o(\Phi(-s))$. The contribution before arrival uses
a fair word. Read its bits backwards, continuing with fresh
fair bits. If the successive ones are at positions $S_i$
starting at one, the residue modulo $3^b$ for $b=v_3(M)$ is
$\sum_{i=1}^b3^{i-1}2^{-S_i}$. Use an independent uniform
residue on the factor of $M$ prime to three.

The remaining law uses the cycle averages and an actual
segment of each escaping orbit with a periodic phase factor.
It does not assume existence of parity frequencies on
escaping orbits. For the article's convention, the first bit
observed has date $t=n-l$.
