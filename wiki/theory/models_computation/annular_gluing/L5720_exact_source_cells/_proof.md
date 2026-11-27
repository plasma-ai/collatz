---
name: theory/models_computation/annular_gluing/L5720_exact_source_cells/_proof
title: "Exact source extension and complete horizon cells"
desc: "Algebraic proof of the residue lift, horizon partition, monotone rank cuts and fixed-source zero-digit property."
tags: []
sources: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T09:49:39Z
---

# Exact source extension and complete horizon cells

**Verification record.** Author-recorded proof of L5720. The implementation
calibrations are finite evidence, not an independent verification.

## Fixed-word notation

Let a word \(a_0,\ldots,a_{L-1}\), with \(L\ge1\), have positive integer
letters. Set

\[
A_0=C_0=0,\quad P_t=3^t,\quad
A_{t+1}=A_t+a_t,\quad C_{t+1}=3C_t+2^{A_t},\quad
b_t(m)=P_tm+C_t,\quad w_t=19t-10A_t.
\]

The formal state is \(n_t=b_t/2^{A_t}\). A positive odd integer source has
exactly this valuation prefix if and only if

\[
m\equiv r_L:=(2^{A_L}-C_L)P_L^{-1}
\pmod {2^{A_L+1}}.                                      \tag{1}
\]

Indeed this congruence makes the endpoint odd, and backwards induction
makes each earlier endpoint odd with the prescribed exact division.
Conversely an actual prefix satisfies (1). The inverse exists because
\(P_L\) is odd. Positivity is automatic for an actual positive source;
in the formal interval construction impose \(b_s\ge2^{A_s}\) for every
retained \(s\), since actual integer endpoints are at least 1.

## The new source digit

At a prefix of length \(\ell\), write \(A,C,P,r\) for the current data,
take \(0<r<M=2^{A+1}\), and put \(N=(Pr+C)/2^A\), an odd integer.
The possible sources in \([l,u]\) are \(r+My\), with

\[
\left\lceil\frac{l-r}{M}\right\rceil\le y\le
\left\lfloor\frac{u-r}{M}\right\rfloor.                 \tag{2}
\]

For a proposed next valuation \(a\), the exact child is

\[
\begin{aligned}
z&=\left(2^{a-1}-\frac{3N+1}{2}\right)(3P)^{-1}\pmod {2^a},
       &&0\le z<2^a,\\
r'&=r+Mz,&
A'&=A+a,\quad P'=3P,\quad C'=3C+2^A.
\end{aligned}                                                       \tag{3}
\]

To see this, the next numerator at \(r+Mz\) is \(3N+1+6Pz\).
Its congruence to \(2^a\) modulo \(2^{a+1}\), divided by 2, is (3).
The remaining parameter satisfies \(y=z+2^ay'\), so its interval follows
from (2) by another exact ceiling and floor. Each positive-integer member
has one finite next valuation. Thus the children partition the parent
member set. This statement is not a partition of all odd 2-adic sources:
a zero next numerator there would have no finite valuation.

For the full annulus \([2^k,2^{k+1}-1]\), if \(A\le k-1\), every odd
residue has exactly \(2^{k-A-1}\) members. At \(A=k-1\) the unique member
is \(r+2^k\), not \(r\). If \(A\ge k\), at most one member remains and
an occupied class has \(m=r\). Since the later modulus only grows, every
actual child then has \(r'=r=m\), hence \(z=0\). This is a property of the
unchanged integer source. It does not prevent pruning a smaller feasible
interval before the whole annulus becomes a singleton.

## All supporting horizons

Write \(H(n)=\lfloor\log_2(n^{16})\rfloor\). The absolute horizon is

\[
K_t=A_t+H(n_t)=\lfloor\log_2(b_t^{16})\rfloor-15A_t.
\]

Its last address \(j_t\) is specified exactly by

\[
2^{A_{j_t}+15A_t}\le b_t^{16}<2^{A_{j_t+1}+15A_t}.      \tag{4}
\]

Thus the integer transition \(K_t\ge A_s\) occurs precisely at

\[
m\ge \left\lceil
\frac{\lceil 2^{(A_s+15A_t)/16}\rceil-C_t}{P_t}
\right\rceil.                                         \tag{5}
\]

The inner ceiling is exact: take four successive integer square roots of
\(2^{A_s+15A_t}\), adding one unless the exponent is divisible by 16.
No approximate logarithm decides a boundary.

The shifted candidate endpoint is \(T=j_1\). It is nondecreasing with
the source. Partition the source interval at all transitions (5), for
\(0\le t\le\min(L-1,j_1(u))\) and every retained \(A_s\). On each
resulting integer cell, all needed \(j_t\), \(T\), and maxima

\[
\mu_t=\max_{t\le s\le j_t}w_s
\]

are fixed, provided every \(j_t<L\). If a required address reaches \(L\),
the cell is **incomplete** and is not pruned as a completed failure or
success. The strict exit \(A_{j_t+1}>K_t\) makes every complete decision
stable under later word extension.

## Real failure interval and integer occupancy

Define \(\lambda(n_t)=\mu_t-w_t\) and \(R(n_t)=n_t^{10}2^{\lambda(n_t)}\).
Within a complete cell, \(R(n_t)\ge R(m)\) is exactly

\[
b_t(m)^{10}\ge m^{10}2^{19t+\mu_0-\mu_t}.              \tag{6}
\]

For \(t>0\), \(C_t>0\). Hence \(b_t/m=P_t+C_t/m\) strictly decreases
with \(m\). Every (6) cuts out an initial integer interval, and their
intersection is an initial interval \([l',u']\), possibly empty. Exact
integer comparison and bisection find its endpoint. Intersecting it with
(1) now gives precisely the actual integer failures represented by the
word, because (4), (6), positivity, and exact valuations have all been
imposed on the same source. Emptiness is precisely

\[
\left\lceil\frac{l'-r_L}{2^{A_L+1}}\right\rceil>
\left\lfloor\frac{u'-r_L}{2^{A_L+1}}\right\rfloor.       \tag{7}
\]

Nothing in the proof establishes (7) for every complete failing cell.

## Native controls

For the odd map \(dn+b\), use \(P_t=d^t\),
\(C'=dC+b2^A\), and replace \(3N+1,3P\) in (3) by \(dN+b,dP\).
The congruences and horizon partition still hold. For \(3n-1\),
\(C_t<0\), so (6) instead cuts out a terminal interval; the code handles
this sign. The cycles through 5 and 17, and the \(5n+1\) cycles through
13 and 17, remain occupied failures at their minimum-rank points
5, 17, 13, and 27 respectively. The construction is an exact description,
not a rule excluding native cycles. A future uniform exclusion must use
more: positive literal carry fails for the minus map, and
\(10\log_2 3<19\) fails with 5 in place of 3.
