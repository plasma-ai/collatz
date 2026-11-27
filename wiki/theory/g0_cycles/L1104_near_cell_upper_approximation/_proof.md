---
name: theory/g0_cycles/L1104_near_cell_upper_approximation/_proof
title: "Near cells and best upper rational approximations: proof"
desc: "An elementary determinant and denominator argument, including every gcd."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# Near cells and best upper rational approximations: proof

***

Write h=h_0 and u=u_0. Then u/h<a/k and ah-ku=1. If u/h>alpha,
the fraction u/h lies strictly between alpha and a/k and has denominator
h<k, so the stated criterion fails. Equality u/h=alpha is impossible,
since an equality 2^u=3^h contradicts unique prime factorization.

Suppose u/h<alpha. If u/h<p/q<a/k, the positive integers

    r=aq-kp,       s=hp-uq

satisfy q=rh+sk. Hence q>=h+k>k. In particular there is no fraction of
denominator at most k between alpha and a/k. This proves both implications
without a continued-fraction theorem.

For (A,K)=g(a,k), the Bezout equation is ah-ku=1. Its solutions are
h=h_0+tk and u=u_0+ta. The condition 1<=h<gk gives exactly 0<=t<g.
Successive ratios strictly increase, since

    (u+a)/(h+k)-u/h=(ah-ku)/(h(h+k))=1/(h(h+k))>0.

They approach a/k from below. Their ratios below alpha therefore form an
initial segment. Such a segment is nonempty exactly when its first term
is below alpha, which is the criterion already proved. A noncoprime cell
can have both near and far choices; only classification by the least
positive h gives a disjoint partition.
