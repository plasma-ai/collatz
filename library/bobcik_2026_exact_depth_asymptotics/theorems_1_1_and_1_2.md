---
name: bobcik_2026_exact_depth_asymptotics/theorems_1_1_and_1_2
title: "Theorems 1.1 and 1.2. One root and all depths"
desc: |
  The size converges after normalization and the weights approach a binomial law.
tags: []
sources: []
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# Theorems 1.1 and 1.2. One root and all depths

[[bobcik_2026_exact_depth_asymptotics/_index|Source digest]]

***

Use Haar probability $\eta$ on the ternary units. For a root
$a$ chosen once, let $N_k^*(a)$ count the paths of $k$ inverse
shortcut steps that avoid multiples of three. Put
$W_k=(3/4)^kN_k^*$. Theorem 1.1, p. 2, gives a probability
density $f$ positive $\eta$-almost everywhere. For every
$0<u<1/25$, the first norm of $W_k-f$ and its absolute value
at almost every root are $O(k^{-u})$. The starting depth in
the pointwise bound may depend on the root.

Theorem 1.2, p. 3, takes a uniform leaf at depth $k$. At almost
every such root the law of the number of odd steps has total
variation distance $O_a(k^{-u})$ from $\mathrm{Bin}(k,1/4)$
for every $0<u<1/25$. Both assertions follow from the
[[bobcik_2026_exact_depth_asymptotics/theorem_3_1|joint estimate]] by summing
over the counts and then dividing by $W_k$. In §4 the root
law has first-trit masses $3/7$ and $4/7$. It is the tilted
offset law at success probability $1/4$. Neither theorem
specializes to a specified integer root.
