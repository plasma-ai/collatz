---
name: research/g2_native_remainder/transported_defects/defects
title: Separate defects and the actual coupled credit
desc: Raw count, endpoint and product defects have different transports; complete finite graphs and sharp cancellations locate the unpaid joint renewal.
tags: []
sources: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T20:43:00Z
---

# Separate defects and the actual coupled credit

For a fixed literal output $Z(t)$ and anchor $a$, fix nonnegative
integers $b,c$ and $C=50+\lceil21(b+c)/2\rceil$. Define
$$
F_a(k)=5k-O(a,a+7k),
$$
$$
L_a(N)=\max_{0\le k\le\lfloor N/7\rfloor}(-b-F_a(k)),\qquad
U_a(N)=\max_{0\le k\le\lfloor N/7\rfloor}(3F_a(k)-4k-3c),
$$
$$
H_a(N)=3\log_2 Z(a+N)-2N-C,\qquad
G_a(N)=N+1-O(a,a+N)\log_2 3.
$$
These raw defects exist whether or not any test passes. The
[[theory/g2_divergence/native_remainder/L9154_finite_return_consumer/_index|L9154 predicate]]
requires an odd endpoint and $L,U,H,G\le0$. Its conclusion is
$D(a)\le C$ and $Z(a+N)\ge2Z(a)$.

## Exact transport and resets

For the direct pair $z_t=S^t(r)$, $Y(t-1)=S^{t-1}(r/2)$, retain
$$
K_t=O_z(0,t)-O_Y(0,t-1),\quad
B_t=3^{K_t}Y(t-1)-z_t,\quad
\Pi_t=\log_2(z_t/Y(t-1)).
$$
Its initial state is $(K_1,B_1)=(1,0)$. With actual source and output
bits $b_t,e_t$,
$$
K_{t+1}=K_t+b_t-e_t,\qquad
2B_{t+1}=3^{b_t}B_t+3^{K_{t+1}}(1-e_t)-(1-b_t).
$$
For aligned windows, keeping the same $N,C$,
$$
F_Y(k)=F_z(k)+K_{t+7k}-K_t,\quad
G_Y(N)=G_z(N)+(K_{t+N}-K_t)\log_2 3,
$$
$$
H_Y(N)=H_z(N)-3\Pi_{t+N},\qquad
\log_2\frac{Y(t+N-1)}{Y(t-1)}
=\log_2\frac{z_{t+N}}{z_t}-\Pi_{t+N}+\Pi_t.
$$
The endpoint remains $(z_{t+N}+B_{t+N})/3^{K_{t+N}}$.
In particular
$\Pi_t=K_t\log_2 3-\log_2(1+B_t/z_t)$; counts cannot be
recovered from value lag without the intercept.

For every ordinary positive output,
$$
2^{H_a(N+1)-H_a(N)}
=\frac{(Z(a+N+1)/Z(a+N))^3}{4}\le27/32<1.
$$
At a fixed anchor, height is therefore paid permanently once
$Z(a)^3 27^N\le2^C32^N$. Count failure is different:
the prefix maxima retain it forever at that anchor.
Let $T_{\rm cone}$ be the first violating seven-step prefix, or infinity,
and $T_{\rm height}$ the first paid height. A qualifying window exists
exactly when an odd-ended gain-two time lies in
$[\max(1,T_{\rm height}),T_{\rm cone})$.

