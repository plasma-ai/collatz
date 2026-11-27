---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/gauge_returns
title: "Fixed-gauge budgets and full-future transport"
desc: "Short insertions and cofinal amplitude suffice for transport; literal budget returns are paid, but an ordinary all-source recurrence supplier remains open."
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T14:06:10Z
---

# Fixed-gauge budgets and full-future transport

***

This is an open construction in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/_index|one-output transport sketch]].
Every pair below retains one original positive integer input and one
fixed positive integer output. All results have author standing.

## Two sufficient conditions on the same output

For $x_t=T^t(n)$, $y_t=T^t(m)$, put $j=q_x-q_y$, $q=3^j$,
$P_x=3^{q_x}/2^t$, and $F_x=(x_t+1)/P_x$, with analogous output
quantities. A sufficient pair of conditions is:

1. Eventually every insertion $(e,\delta)=(0,1)$ has
   $d_y(t)\le H$ for one fixed finite $H$.
2. $F_y(t)\le K F_x(t)$ cofinally for one fixed finite $K>0$.

[[theory/g2_divergence/L9387_short_insertion_amplitude_transport/_index|L9387 proves that these transfer divergent H2]].
The first is equivalent on the whole tail to $d_y\le d_x+H$, so
$D_y\le D_x+3H$ on the full future. The second compares a polynomial
upper bound on a divergent ordinary input's amplitude with exponential
growth for any periodic positive output. It needs no convergence of a
real completion series and no sublinear bound on $j$.

## Exact budget and fixed payment

Fix an odd integer $K$ and set

$$
E_K=q(y+1)-K(x+1),\qquad A=K/q,\qquad
B=y-Ax,\qquad \beta=B+1-A=E_K/q.
$$

Then $E_K/P_x=F_y-KF_x$. The entire initial cost is
$E_K(0)=m+1-K(n+1)$, equivalently $A_0=K$, $B_0=m-Kn$.
The budget and normalized increments are

| Branch | $j'$ | $E_K'$ | Change in $E_K/P_x$ |
| --- | --- | --- | --- |
| $00$ | $j$ | $(E_K+q-K)/2$ | $(q-K)/P_x$ |
| $11$ | $j$ | $3E_K/2$ | $0$ |
| $10$ | $j+1$ | $(3E_K+3q)/2$ | $q/P_x$ |
| $01$ | $j-1$ | $(E_K-K)/2$ | $-K/P_x$ |

Thus a short insertion can supply negative budget. Its actual branch
is a source guard, not a choice available when the budget is low.
For multiplier $Q$ and additive sign $c$, shift by $h=c/(Q-2)$;
the additive terms become $h(q-K)$, $Qqh$, and $-Kh$.
These identities alone do not distinguish the control maps.

## Exact failures of unit-budget selection

The complete banks below test every $0<m<n$ at clocks $0\le t\le400$
against $E_1(t)\le0$ and $d_y(t)\le d_x(t)+H$. Entries are the
latest first-failure clocks, unless survivors are explicitly stated.

| $n$ | $H=0$ | $H=2$ | $H=4$ | $H=6$ |
| ---: | ---: | ---: | ---: | ---: |
| 27 | 13 | 20 | 20 | 20 |
| 703 | 26 | 50 | 83 | 91 |
| 10087 | 36 | 76 | 131 | 13 survivors through 400 |
| 35655 | 46 | 94 | 173 | 177 |

This is an excess-depth test. The all-future equivalence does not
identify finite first-failure clocks: $(n,m,H)=(703,553,2)$ first
violates excess depth at 50 and the insertion guard at 51.
All $m<27$ fail the amplitude condition itself by 20, before the
source's first descent at 59. No larger depth allowance fixes that
unit-budget failure. Arbitrary finite transients and whole-minimum
coverage remain open, rather than being excluded by these banks.

