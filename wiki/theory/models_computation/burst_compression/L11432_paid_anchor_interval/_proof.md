---
name: theory/models_computation/burst_compression/L11432_paid_anchor_interval/_proof
title: "The complete paid-window consumer: proof"
desc: "An interval of anchors and any negative strict-curvature terminal start feed the same original-integer consumer."
tags: []
sources: []
created: 2026-10-29T07:40:00Z
updated: 2026-10-29T07:40:00Z
---

# The complete paid-window consumer: proof

***

Use the word, series and parameters of [the statement](_index.md).
All bounds concern the original series, with its entire prefix.

## The complete original pair

For any integer $16n\le M\le20n$ and vector supported on
$0,\ldots,2n$, put

$$Q_r(X)=\sum_{k=0}^{2n}r_kq^{kM}X^k,\qquad
P_r=[Q_rF]_{\le M},\qquad
(A_r,B_r)=3^E(P_r(z),Q_r(z)),$$

$$E=M^2+4n^2+6M-2n,\qquad
V=\frac32M(M-1)+3M(n+1)+7(M+n+1).$$

This extends [[theory/models_computation/burst_compression/L4493_source_quotient_interface/_index|the
original integral pair]] with its full prefix cost.
The denominator exponent of $q^{\binom j2+C_j}z^j$ is
$D_j=j^2+4j+2C_j\le j^2+6j$.
Every prefix term has denominator exponent at most

$$k(2M+5)+(M-k)^2+6(M-k)=M^2+6M+k^2-k.$$

The largest value on $0\le k\le2n$ is $E$. Also
$E-2n(2M+5)=(M-2n)^2+6(M-2n)\ge0$.
Thus both $A_r$ and $B_r$ are integers. Geometric summation, using
$0<q,z<1$ and $(1-z)^{-2}<5$, gives

$$\max(|A_r|,|B_r|)\le5\|r\|_\infty3^E.$$

The coefficient of $X^{M+i}$ in $Q_rF$ is
$q^{\binom M2+C_M+Mi}m_i(r)$, where
$m_i(r)=\sum r_kq^{u_{i-k}}$.
Every $u_h$ is nonnegative: for negative $h$, subtracting at most
$-h$ binary digits leaves $h(h+1)/2\ge0$, and the positive case is direct.
If $m_1,\ldots,m_n$ vanish, all later rows have valuation at least $V$.
The common valuation increases by $3M+7>0$ per row. Consequently

$$v_2(B_rF(z)-A_r)\ge V.$$

Write $K=M/n$. The leading precision minus denominator cost is

$$f_3(K)=(3/2-\log_2 3)K^2+3K-4\log_2 3.$$

It is concave because $3^2>2^3$. The exact inequality
$3^{200}<2^{317}$ shows that at both endpoints $K=16,20$,

$$f_3(K)-(16+2\log_2 3)>49/100.$$

Concavity extends this to the entire interval. The remaining terms
are uniformly $O(n)$ there. Therefore, for every fixed ordinary integer
$w=F(z)$ in $\mathbb Q_2$, all sufficiently late vectors
$\|r\|_\infty\le R_n$ satisfy

$$|A_r-wB_r|\le5(1+|w|)R_n3^E<2^V.$$

The same integer has valuation at least $V$, so $A_r=wB_r$.
The threshold may depend on $w$; no universal finite bound for all
integer sources is asserted.

## Every strict negative terminal start

Choose $2\le c\le n$ with $\epsilon_{M+1-c}\ge\epsilon_{M-c}$,
and put $h=1-c<0$. Let $B$ be the first $n$ terminal columns.
The normalized pivot proof of
[[theory/models_computation/burst_compression/L11430_eventual_odd_image/_index|L11430]]
gives $v_2(\det B(q))=3nu_h$.

For the extra column $c+n+j$, Schur's determinant formula expresses
its contribution to $m_{n+1}(r)$ as the ratio of the augmented
$(n+1)$-row determinant to $\det B(q)$, times $r_{c+n+j}$.
At $j=0$ the augmented determinant has the unique minimum
$(n+1)u_h$, with coefficient one.
At $j>0$ its ordered assignment has weight $nu_h+u_{h-j}$,
strictly greater than $(n+1)u_h$. Monge uncrossing bounds every
other assignment below by the same minimum. Hence, in $\mathbb Z_2$,

$$2^{-3u_h}m_{n+1}(r)\equiv r_{c+n}\pmod2.$$

For clarity the coordinatewise floor also holds, rather than being
inferred from cancellation of the row sum. Let
$d_0=u_{h-1}-u_h>0$ and use pivot indices $p=0,\ldots,n-1$.
Replacing pivot column $c+p$ with any free column has ordered weight
at least $nu_h+(n-p)d_0$. The Cramer formula and integer free
coordinates imply $v_2(r_{c+p})\ge3(n-p)d_0$.
Convexity gives
$u_{h+n-p}\ge u_h-(n-p)d_0$.
Thus every pivot contribution to row $n+1$ has valuation at least
$3u_h$. A free column $c+n+j$ has exponent $u_{h-j}\ge u_h$ and
integer coefficient. Therefore

$$\min_{r_k\ne0}\{v_2(r_k)+3u_{n+1-k}\}\ge3u_h.$$

An odd $r_{c+n}$ makes the row valuation exactly $3u_h$, and the
nonarchimedean inequality forces equality in the last minimum.
The first-tail excess is zero.

There is no condition on $n$ modulo three in this argument.
For $n\ge3$ a valid start always exists among $c=2,3$:
if $c=2$ has the forbidden pair $10$, then the pair at $c=3$
ends in one and is allowed. This is freedom to choose a support;
it is not existence of a short odd vector on it.

## The entire remainder

The coefficient identity is

$$Q_r(z)F(z)-P_r(z)
=q^{\binom M2+C_M}z^M
 \sum_{i\ge n+1}m_i(r)(q^Mz)^i.$$

If $a=\min_k(v_2(r_k)+3u_{n+1-k})$, then for $t\ge1$
each later row, after removing $(q^Mz)^{n+1}$, has valuation at least

$$a+t(3M-3n+10)+3\binom t2.$$

Indeed $n+1-k\ge1-n$ and
$u_{h+t}-u_h\ge t(1-n)+\binom t2$.
The initial term has valuation $a$, while $3M-3n+10>0$.
This proves entire nonvanishing, extending
[[theory/models_computation/burst_compression/L4485_weighted_tail_certificate/_index|the weighted tail test]].
It contradicts $A_r=wB_r$ whenever the vector is paid and $n$
is sufficiently large. This establishes the conditional binary-ramp
consumer for the enlarged selector.

## Controls and exact scope

For $q=8/25$ the parity and tail calculations still hold, and the
polynomial image still has eventual odd index. The original-source
denominator price now uses $\log_2 5$. Its leading margin is

$$f_5(K)=(3/2-\log_2 5)K^2+3K-4\log_2 5
<-\tfrac12(K-3)^2-\tfrac72<0.$$

Thus this paid ternary consumer does not carry over to multiplier five.
The reflected cycles $(1)$, $(5,7,10)$ and
$(17,25,37,55,82,41,61,91,136,68,34)$, and the quinary cycles
$(1,3,8,4,2)$ and $(13,33,83,208,104,52,26)$ are checked directly.
Their bounded periodic schedules lie outside growing binary ramps.

Ordinary integrality enters exactly in $B_rw-A_r$, with the same $w$
for all anchors and orders. Positivity belongs to the original orbit
representation and positive burst grouping; the lattice algebra alone
does not distinguish the sign. Formal words and varying finite
integer realizers supply none of that missing orbit input.
