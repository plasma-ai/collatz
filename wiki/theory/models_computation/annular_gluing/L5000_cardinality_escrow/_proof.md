---
name: theory/models_computation/annular_gluing/L5000_cardinality_escrow/_proof
title: "Cardinality escrow for non-return excursions: proof"
desc: "Author-recorded argument for L5000, with its hypotheses and limits explicit."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Cardinality escrow for non-return excursions: proof

***

Write

\[
S(n)=\frac{3n+1}{2^{v_2(3n+1)}},\qquad
j(n)=\lfloor\log_2 n\rfloor,\qquad
D_j=[2^j,2^{j+1})\cap(2\mathbb Z+1)
\]

on positive odd integers. For a finite chart, let \(\tau(n)\) be the first
exit time from \(D_{j(n)}\) and \(E(n)=S^{\tau(n)}n\) its actual exit address.
Set \(\tau(1)=0\), \(E(1)=1\). An interior cycle is retained as an obstruction,
not assigned a finite exit time. A chart with no cycle visits distinct integers,
so \(\tau(n)\le 2^{j(n)-1}\) for \(n>1\).

Starting at a port p, concatenate charts whose exits are upward, stopping at
the first chart whose exit is downward, or at 1. If this climb is finite,
write q(p) for its final port and L(p) for its total number of odd-map steps.
Thus L(p)=0 and q(p)=p when the chart at p already exits downward.
Upward exits for S are skip-free in the annular index. A downward port p in
D_J, with e=E(p), is a non-return when h=j(q(e))<J, and a return when h>=J.
These definitions concern one actual positive integer trajectory.


Define F(j)=2^(j+1)-2 for j>=0, so F(0)=0. For a finite maximal climb set

    beta_2(p)=L(p)+F(j(q(p))).                       (3)

Equivalently, beta_2=F(j)+the full climb escrow, with the actual chart lengths
and exit addresses retained. If a climb never ends, (3) is infinite and is
not a permissible potential; that is an open case, not silently excluded.

**Upward equality: proved.** If E(p) lies above p, their climbs concatenate,
so beta_2(p)=tau(p)+beta_2(E(p)).

**All non-return drops: proved.** Let p be in D_J, e=E(p) below it, and let
the landing climb end at q in D_h with h<J. If e=1, then q=1 and
tau(p)<=2^(J-1)<=F(J). Otherwise write k=j(e)>=1. Upward exits are skip-free,
so the climb visits each annulus k,...,h-1 once. By the distinct-state chart bound,

    K=tau(p)+L(e)
      <= 2^(J-1) + sum_(r=k)^(h-1) 2^(r-1)
      = 2^(J-1)+2^(h-1)-2^(k-1)
      < 2^J
      <= F(J)-F(h).

Thus beta_2(p)>=tau(p)+beta_2(e). No numerical bound on J, tau, or a word
length occurs in this proof. The large allowance is permitted: the criterion
asks for finite values and a lower bound, not a small or logarithmic upper
bound. For h=k the sum is empty and the displayed formula still holds.

**Every return still fails: proved.** If h>=J, the remaining deficit is

    d_2(p)=tau(p)+L(e)+F(h)-F(J)>0.                 (4)

Hence on the domain of finite local charts and finite climbs, the failed port
inequalities are exactly the returns. The scalar-height mismatch of a fixed linear-height rule has been removed uniformly, not merely beyond a larger cutoff.

**First test.** The script checks all odd points below 2048, plus every point
through first descent below the start on 2^k-1 (2<=k<=30) and 10*2^d-1
(1<=d<=25). There are 2356 distinct tested points: 1483 upward equalities,
623 successful non-return drops, and 250 return failures. Testing points which
are not themselves incoming ports is harmless and stronger than needed for
that finite sample. The script also checks the potential on every original
S-edge from those points, including destinations above 2048: among sources
below 2048 there are exactly 126 failed edges, all corresponding to returns.

**Controls, with exact failed inequalities.**

| Map and cycle | Failure of the repaired construction |
| --- | --- |
| 3n-1: 5,7 | Internal D_2 cycle; summing unit descent gives 0>=2. |
| 3n-1: 17,25,37,55,41,61,91 | At port 91, beta_2(91)=126 but tau(91)+beta_2(17)=133. |
| 5n+1: 13,33,83 | At port 83, 126>=129 is false. |
| 5n+1: 17,43,27 | At port 43, 62>=65 is false. |

The universal non-return proof above is for 3n+1 with skip-free upward exits.
The control calculations use the actual control maps and do not assume that
5n+1 has that property.
