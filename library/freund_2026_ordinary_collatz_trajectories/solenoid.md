---
name: freund_2026_ordinary_collatz_trajectories/solenoid
title: "Class sizes and gaps at a prescribed phase"
desc: |
  A uniform occupied residue has a Rayleigh multiplicity
  limit and a two-sided limit law for the gaps under tripling.
tags: []
sources: []
created: 2026-12-24T23:44:42Z
updated: 2026-12-24T23:44:42Z
---

# Class sizes and gaps at a prescribed phase

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** For words with $q$ ones let
$N(w)$ denote the offset numerator for the shortcut map.
Fix $z\in\mathbb Z_3$ and let $c_q$ be its least nonnegative
residue modulo $3^q$. Choose labels
$N(w)+c_q\bmod 2^n$ for the words of length $n$.
This is the finite coordinate in
[SOLENOID, §§1–3](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/iris/SOLENOID.md#L1-L173)
with a choice of sign for the ternary parameter.

Uniformly in that coordinate, for label multiplicities $M_v$,
$$
 2^{-n}n^{(1-p)/2}\sum_{v:M_v>0}M_v^p
 \longrightarrow 2\Gamma((p+2)/2)/\sqrt\pi
$$
for $p>-2$, with divergence at and below $-2$. Under uniform
choice of an occupied residue the multiplicity divided by
$\sqrt n$ has limiting density $2xe^{-x^2}$ on $x>0$.

In the zero phase choose a uniform occupied residue and count
the steps on either side to another occupation under tripling.
This includes a return. By [§7](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/iris/SOLENOID.md#L467-L632)
the probability that these counts exceed $r\sqrt n,s\sqrt n$
respectively tends for $r,s\ge0$ to
$$
 \operatorname{erfc}(r)e^{-s^2}+
 \operatorname{erfc}(s)e^{-r^2}-\operatorname{erfc}(r+s).
$$
[Section 9](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/iris/SOLENOID.md#L665-L796)
compares the whole finite pattern on bounded multiples of
this scale at different starting phases in total variation.
In the article the comparison includes a rate.
