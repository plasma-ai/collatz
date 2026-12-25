---
name: inselmann_2024_real_collatz/conjecture_4_3
title: "Conjecture 4.3. One path through the rows"
desc: |
  The balanced ternary graph should have one path through all integer rows for almost every positive real parameter.
tags: []
sources: []
created: 2026-12-24T22:55:16Z
updated: 2026-12-24T22:55:16Z
---

# Conjecture 4.3. One path through the rows

[[inselmann_2024_real_collatz/_index|Source digest]]

***

## Statement and definitions

For $x>0$ put $z_n=(3/2)^n x$ for every integer $n$. Row $n$
retains position $v$ when the digit there in the balanced
ternary expansion of $z_n$ is nonzero. The digits are $-1,0,1$.
At a choice of expansions take the tail of ones. For
$y=3^{-v}z_n$ the integer $[y]$ obtained by rounding ties down
is the truncation through position $v$, rescaled by $3^{-v}$.
Thus $3\nmid[y]$ is the vertex condition. Its successor in the
next row has position $v$ if $[y]$ is odd and $v+1$ otherwise.
When $v<0$ the odd denominator in the unscaled truncation
does not affect the parity. Lemma 4.1 and the definition
on [p. 16](https://arxiv.org/pdf/2401.17241v1#page=16)
give the restricted graph.

Conjecture 4.3 on [p. 17](https://arxiv.org/pdf/2401.17241v1#page=17)
asks for uniqueness of a directed path through all integer
rows for Lebesgue almost every $x>0$. We index the vertex
$(n,v_n)$ by row $n$, as in the displayed construction on
that page. Translating the parameter of the same sequence
of vertices gives the same path. Theorem 4.2 gives uniqueness
on a comeager set.

## Use

Following an edge applies the map of
[[inselmann_2024_real_collatz/conjecture_1_4|Conjecture 1.4]] to $y$.
Even after almost sure entry is known, one must exclude a
second infinite history merging with the path inside $I$.
