---
name: theory/spine_potential/L10508_ge_difference_coset_escape/_proof
title: "Difference-normal indices supply qualitative coset escape \u2014 proof"
desc: "Finite-field normal Hankel blocks give unbounded cofactor forms with nonzero source residue; their primitive height remains unpaid."
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T22:50:00Z
---

# Difference-normal indices supply qualitative coset escape — proof

***

Work first over $\mathbb F_\ell$ and set $\delta_j=e_{j+1}-e_j$.
If $\delta$ eventually had period $k$, summing $\ell$ periods would
give $e_{j+\ell k}=e_j$ in this field. The embedding of the two
binary digits is injective, so the literal word would be eventually
periodic. Thus $\delta$ is not eventually periodic.

The column operations in
[[theory/spine_potential/L10501_binary_normal_hankel_indices/_index|the determinant-jump argument]]
work over every field. In detail, at a nonzero leading determinant
$D_r$, solve the order-$r$ recurrence over the field. If the first
nonzero discrepancy occurs at $k\ge r$, the same elimination gives

$$
D_{k+1}=(-1)^{b(b-1)/2}D_r a_k^b\ne0,\qquad b=k+1-r,
$$

where $a_k$ is that discrepancy. If there were a last normal index,
all later discrepancies would be zero. Over a finite field the
resulting recurrence is a deterministic map on finitely many states,
and hence eventually periodic. A nonzero initial term at index $t$
supplies an initial normal index $t+1$ by the anti-triangular
determinant; the identically zero sequence is already periodic.
Applying this argument to $\delta$ proves unbounded normal indices.

At such an $s$ let $M_{j,i}=e_{j+i}$ for $0\le j<s,0\le i\le s$.
Augment $M$ by a row of ones. Subtract each preceding column from
its successor, from right to left, and expand against the last row:

$$
\det\begin{pmatrix}M\\1\ \cdots\ 1\end{pmatrix}
 =(-1)^s\det(\delta_{i+j})_{0\le i,j<s}.
$$

The signed $s$-square cofactor vector $c_i=(-1)^{s+i}\det M_{\widehat i}$
annihilates $M$, while its coefficient sum is the augmented determinant.
It is nonzero modulo $\ell$. Its coefficient content therefore is not
divisible by $\ell$; divide that actual content to obtain the stated
primitive vector. Since $128\equiv243$ is invertible modulo 115,
all the integer states satisfy $y_j\equiv106\pmod{115}$. Hence
$Y_0\equiv106P(1)\not\equiv0\pmod\ell$.

The general cofactor estimate in
[[theory/spine_potential/L10499_ge_affine_cofactor_certificate/_index|the cofactor certificate]]
is $H(P)\le(s+1)^{(s+1)/2}/2^s$. Substituting that bound in the full
source price does not tend to zero; the source ceiling certified by
that general bound instead eventually vanishes. The theorem supplies
the certificate's residue condition, not an affordable height estimate.
