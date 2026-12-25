---
name: subbarao_2026_same_side_christoffel_words/theorem_1_1
title: "Theorem 1.1, products with several slopes"
desc: |
  An integer return cannot mix primitive lower blocks of
  distinct slopes on one side of log base three of two. The same
  holds with every block upper.
tags: []
sources: []
created: 2026-12-24T16:29:01Z
updated: 2026-12-24T17:27:56Z
---

# Theorem 1.1, products with several slopes

[[subbarao_2026_same_side_christoffel_words/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Report I, p. 2, Theorem 1.1. For $0\le k\le l$ with $\gcd(k,l)=1$,
a lower word has successive prefix counts $\lfloor jk/l\rfloor$,
$0\le j\le l$. An upper word uses ceilings. Concatenate words of
one orientation, using at least two distinct slopes $k/l$, either
all below $\log_3 2$ or all above it. No rotation is the parity
word of an integer returning under $T$ after that many steps. Here
$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Multiple laps
are allowed.

## Argument

The [[subbarao_2026_same_side_christoffel_words/lemma_3_1|bound on the count in a factor]] rules out the
[[subbarao_2026_same_side_christoffel_words/theorem_4_1|excursion required on a cycle]].
Section 5, p. 7, checks the exceptional short cycles. The
[[../wiki/theory/g0_cycles/L15019_mixed_christoffel_words/_index|denominator bound]] excludes one
even when the determinant of two blocks has magnitude greater
than one.
