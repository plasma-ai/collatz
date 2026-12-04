---
name: theory/spine_potential/L10501_binary_normal_hankel_indices/_proof
title: "Unbounded normal indices for a nonperiodic binary word: proof"
desc: "An elementary determinant-jump proof that non-eventual periodicity supplies arbitrarily large nonsingular leading Hankel blocks."
tags: []
sources: []
created: 2026-10-28T20:06:14Z
updated: 2026-10-28T20:06:14Z
---

# Unbounded normal indices for a nonperiodic binary word: proof

***

**Standing.** Complete author-recorded argument; no independent review.

If the first 1 occurs at position $t$, the leading $(t+1)$-square
matrix is anti-triangular with anti-diagonal 1. Thus $D_{t+1}=\pm1$.
The all-zero word is eventually periodic and is outside the hypothesis.

Given $D_r\ne0$, solve the stated $r$ equations over $\mathbb Q$.
If every later discrepancy $e_i$ also vanishes, the next bit is
determined by its preceding $r$ bits. The actual binary word then
evolves on a finite set of $r$-bit states by a deterministic map, so it
is eventually periodic. Hence there is a first nonzero $e_k$, $k\ge r$.

In the leading $(k+1)$-square Hankel matrix, replace columns $j=k,k-1,
\ldots,r$, in that descending order, by
$C_j-\sum_{\ell<r}a_\ell C_{j-r+\ell}$. The columns being
subtracted have not yet been altered. The new entry at $(i,j)$ is
$e_{i+j-r}$. The upper right $r$-by-$b$ block is zero, since its
discrepancy indices are below $k$. The lower right $b$-square block
is zero above its anti-diagonal and has $e_k$ on that anti-diagonal.
Therefore

$$D_{k+1}=D_r(-1)^{b(b-1)/2}e_k^b\ne0.$$

The same operations in a leading matrix of size $m$, $r<m<k+1$,
give a zero first row in its lower right block, and hence $D_m=0$.
Iterating either supplies unbounded normal indices or supplies an
eventual recurrence, which has just been excluded.

For a hypothetical positive GE source, eventual periodicity of the
digits is impossible by the
[[research/spine_potential/ge_bin_source_forms/dictionary|ordinary-source dictionary]].
At a normal index $r\ge2$, take $s=r-1$ and $d=2s$. The matrix
$\widehat H$ in
[[theory/spine_potential/L10500_ge_terminal_shadow_rank/_index|the rational-rank consumer]]
contains the nonsingular leading $r$-square block. This supplies
unbounded rank windows, without a bound on their determinants or
integral lift costs.

The finite evidence checks the displayed jump and all intervening
zero determinants for all 3,748 supported first jumps among length-12
binary words. The infinite statement follows from the argument above,
not from this finite check.
