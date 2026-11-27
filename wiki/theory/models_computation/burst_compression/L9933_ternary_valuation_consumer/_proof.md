---
name: theory/models_computation/burst_compression/L9933_ternary_valuation_consumer/_proof
title: "A ternary valuation gap for the original integer form \u2014 proof"
desc: "A unique finite three-adic minimum supplies nonvanishing; cofinal paid gaps exclude fixed rational values integral at three."
tags: []
sources: []
created: 2026-10-28T05:03:04Z
updated: 2026-10-28T05:03:04Z
---

# A ternary valuation gap for the original integer form — proof

***

Use the notation of the [statement](_index.md), and write
$E_j=j^2+4j+2C_j$. The terms of the finite sum $S_j$ have strictly
decreasing three-adic valuations, since

$$E_{j+1}-E_j=2j+5+2\epsilon_j>0.$$

Thus $v_3(S_j)=-E_j$. With $t=q^Mz$,

$$P(z)=\sum_{k=0}^d r_kt^kS_{M-k},\qquad
k(2M+5)+E_{M-k}=E_*-\Delta_k.$$

The $k$th nonzero summand of $P(z)$ has valuation
$v_3(r_k)+\Delta_k-E_*$. A unique minimum $\mu$ gives
$v_3(P(z))=\mu-E_*$ exactly. Each summand of $Q(z)$ satisfies

$$v_3(r_kt^k)=v_3(r_k)+\Delta_k-E_*+E_{M-k}
\ge\mu-E_*+E_{M-d}.$$

Multiplication by $3^E$ gives the claimed gap, including the case $B=0$.
If $v_3(A)<v_3(B)$, then $A\ne0$. Equality $A=wB$ for a rational
$w$ with $v_3(w)\ge0$ is impossible, with $B=0$ treated separately.

Suppose now that the two-adic value is a fixed rational $w=u/v$, where
$u,v$ are integers and $v\ne0$. The nonzero ordinary integer
$vA-uB$ has two-adic valuation at least $V+v_2(v)$ by L4470, whereas

$$|vA-uB|\le (|u|+|v|)5\|r\|_\infty3^E.$$

An unbounded paid margin contradicts these two inequalities. The same
fixed rational and infinite word are used at every order. Only this last
step consumes rationality or ordinary integrality; all preceding valuations
belong to finite rational numbers. For an original integer source it is
the same original integer, not a shifted or reconstructed source.

For $q=8/25,z=128/3125$, the analogous finite valuation calculation
holds at five. The denominator price becomes $5^E>2^V$, since
$2E-V=16n^2+17n-7>0$. The paid consumer therefore gives no quinary exclusion.
