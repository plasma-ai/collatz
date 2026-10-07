---
name: abram_lagarias_2014_3adic_cantor_intersections/theorem_1_6
desc: |
  Theorem 1.6 constructs finite presentations and computes their 3-adic Hausdorff dimensions.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T05:43:05Z
---

# abram_lagarias_2014_3adic_cantor_intersections/theorem_1_6

[[abram_lagarias_2014_3adic_cantor_intersections/_index|Source card]]

***

## Theorem 1.6

Put \(\Sigma=\{\sum_{j\ge0}d_j3^j:d_j\in\{0,1\}\}\).
For a finite list of integers \(1\le M_1<\cdots<M_n\), define
\[
C(1,M_1,\ldots,M_n)=\{x\in\Sigma:M_ix\in\Sigma\text{ for every }i\}.
\]
There is a terminating algorithm producing a labeled directed graph with a
marked start vertex whose infinite path labels describe exactly the 3-adic
expansions in this set. Its presentation is right-resolving, all vertices
are reachable from the start, and it has at most
\[
\prod_{i=1}^n(1+\lfloor M_i/2\rfloor)
\]
vertices. If \(\beta\) is the Perron eigenvalue of its adjacency matrix,
then \(\beta\) is a real algebraic integer in \([1,2]\), and
\[
\dim_H C(1,M_1,\ldots,M_n)=\log_3\beta\in[0,\log_3 2].
\]
Here the dimension uses the 3-adic metric. We call \(\beta\) the Perron
eigenvalue; the preprint's clause (2) calls it “topological entropy,” although
the dimension formula uses its logarithm.

**Read status: claims checked.** Both clauses of Theorem 1.6, page 7 of
arXiv:1308.3133v1. Proof not verified.

For a Collatz carry model, exact correspondence with these simultaneous
multiplication constraints is an additional obligation. The vertex bound
can grow with the multipliers and gives no uniform infinite-family conclusion.


## Proof location

The labeled proof of Theorem 1.6 is on preprint page 16 of
arXiv:1308.3133v1: clause (1) follows from Theorems 3.1 and 3.3, with the
presentation built by combining Algorithms A and B, and clause (2) from
Theorem 3.4. Proof not verified.
