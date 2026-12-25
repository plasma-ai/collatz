---
name: freund_2026_delayed_parity/records
title: "One terminal congruence and sparse lists"
desc: |
  A single class modulo nine suffices. A growing list
  can have both relative size and baseline tending to zero.
tags: []
sources: []
created: 2026-12-25T00:23:32Z
updated: 2026-12-25T00:23:32Z
---

# One terminal congruence and sparse lists

[[freund_2026_delayed_parity/_index|Source digest]]

***

**Read status: claims checked.** Take $X=(4/3)^{n/2}$ and
choose $x$ uniformly through $X$. In [SAMPLING](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/local/SAMPLING.md#L1-L144)
the comparison value for $T^n x\equiv8\bmod9$ is $11/63$.
It is half of the probability from two geometric gaps.
Two consecutive odd departures suffice for this congruence.
The usual cycle never produces it. A positive lower bound
for the excess follows from any failure to visit one.

In [RECORDS, §§1–2](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/local/RECORDS.md#L1-L107)
put $\beta=5/8$. For $a\to\infty$, $a=o(\sqrt n)$,
take the residues $w(0)$ modulo $3^a$ for words starting with
one, having $a$ ones and more than a proportion $\beta$ of
ones in each nonempty suffix. The draft bounds the number by
$O(3^{0.964a})$. At strict records of the number of odd
departures minus $\beta$ times the date, cutting at the last
$a$ odd steps gives a word on the list. This yields a criterion
with zero baseline. The draft also gives a test on a final
block of parities.
