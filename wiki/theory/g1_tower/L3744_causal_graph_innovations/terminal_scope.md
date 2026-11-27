---
name: theory/g1_tower/L3744_causal_graph_innovations/terminal_scope
desc: A single altered coefficient gives bounded causal cost but a linearly growing terminal norm; outer reflection fails while a different paid filter succeeds.
tags: []
sources: []
created: 2026-10-28T10:39:13Z
updated: 2026-10-28T10:39:13Z
---

# theory/g1_tower/L3744_causal_graph_innovations/terminal_scope

***

Let p>=3 and P_p(s)=sum_(j=0)^p s^j-2s^p. Its coefficients are
unimodular. Let h be the length-(p+1) causal minimizer with h_0=1,
and set y_j=sum_(i=0)^j h_i, y_(-1)=0, y_0=1. Its causal objective is

    sum_(j=0)^p |y_j-y_(j-1)|^2
      +sum_(j=0)^(p-1)|y_j|^2+|y_p-2|^2.

The unique minimizer is real, since an imaginary part would add a
positive quadratic form. Its Euler equations are

    3y_j-y_(j-1)-y_(j+1)=0,  1<=j<p,
    2y_p-y_(p-1)=2.

A nonpositive minimum among y_1,...,y_p contradicts these equations
and y_0=1 (propagate a zero minimum to an endpoint). Thus every y_j>0,
and the last equation gives y_p>1. The trial h=1-s has causal cost
seven, so the minimum tau_(p+1)<=7.

For 1<=k<p, direct full convolution and the Euler equation give

    [s^(p+k)]hP_p=y_p+y_(k-1)-2y_k=y_p+y_k-y_(k+1).

Their sum is (p-2)y_p+y_1>p-2. Therefore the omitted terminal energy
is at least (p-2)^2/(p-1), by Cauchy-Schwarz. This proves there is no
universal constant bounding the complete energy of the causal
optimizer by its causal energy on all unimodular coefficient lists.

Reflect the zeros of h in the open unit disk to obtain an outer
polynomial O with |O|=|h| on the circle and O(0)=A>0. Jensen gives
A=exp(integral log|h|), and A^2<=||h||^2<=7. Thus O/A is normalized,
but its complete energy is E_full(h)/A^2 and still grows at least
as (p-2)^2/(7(p-1)). Outer reflection alone does not pay this tail.

A different correction does:

    (1-s)P_p=1-2s^p+s^(p+1),
    ||1-s||^2+||(1-s)P_p||^2=8.

This is a finite unimodular example, not a Collatz orbit or a Haar
average counterexample. It refutes only the stated optimizer and
outer-reflection comparisons. It does not refute existence of other
complete corrections or the infinite compactness argument in the
[proof](_proof.md).
