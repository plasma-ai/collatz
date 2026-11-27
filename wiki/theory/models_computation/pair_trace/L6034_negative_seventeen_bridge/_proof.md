---
name: theory/models_computation/pair_trace/L6034_negative_seventeen_bridge/_proof
desc: "An explicit negative-seventeen center collision gives smaller unit heads on whole noncontracting binary cylinders."
tags: []
sources: []
created: 2026-10-27T09:30:02Z
updated: 2026-10-27T09:30:02Z
---

# theory/models_computation/pair_trace/L6034_negative_seventeen_bridge/_proof

***

Words are chronological. The formal letters are $F_0(x)=x/2$ and
$F_1(x)=(3x+1)/2$, and the word clock is
$A_w=3^{\#1w}/2^{|w|}$. A unit is an integer prime to 3.

Direct affine evaluation yields

\[
 F_u(-17)=-17,\qquad F_X(-17)=F_Y(-1)=205/512.
\]

The literal run of $n$ gives $n+17=2^{11k}h$ with $h$ a positive
integer. Thus

\[
 m=3\,2^{7k-4}h-1
\]

is a positive integer prime to 3. Also

\[
 n-m=2^{7k-4}(2^{4k+4}-3)h-16>0.
\]

The original length and odd count are $11k+9,7k+1$; the donor's are
$7k+5,7k$. The all-ones prefix fixes $-1$, so the common center image
and equal slopes give $F_V(m)=F_W(n)$. Integer endpoints force all
intermediates to be literal: the first incorrect parity would create
a binary denominator that grows thereafter. The full incoming guard is
$2^{7k+5}x_t-C_V=3^{7k}m$, and the relative clock is $2^{4k+4}/3$.
For $k\geq2$ the donor has more than four initial ones and the
original has zero at position four. At $k=1$ they already differ at
position three.

Every prefix of $u$ has multiplier at least one. In $X$ the minimum
clock occurs after eight zeros; the subsequent odd letter increases it.
Thus the exact noncontraction criterion is
$(2187/2048)^k\geq256$. Integer comparisons at 84 and 85 establish
threshold 85. No actual first-descent assumption has been used.

A prescribed binary word of length $11k+9$ occupies one residue modulo
$2^{11k+9}$, of mass $2^{-11k-9}$. Substituting
$K=2^{4k+4}/3$ gives $2^{-11k-9}=4\,3^{-11/4}K^{-11/4}$.
This is one explicit family, not the distribution of all bridges.

For $k=1$ the canonical example is $n=169967$, $m=1991$ and gain
$256/3$. The finite evidence tests four binary lifts at each of
$k=1,2,3,8,31,85,128$, all complete words and full guards.
The plus-five version fails both the proposed center and collision
identity. Sign conjugation preserves the formal minus identity but
provides no positive-cycle exclusion.
