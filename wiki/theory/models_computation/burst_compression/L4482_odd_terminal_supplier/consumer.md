---
name: theory/models_computation/burst_compression/L4482_odd_terminal_supplier/consumer
title: "A cofinal short odd class in the integral terminal map: consumer"
desc: "A sufficient source-avoidance supplier asks only for a short odd terminal class; the recurrence and full original price are explicit."
tags: []
sources: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:40:00Z
---

# A cofinal short odd class in the integral terminal map: consumer

***

Assume the [supplier](_index.md) for one fixed infinite word. Put
$q=8/9$, $z=128/243$, $F(X)=\sum_{j\ge0}q^{\binom j2+C_j}X^j$.
By [[theory/models_computation/burst_compression/L4480_integral_forward_lift_bound/_index|L4480's forward estimate]], each supplied input gives an
exact relation $R$ of degree at most $L=n^2$, coefficient height at most
$2^{16n^2}$, and odd first-tail constant. With
$r_k=9^LR_k(q)$,

$$\|r\|_\infty\le9^{n^2+1}2^{16n^2}=R_n.$$

Every denominator at $q$ is odd. Positive powers of $q$ have even
numerator, so $m_{n+1}=\sum r_kq^{u_{n+1-k}}$ is a two-adic unit.
[[theory/models_computation/burst_compression/L4479_odd_first_tail_class/_index|L4479 proves that this local odd class is inhabited]], but gives no
height and is not being used as a supplier.

## Direct source avoidance

Let $Q(X)=\sum r_kq^{kM}X^k$, $P=[QF]_{\le M}$,
$t=q^Mz$ and $T=v_2(t)=54n+7$. Exact moment cancellation gives

$$Q(z)F(z)-P(z)=q^{\binom M2+C_M}z^M
\sum_{i\ge n+1}m_it^i.$$

Every $m_i$ is two-adically integral. The first term has valuation
$(n+1)T$, while every later term has valuation at least $(n+2)T$.
Thus the remainder is nonzero. More generally, if $c=\min_kv_2(r_k)$,
the first nonzero moment dominates whenever its valuation is less
than $c+T$. A primitive vector alone does not imply that strict bound.

## Entire original price

The following bounds retain the prefix beginning at the original zero
index. Set $d=2n$. A term of $P(z)$ indexed by $k,j$, $j\le M-k$,
has ternary denominator exponent
$k(2M+5)+j^2+4j+2C_j$. Its maximum is

$$E_*=M^2+4M+d^2+d+2C_{M-d}\le E=328n^2+106n.$$

The endpoint increases with $k$, because its increment is
$2k+2-2\epsilon_{M-k-1}\ge0$. Geometric real bounds give

$$A=3^EP(z),\quad B=3^EQ(z)\in\mathbb Z,
\qquad\max(|A|,|B|)\le5R_n3^E.$$

For remaining degree $a\ge M+n+1$, minimize
$kM+\binom{a-k}{2}$ over $0\le k\le2n$. At the first degree the
minimum is attained at $k=n,n+1$, and subsequent degrees increase it.
Dropping nonnegative coefficient valuations gives

$$v_2(BF(z)-A)\ge V=540n^2+160n+7.$$

Using $3^{41}<2^{65}$,

$$V-\log_2(5R_n3^E)>
\frac{34}{41}n^2-\frac{330}{41}n+1>\frac{n^2}{2}
\quad(n\ge25).$$

If $F(z)=w\in\mathbb Z$ is the value of the same fixed word, then
$Bw-A$ is a nonzero ordinary integer. For sufficiently large supplied
$n$ it has absolute value less than $2^V$ and is divisible by $2^V$,
a contradiction. This proves the conditional exclusion of all ordinary
integer values of binary-ramp series. Dividing a full gcd $g$ subtracts
$v_2(g)$ from precision and $\log_2g$ from height; neither cost may
be dropped.

## Exact scope

This is an alternative to
[[theory/models_computation/burst_compression/L4478_paid_polynomial_pair_supplier/_index|the rank-two family supplier]]. A single odd-tail vector suffices;
no implication to that family statement is asserted. The recurrence
and local odd class are proved. The cofinal input height is open.

For an original positive orbit,
[[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|the accelerated series identity]] supplies the ordinary source
$w=1+b_0$. Arbitrary no-33 schedules and actual H2 extraction remain
open. A changing collection of finite words supplies no such fixed $w$.

The recurrence works for $q=8/25$, but the complete multiplier-five
budget has leading coefficient $524-330\log_2 5<0$. Reflection to
$3x-1$ changes the source to $1-b_0$; its native cycles have bounded
periodic runs, outside the binary-ramp hypothesis. No cycle is excluded.
