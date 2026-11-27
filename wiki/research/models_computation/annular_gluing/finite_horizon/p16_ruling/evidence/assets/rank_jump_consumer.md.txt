---
name: theory/models_computation/annular_gluing/L5008_shifted_window_descent/conditional_bound
title: "A conditional bound from rank jumps"
desc: "Finite integer address counting gives a polynomial stopping-time and cumulative-cost bound if the fixed-window inequality holds."
tags: []
sources: []
created: 2026-10-26T10:35:53Z
updated: 2026-10-26T10:35:53Z
---

# A conditional bound from rank jumps

***

Fix \(c\ge8\) and suppose \(P_c\), the assertion on the
[[theory/models_computation/annular_gluing/L5008_shifted_window_descent/_index|claim page]]
with 8 replaced throughout by \(c\). The implication below is
author-recorded; its universal hypothesis is open for \(c=8\).

At each nonterminal integer choose the first certified rank-decreasing
jump. It is an actual segment of length at most \(1+J_c(Sn)\). The
strictly decreasing positive integer ranks already imply that only finitely
many such jumps are possible. If the last endpoint were greater than 1,
\(P_c\) would supply another jump. Thus the actual orbit reaches 1; there
is no residual infinite-climb assumption.

A sharper count uses integer addresses instead of the numerical rank.
For the original start \(m\), set

\[
N=m\,2^{\lceil\lambda_c(m)/10\rceil},\qquad
L=1+c\bigl(\operatorname{bitlength}(N)+1\bigr),\qquad
q=\left\lfloor\frac{N-1}{2}\right\rfloor.
\]

Every jump start has rank at most \(R_c(m)\le N^{10}\), hence address at
most \(N\). These starts are distinct, positive, odd and greater than 1,
so there are at most \(q\) of them. Since \(Sn<2N\), each jump has length
at most \(L\). The hitting time and the whole cost series therefore satisfy

\[
\tau(m)\le qL,\qquad
\sum_{t\ge0}X_c(S^t m)\le\frac9{10}(c+1)qL,
\]

where the per-step bound is supplied by
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007]].
The terminal tail costs zero.

Each scaled walk increment is at most 9, and \(J_c(n)\le H_c(n)\).
Thus \(0\le\lambda_c(n)\le9H_c(n)\le9c\log_2 n\) and

\[
N\le2m^{1+9c/10}.
\]

For \(c=8\) this gives a uniform conditional bound of order
\(m^{41/5}\log m\). Collatz alone has not been shown to imply this
quantitative conclusion or this particular fixed-window predicate.
