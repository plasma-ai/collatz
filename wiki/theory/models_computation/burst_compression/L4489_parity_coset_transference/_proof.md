---
name: theory/models_computation/burst_compression/L4489_parity_coset_transference/_proof
title: "Transference for a specified parity coset: proof"
desc: "A short odd lattice vector and the shortest representative of its twisted dual coset have reciprocal prices up to an explicit rank factor."
tags: []
sources: []
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# Transference for a specified parity coset: proof

***

The set $D_\psi$ is one nonzero coset of $\Lambda^*$ inside
$\tfrac12\Lambda^*$; its origin is excluded, so both positive minima
exist. An odd primal vector pairs with every twisted dual vector in a
nonzero half-integer. Cauchy--Schwarz proves the lower bound.

For the upper bound take a size-reduced LLL basis $v_1,\ldots,v_b$ with
parameter $3/4$, and let $j$ be its first odd index. Write
$\beta_i=\|v_i^*\|_2$ for its Gram--Schmidt lengths. The LLL inequality
gives $\beta_i^2\le2\beta_{i+1}^2$. Size reduction therefore gives

$$\|v_j\|_2^2\le\beta_j^2+\tfrac14\sum_{i<j}\beta_i^2
 \le2^{j-1}\beta_j^2.$$

Let $D_i$ be the dual basis, $\langle D_i,v_k\rangle=\delta_{ik}$.
The coset has representative
$y_0=\tfrac12\sum_{i\ge j}\psi(v_i)D_i$ in
$\operatorname{span}(D_j,\ldots,D_b)$. Subtracting integer multiples
of these dual basis vectors preserves the coset. Nearest-plane reduction
in the reverse order $D_b,\ldots,D_j$ leaves Gram--Schmidt components of
absolute value at most half the corresponding lengths $\beta_i^{-1}$.
Thus some $y\in D_\psi$ satisfies

$$\|y\|_2\le\tfrac12\sqrt{\sum_{i=j}^b\beta_i^{-2}}
 <\frac{2^{(b-j+1)/2}}{2\beta_j}.$$

Multiplying these estimates and using the two minima proves the claimed
upper bound (indeed the displayed estimate is strict). For rank one the
product is exactly $1/2$, consistent with the stated weaker upper bound.

For completeness, LLL basis existence here does not assume rational Gram
entries. Starting from any lattice basis, size reduction and swaps decrease
the usual product of squared prefix covolumes by a fixed factor at each
swap. Each prefix exterior product is a nonzero point of a discrete
exterior lattice and has a positive norm lower bound. The product cannot
decrease indefinitely. This proves existence in an arbitrary Euclidean
lattice and justifies the basis used above.