On a divergent ordinary output the gain-two times are unbounded, also at
odd endpoints, by
[[theory/g2_divergence/native_remainder/L9133_ordinary_record_product/_index|L9133's record-product bound]].
Neither output divergence nor an infinite count cone has been supplied.
Moreover
$$
H_{a+N}(M)=H_a(N+M)+2N,\qquad
G_{a+N}(M)=G_a(N+M)-G_a(N)+1.
$$
The $2N$ height reset and the new seven-step phase must be paid.
If a consecutive gain-two chain exists, its lengths satisfy
$$
N_i\ge\frac{3(i+1+\log_2Z(t_0))-C}{2},
$$
so a bounded-length renewal rule cannot be the supplier.

## Complete separate-failure controls

The following are finite ordinary sources with the indicated guarded
binary prefixes, not infinite binary sources. The complete output
orbits close at $\{2,3\}$. The evidence recomputes all raw odd-ended
triples over the transient and one complete terminal period.

| Source | Fixed output | Guarded code | Raw triples | Passing edges |
| --- | --- | --- | --- | --- |
| 463964 | 47120 | 01 | 1001 | 17 |
| 572072 | 58100 | 100 | 2298 | 291 |
| 42663920682412258583204444 | 4333054444307495012356700 | 000011101000 | 52724 | 1612 |

At the selected stalled anchor, the best product attempt among windows
whose count and height tests pass is:

| Output | Anchor and value | $(b,c,C)$ | $(N,Z_{\rm end},O)$ | $(L,U)$ | $2^{N+1}/3^O$ |
| --- | --- | --- | --- | --- | --- |
| 47120 | $4,\ 238545$ | $(10,10,260)$ | $(1,119273,0)$ | $(-10,-30)$ | $4$ |
| 58100 | $23,\ 894483$ | $(10,10,260)$ | $(17,1208925,11)$ | $(-10,-30)$ | $262144/177147$ |
| 4333054444307495012356700 | $25,\ 150088733882656662230398737$ | $(43,43,953)$ | $(1,75044366941328331115199369,0)$ | $(-43,-129)$ | $4$ |

The height ratios have respective denominators $2^{262},2^{294},2^{955}$
and numerators equal to the displayed endpoint cubes; all are below one.
Lifetime maxima also prevent doubling at these anchors.
This is finite-output failure, not a counterexample to the conditional
least-H2 source estimate.

The defects are independent even on output 58100 with $b=c=0,C=50$:

- $a=4,N=8$, from 32682 to 279207, $O=7$: only count fails,
  with $L=1,U=0$; gain is $512/2187$ and height is
  $279207^3/2^{66}$.
- $a=10,N=2$, from 124092 to 279207, $O=2$: only height fails,
  since $279207^3>2^{54}$; gain is $8/9$.
- $a=0,N=3$, endpoint 65363, $O=2$: only gain fails, by $16/9$.

## What the positive credit leaves unpaid

For a binary source, the exact arbitrary-clock state and normalized
credit of
[[theory/g2_divergence/native_remainder/L9156_binary_carry_credit/_index|L9156]]
retain $Z(t_i)=a_iR_i+b_i$ with
$a_i=M(t_i)/\lambda^i$ and $J_i=G(t_i)-F_i$.
They prove $J_i>-172/115$, and a strictly positive original-paid
floor after the first switch. The complete source pays $F_\infty$.
The output increment $e_i/M(t_{i+1})$ still has no uniform upper
payment. A bounded output can have $M(t)\to0$ and $G(t)\to\infty$.

Pairing one source block with each qualifying return would give
$$
Z(t_i)\ge2^iR_0,\qquad
R_i<\lambda^i(R_0+172/115).
$$
Hence $\log_2(R_i/Z(t_i))\to-\infty$. Two-sided bounded lag is
incompatible with this alignment; it is not an equivalent renewal
condition. Noncompact affine coefficients are allowed.

The rational pair $28/5,14/5$ separates bounded value lag from
arithmetic height. At direct aligned times $t=15j+4$,
$z_t=51/5$, $Y(t-1)=9/5$, and $z_t/Y(t-1)=17/3$, while
$K_t=4j+2$ and the terminal rational is
$(9\cdot3^{K_t}-52)/(5\cdot3^{K_t})$, already reduced and of unbounded
joint height.
This is a rational control, not an ordinary divergent orbit.

## Sharp cancellation witnesses

The virtual $R_i$ always has valuation at most four under a full
binary source. The one fixed literal output can have larger depth:

| Fixed output | $i$ | $K_i$ | $R_i$ | $B_i$ | $Y(7i)$ | $v_2(Y(7i))$ |
| --- | --- | --- | --- | --- | --- | --- |
| 58100 | 1 | 1 | 110300 | 4 | 36768 | 5 |
| 4333054444307495012356700 | 9 | 12 | 1387908646842297184875434588 | 2968996 | 2611594978261551489024 | 13 |
| 4333054444307495012356700 | 10 | 10 | 2634857821739673561911957852 | 5636452 | 44621548573890727394496 | 6 |

The coefficients are exactly $a_i=3^{-K_i}$ and $b_i=B_i/3^{K_i}$.
Every displayed $R_i$ has valuation two; a small carry can already
cancel to a deeper literal state.

The shadows $(c_i-128B_i)/13$ are
$-340/13$, $-380031316/13$, and $-721465684/13$.
Their legal binary prefix lengths before exit are $12,20,13$,
respectively. The bound $d_Y\le L-7$ of L9156 is attained in all
three cases. The retained finite source guards reach these tests.

The missing estimate is an original-dependent upper bound on these
exits along the actual coupled states, jointly with count and clock
transport. It is not implied by the depth bound on the virtual $R_i$.
For an unrestricted carry $B=-R_i$, the shadow is the source itself;
a uniform finite-exit statement for all formal carries would already
include the binary exclusion. The actual positive-carry restriction
is meaningful, but no sufficient upper estimate is proved for it.
