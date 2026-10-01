---
name: library/peres_schlag_2010_lacunary_sequences/theorem_1_1
title: "Theorem 1.1"
desc: |
  A lacunary positive-integer sequence admits a quantitatively separated multiplier.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# Theorem 1.1

***

Source: [[library/peres_schlag_2010_lacunary_sequences/_index|Peres–Schlag]],
arXiv:0706.0223v1, p. 2, with Problem A on p. 1.

There is a universal constant `c > 0` such that, for every `0 < epsilon < 1/4`
and sequence of positive integers `(n_j)_{j≥1}` satisfying
`n_{j+1}/n_j ≥ 1 + epsilon`, some `theta ∈ (0,1)` satisfies

\[
\inf_{j\ge1}\|\theta n_j\|>c\varepsilon|\log\varepsilon|^{-1}.
\]

Here `||x||` is distance to the nearest integer. For the graph with vertex
set `Z` whose edges join `a,b` exactly when `|a-b|` belongs to the sequence,

\[
\chi(G)\le 1+c^{-1}\varepsilon^{-1}|\log\varepsilon|.
\]

**Read status: claims checked; proof not verified.** Section 3 proves the
result using the local lemma developed in Section 2. The constant is
existential in this statement; no numerical value is imported here.

The multiplier is chosen after the sequence. The conclusion is not a
uniform assertion about all multipliers, rational multipliers, or the
multiplier associated with a fixed Collatz starting integer.
