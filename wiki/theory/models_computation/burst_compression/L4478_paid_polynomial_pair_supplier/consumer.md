---
name: theory/models_computation/burst_compression/L4478_paid_polynomial_pair_supplier/consumer
title: "The complete consumer of a paid polynomial pair family"
desc: "The anchor at 18n pays the entire prefix and leaves a growing integer-divisibility margin."
tags: []
sources: []
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T01:40:00Z
---

# The complete consumer of a paid polynomial pair family

***

Assume the [supplier](_index.md), and suppose the two-adic series of its
**same fixed** binary word has an ordinary integer value $w$. For each supplied
order, use $L=n^2$ and $r=9^LR(8/9)$ for the members of its family. Then

$$\|r\|_\infty\le9^{n^2+1}2^{16n^2}.$$

The local equations are exactly the $n$ vanishing coefficients at
$M+1,\ldots,M+n$. No earlier prefix is discarded.

## Denominator, real size and precision

A term indexed by $k$ and $j\le M-k$ of $P(z)$ has ternary denominator
exponent
$k(2M+5)+j(j-1)+2C_j+5j$. This increases in $j$, and its endpoint is
$M^2+4M+k^2+k+2C_{M-k}$. As $k$ increases by one its increment is
$2k+2-2\epsilon_{M-k-1}\ge0$. Thus

$$E_*=M^2+4M+d^2+d+2C_{M-d}
\le328n^2+106n=E$$

clears every denominator of $P(z)$ and $Q(z)$ for $M=18n$, $d=2n$.
Writing $t=q^Mz<1/2$, the real partial sums are at most $243/115$;
therefore the geometric bound gives

$$A=3^EP(z),\ B=3^EQ(z)\in\mathbb Z,\qquad
\max(|A|,|B|)\le5\|r\|_\infty3^E.$$

For every remaining degree $a\ge M+n+1$, minimize
$kM+\binom{a-k}{2}$ over integer $0\le k\le2n$ and drop the
nonnegative coefficient valuations and $C_{a-k}$. At the first degree
the minimum occurs at $k=n,n+1$, and later degrees only increase it.
The full infinite tail therefore has valuation at least

$$V=\frac{3M(M+2n+1)}2+7(M+n+1)=540n^2+160n+7.$$

Consequently, with $\lambda=\log_2 3$,

$$\begin{aligned}
V-\log_2(5\|r\|_\infty3^E)
&\ge(524-330\lambda)n^2+(160-106\lambda)n+7-\log_2 45\\
&>\frac{34}{41}n^2-\frac{330}{41}n+1>\frac{n^2}{2}
\qquad(n\ge25).
\end{aligned}$$

Use $3^{41}<2^{65}$ and $7-\log_2 45>1$; the last difference is
$n(27n-660)/82+1>0$. Dividing a full evaluated gcd $g$ improves the
precision-minus-log-height difference by $\log_2g-v_2(g)\ge0$.

## Fixed-source contradiction and exact scope

Pair rank two provides a member with $Bw-A\ne0$, since the equation
$A=wB$ defines a line. For sufficiently large supplied $n$,

$$0<|Bw-A|\le(|w|+1)5\|r\|_\infty3^E<2^V
\le2^{v_2(Bw-A)},$$

an impossibility for an ordinary integer. The family member may vary with
$n$, while $w$ and the infinite word remain fixed. No real/two-adic
identification is used.

A local pair-rank test may use a convenient diagnostic prefix. To justify
this precisely, put $b=M-d$, $a_j=q^{\binom j2+C_j}$ and

$$T_h=\sum_{j=1}^h q^{bj+\binom j2+C_{b+j}-C_b}z^j.$$

Then

$$Q(z)=\sum_k r_kt^k,\qquad
P(z)=S_bQ(z)+a_bz^b\sum_k r_kt^kT_{d-k}.$$

Altering the earlier prefix changes $S_b$ and a nonzero scalar $a_bz^b$,
an invertible triangular transformation of the pair. Its rank is unchanged.
The ordinary height and complete denominator are still those of the original
prefix; this rank identity does not make a moving start free.

For multiplier five the same budget's leading coefficient becomes
$524-330\log_2 5<0$. Reflection preserves the restricted contradiction,
but native $3x-1$ cycles have bounded periodic run lengths and do not meet
the growing binary-ramp hypothesis. The supplier itself is open. One small
relation, the degree-sum theorem and full-kernel rank two do not jointly
bound the height of a second independent evaluated direction.
