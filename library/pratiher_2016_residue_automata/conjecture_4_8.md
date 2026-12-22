---
name: pratiher_2016_residue_automata/conjecture_4_8
title: "Conjecture 4.8 on the two largest masses of the Syracuse law"
desc: |
  Identifies the two requests on page 8 of Pratiher's version 9.
  The first concerns the limiting size of the second mass and the
  other singles out the mode at every positive depth.
tags: []
sources:
  - https://arxiv.org/abs/1608.03600v9
created: 2026-12-21T20:56:46Z
updated: 2026-12-21T20:56:46Z
---

# Conjecture 4.8 on the two largest masses of the Syracuse law

[[pratiher_2016_residue_automata/_index|Source digest]]

***

## Statement

In Pratiher, [version 9, p. 6](https://arxiv.org/pdf/1608.03600v9#page=6),
Proposition 4.2(b), equation (6), take independent positive integers
$g_i$ with $\Pr(g_i=j)=2^{-j}$ for $j\ge1$. For $k\ge1$ let $\pi_k$
be the law on $\mathbb Z/3^k\mathbb Z$ of
$$
 X_k=\sum_{i=1}^k 3^{i-1}2^{-(g_1+\cdots+g_i)}.
$$
The negative powers use the inverse of two in the residue ring.
Write $C_*=\lim_{k\to\infty}2^k\pi_k(-1)$ for the normalization
in Theorem 4.5 on p. 8, attributed there to Winkler.

[Conjecture 4.8, p. 8](https://arxiv.org/pdf/1608.03600v9#page=8)
asks for both assertions.

1. For a constant $\beta<1$ estimated there at about $0.753$,
   $2^k\max_{x\ne-1}\pi_k(x)$ tends to $\beta C_*$.
2. For each $k\ge1$, every $x\ne-1$ has $\pi_k(x)<\pi_k(-1)$.

The maximum ranges over residue classes at the indicated depth.
The numerical estimate specifies no error interval. A strict
limiting gap implies the second assertion for large $k$ only.
The conjecture also asks for all the smaller depths.

## Scope

The source supplies no proof of Conjecture 4.8. Question Q3
on [p. 23](https://arxiv.org/pdf/1608.03600v9#page=23)
calls 4.8 a theorem in its cross-reference. The displayed item
on p. 8 is labeled a conjecture. The discussion after
Proposition 4.7 suggests testing the residues
$-1+3^j/2^{j+1}$ for $0\le j<k$. Proving one of them is
second requires comparing it with the entire distribution.

This is a question about the [[tao_2019_almost_all_orbits/_index|Syracuse random variables]]. A bound for their largest point mass alone
gives no control on a prescribed starting integer.
