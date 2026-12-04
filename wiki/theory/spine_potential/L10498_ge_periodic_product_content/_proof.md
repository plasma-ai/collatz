---
name: theory/spine_potential/L10498_ge_periodic_product_content/_proof
title: "Exact content of the periodic-root product: proof"
desc: "Exact shared-prefix valuations of a positive periodic-root product, with its failed uniform height comparison."
tags: []
sources: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T16:55:00Z
---

# Exact content of the periodic-root product: proof

Each $A_w$ is between 0 and $D_k$, because
$\sum_{j<k}p^{k-1-j}q^j=(p^k-q^k)/(p-q)$. Thus the roots of $G_k$
lie in $[-1,0]$. For $y>0$ all factors are positive and at most
$D_k(y+1)$; at least one is strictly smaller. This proves the strict
real bound. At $y=0$ and $y=-1$ the product vanishes, preserving both
constant controls.

For the actual word $v$, the finite recurrence gives
$$D_ky+A_v=q^k\frac{y_k-y}{R}.$$
The rational displacement has nonnegative binary valuation because
$y_k-y$ is an ordinary integer and $R$ is odd. Thus the matching
factor has valuation at least $7k$.

If another word first differs at position $m<k$, then
$v_2(A_w-A_v)=7m$, since its first nonzero term is an odd multiple of
$q^m$ and all later terms are divisible by $q^{m+1}$. The matching
factor has larger valuation, so $v_2(D_ky+A_w)=7m$. There are
$2^{k-m-1}$ words with this first difference. Hence
$$
v_2(G_k(y))=7k+v_2((y_k-y)/R)
 +7\sum_{m=0}^{k-1}m2^{k-m-1}
 =7(2^k-1)+v_2((y_k-y)/R).
$$
For positive $y$ the orbit is strictly increasing, so the displacement
is nonzero. Finally $D_2=p+q=371$ and $D_k$ increases with $k$.
Consequently $[D_k(y+1)]^{2^k}>q^{2^k-1}$ for $k\ge2$. This defeats
only this uniform product upper bound. Extra source-dependent
displacement divisibility or a different nonlinear construction is
not ruled out.


## Verification record

Author-recorded complete argument. The linked finite evidence checks the stated examples and algebraic specializations. It supplies no independent review of the general proof and no standing for GE_bin. No external theorem is imported as an unproved arithmetic stopping premise.
