---
name: bobcik_2026_exact_depth_asymptotics/theorem_3_1
title: "Theorem 3.1. Joint estimate"
desc: |
  The error summed over all weights has a power saving in mean and almost surely.
tags: []
sources: []
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# Theorem 3.1. Joint estimate

[[bobcik_2026_exact_depth_asymptotics/_index|Source digest]]

***

In the notation of
[[bobcik_2026_exact_depth_asymptotics/theorems_1_1_and_1_2|Theorems 1.1 and 1.2]],
write $w_j^k$ for the number of leaves with $j$ odd steps and
$b_{k,j}$ for the corresponding binomial mass at bias $1/4$.
Theorem 3.1, p. 5, bounds

$$
    E_k=\sum_{j=0}^k |(3/4)^k w_j^k-b_{k,j} f|.
$$

For each $0<u<1/25$, both $\int E_k\,d\eta$ and $E_k$ almost
everywhere are $O(k^{-u})$. Section 5 separates the last
available ternary digit. Section 6 compares the resulting
shifted binomial laws, retaining the count in the maximal
estimate of Appendix B. The sum here is an absolute error
in joint mass. A relative estimate at an individual weight
requires a further argument.
