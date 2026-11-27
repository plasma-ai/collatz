---
name: theory/models_computation/burst_compression/L4477_degree_square_full_span/_refutation
title: "A degree-nine specialization misses one direction"
desc: "Exact small coefficient matrices give a rank-three image in a rank-four local kernel."
tags: []
sources: []
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T01:40:00Z
---

# A degree-nine specialization misses one direction

***

Take $n=3$, $M=24$ and local bits at indices $18,\ldots,26$ equal to
$001000000$. All other bits may be zero. The matrix in L4476 is explicitly

$$A(Y)=\begin{pmatrix}
1&1&Y&Y^3&Y^6&Y^9&Y^{14}\\
Y&1&1&Y&Y^3&Y^6&Y^9\\
Y^3&Y&1&1&Y&Y^3&Y^6
\end{pmatrix}.$$

Expanding $A(Y)R(Y)=0$ by coefficients at degree bounds $L=8,9,10$
gives $\kappa_8=16$, $\kappa_9=19$, $\kappa_{10}=23$.
The retained checker constructs these matrices directly and computes their
rational ranks; the dimensions at all $0\le L\le12$ give basis degrees
$2,4,5,10$. By L4476's exact evaluation identity,

$$\dim\operatorname{ev}_{8/9}(K_9)=19-16=3,
\qquad\dim\operatorname{ev}_{8/9}(K_{10})=23-19=4.$$

The full specialized kernel has dimension four by L4471. Thus $L=n^2=9$
fails to span it. This proves the refutation of the stated all-order claim.

For clarity, the failure concerns a vector-space dimension, independent of
which integer kernel algorithm is used. At degree nine a saturated
coefficient-kernel construction has maximum coefficient height one, paired
evaluation rank two and conservative complete margin at least $104$ bits.
At degree ten, coefficient height one gives full local rank four and largest
selected specialized vector of $33$ bits. Thus the same input does not
refute source-avoiding pair selection.

The exact finite check covers all $8+64+512=584$ local words at $n=1,2,3$.
There are $26$ full-spanning failures at $n=3$, and all have pair rank two
at degree nine. All $576$ words at $n=2,3$ have paid pair rank two. At
$n=1$ the words $010$ and $110$ have pair rank one, as already required
by L4471's boundary. This finite coverage is not a cofinal assertion.
