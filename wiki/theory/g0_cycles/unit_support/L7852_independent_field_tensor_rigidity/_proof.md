---
name: theory/g0_cycles/unit_support/L7852_independent_field_tensor_rigidity/_proof
desc: |
  Self-contained author proof with its exact scope and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7852_independent_field_tensor_rigidity/_proof

***

Identify multiplication in $L$ with its tensor-product description. The
equation is an equality of simple tensors

\[
 \bigotimes_i x_i+\bigotimes_i y_i=\bigotimes_i1.
\]

Suppose $x_i,y_i$ are linearly independent over $F$ for some $i$.
Flatten the tensor product into its $i$th factor and the complement. If the
two complementary tensors were also independent, the left side would have
matrix rank two, whereas the right side has rank one. Hence the complementary
tensors are proportional. The equality then forces their common direction to
be the tensor of ones. A nonzero simple tensor proportional to the tensor of
ones has every factor proportional to $1$; this follows by applying linear
functionals to all other factors. Therefore $x_j,y_j\in F$ for $j\ne i$,
and $x,y\in F_i$.

If instead $x_i,y_i$ are dependent for every $i$, then $y=cx$ for $c\in F^*$.
The equation implies $c\ne-1$ and $x=(1+c)^{-1}\in F$, proving the same
conclusion. In the number-field unit case, $x,y$ and their inverses are
algebraic integers in $L$. Being in $F_i$, they are integral there as well,
so are units of $F_i$.
