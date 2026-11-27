---
name: theory/models_computation/burst_compression/L4485_weighted_tail_certificate/_proof
title: "Weighted first-tail nonvanishing: proof"
desc: "Coordinate valuations remove forced tail content before measuring cancellation."
tags: []
sources: []
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# Weighted first-tail nonvanishing: proof

***

Write $t=q^Mz$ and $T=v_2(t)=54n+7$. Direct coefficient comparison gives

$$Q_r(z)F(z)-P_r(z)=q^{\binom M2+C_M}z^M
  \sum_{i\ge n+1}m_i(r)t^i.$$

Set $a(r)=\min_{r_k\ne0}(v_2(r_k)+3u_{n+1-k})$ and
$\delta(r)=v_2(m_{n+1}(r))-a(r)$. For $h=n+1-k\ge1-n$ and $s\ge1$,

$$u_{h+s}-u_h=sh+\binom s2+
 \sum_{j=0}^{s-1}\epsilon_{M+h+j}\ge s(1-n)+\binom s2.$$

After removing $t^{n+1}$, the term from row $n+1+s$ therefore has valuation
at least $a(r)+s(51n+10)+3\binom s2$. The initial term has valuation
$a(r)+\delta(r)<a(r)+51n+10$. The series converges two-adically, and this
strict minimum proves it is nonzero. No real convergence is used.

For a later first nonzero row $i_0>n$, the same argument uses weights
$3u_{i_0-k}$ and threshold $T+3(i_0-2n)$.

The constant-zero word shows why the weights matter. Clear denominators and
take the primitive integer vector specified by

$$\sum_k r_kq^{k(k+1)/2}X^k=X^n\prod_{i=1}^n(X-q^{-i}).$$

It annihilates rows $1,\ldots,n$ and has coordinate valuations
$v_2(r_{n+j})=3n(n-j)$ after removing a common power of two. The first
tail has a unique minimum at $k=2n$, hence
$a(r)=v_2(m_{n+1}(r))=3n(n-1)/2$ and $\delta(r)=0$.
Before primitive division its height is at most $2^n9^{n(2n+1)}<2^{16n^2}$.
At $n=40,48$ the first valuations $2340,3384$ exceed $T=2167,2599$;
the common-coordinate test $v_2(m_{n+1})<\min_kv_2(r_k)+T$ fails, but the
weighted test applies. These finite examples do not supply arbitrary words.

The same valuation proof holds for $q=8/25$, since $v_2(q)=3$. Its
archimedean consumer has a different denominator price. Ordinary integrality
enters only when a separately supplied same-source identity turns the
nonzero remainder into a nonzero ordinary integer.
