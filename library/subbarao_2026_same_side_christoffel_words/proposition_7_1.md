---
name: subbarao_2026_same_side_christoffel_words/proposition_7_1
title: "Proposition 7.1, equal and complementary digit strings"
desc: |
  Two short digit strings near the start of a positive 9/8 path
  cannot agree or be complementary under an explicit height bound.
tags: []
sources: []
created: 2026-12-24T16:29:01Z
updated: 2026-12-24T17:27:56Z
---

# Proposition 7.1, equal and complementary digit strings

[[subbarao_2026_same_side_christoffel_words/_index|Source digest]]

***

**Read status: claims checked.**

## Statement and argument

Report I, pp. 9–10, Proposition 7.1. Suppose positive integers
$h_i$ and bits $s_i$ satisfy $8h_{i+1}=9h_i+s_i$. Equal strings of
length $r$ at $i<j$ imply $8^r\mid h_j-h_i$. Complementary strings
give $8^r\mid h_j+h_i+1$. For $j\le J$ both possibilities are
excluded if $2(h_0+1)(9/8)^J\le8^r$.

Subtract the recurrences or add them with a shift of one. The
tested integer is strictly between zero and $8^r$. The
[[../wiki/theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|two-block count]]
uses the same class of starts. The restriction here also applies
to overlapping factors in a finite prefix.