The pair $(10087,2919)$ satisfies $E_1<0$ and the insertion bound
$H=6$ throughout its complete preperiod and cycle. Both inputs
converge. The depth condition cannot be omitted: for every $L\ge1$,
$(n,m)=(2^L+2,2^L-1)$ has $E_1(0)=-3$ but $d_x(0)=0$ and
$d_y(0)=L$.

For $K=1$, nonnegative $E_1$ is invariant while both $j,j'$ are
nonnegative. An insertion has odd integer $E_1$, so positive $E_1$
gives $(E_1-1)/2\ge0$; the other branches preserve nonnegativity.
At $E_1=0$ the parities agree. Thus this budget cannot restart on
a tail staying at nonnegative levels.

## A paid nonternary gauge and its reset obligation

For $q>K$, a positive-to-negative crossing requires an insertion
with $E_K\in\{1,3,\ldots,K-2\}$. If $K=3^a$ and $j\ge a$,
the budget is divisible by $K$, so this strip is empty. Gauge seven
has a literal paid crossing: $(n,m)=(703,31)$ reaches

$$
(x,y,j,E_7)=(22,1,4,1)\longmapsto(11,2,3,-3)
\longmapsto(17,1,4,36)
$$

at clocks 97, 98, 99. Its full future has insertion bound four and
both orbits converge. The fixed initial intercept is $31-7\cdot703$;
the crossing has not purchased a new output.

[[theory/g2_divergence/L9388_fixed_gauge_return_reset/_index|L9388 supplies the necessary reset conditions]]:
the cone $E_K\ge(q-K)/2$, $q\ge K$, remains invariant while
$q'\ge K$. For non-power-of-three $K$, cofinal exact poles $E_K=0$
therefore require $q<K$ cofinally. Gauge-seven poles must revisit
$j\le1$. Cofinal strip crossings with insertion bound $H$ require
$q<4K(3/2)^H$ cofinally; for gauge seven the exact three strip
recurrences improve this to $j\le4$ without a depth premise.
These constraints permit unbounded excursions and do not forbid
recurrence. The ordinary $(33,32)$ pair with $K=5$ has recurring
strip crossings on its eventual two-cycle, with the required resets.

The [pole-renewal construction](pole_renewal.md) pays such a reset
inside a finite bridge, then raises the level again. Its next bridge
and uniform depth control remain open.

## Further constraints on a cofinal construction

At any return with $E_K=r$ the coefficients lie on
$B=(1+r/K)A-1$. If $r$ ranges over a finite set and return gaps are
uniformly bounded, pulling these lines back by the finitely many
intervening branch words gives a finite nonvertical affine cover of
the whole tail. On a word-complete input,
[[theory/g2_divergence/L4539_finite_algebraic_transport_rigidity/_index|L4539 forces identity for such a cover]].
Gauge seven never has $A=1$. Thus a word-complete construction must
allow unbounded gaps or otherwise escape this finite cover. This
does not exclude an infinite family.

There is a conditional real constraint too. If $F_x\to L_x<\infty$
and $x\to\infty$, then $P_x\to\infty$. At bounded-budget returns,
$F_y-KF_x=E_K/P_x\to0$. Since $F_y$ is nondecreasing, cofinal such
returns force $F_y\to KL_x$. This exact alignment is not assumed in
the consumer, and neither H2 nor minimality has supplied it here.

Finally, fixed-precision recurrence does not pay infinite guards.
For $K\ge1$, set $n=2^{K+2}-1$, $m=2^{K+1}-1$. The joint states
at clocks zero and one agree modulo $2^K$; their parity continuations
agree for exactly $K$ positions and then differ. Increasing the
precision at different returns yields no nested continuation of the
same ordinary pair without another argument.

All finite witnesses and bank bounds above are reconstructed by the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|shared exact evidence]].
The missing link is still a source-conditioned cofinal path and full
depth bound for one proper ordinary output of a hypothetical minimum.
