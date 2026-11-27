---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/future_floor
title: "A quantitative tail bound and its missing future minimum"
desc: "Orbit sparsity supplies an upper reciprocal tail through the future minimum; shallow post-bit states and sparse unit clocks show what the estimate still lacks."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# A quantitative tail bound and its missing future minimum

***

The [dip argument](edge_dips.md) needs an upper reciprocal-tail estimate.
A dip itself gives a lower bound, but the quantitative orbit census
supplies a different input. This repair has author standing, conditional
on the precise retained census. It does not construct a paid output orbit.

## The estimate and its possible use

For an actual divergent positive-three orbit set
$F_x(t)=\min_{j\ge t}x_j$. The quantitative GT(6) specialization
behind L683, with $\delta_1=1/20$ and
$g(k)\le3k^{199/200}$ for $k\ge2^{29}$, gives the conditional result
[[theory/g2_divergence/L9340_future_floor_clock/_index|L9340]]:

$$
F_x(t)\ge R\ge2^{29}
\quad\Longrightarrow\quad
\sum_{j\ge t}\frac1{x_j}
\le6400(\log_2R+401)R^{-1/200}. \tag{1}
$$

The original orbit's collision freedom is essential. A formal parity
tape, including L4541's forced-bit tape, is not an orbit to which the
GT census can be assigned.

For two fixed divergent sources with ordered finite-palette hits,
put $\sigma_i=a_iP_x(t_i)/P_y(s_i)$ and
$F_i=\min(F_x(t_i),F_y(s_i))$. Then

$$
\left|\log\sigma_i-\log(K_m/K_n)\right|
\le C_{\mathcal P}(1+\log F_i)F_i^{-1/200}.
$$

If slope ratios are 2,3-units, a changing label requires input and
output gaps $r_i,k_i$ satisfying

$$
1+r_i+k_i\ge
c_{\mathcal P}\frac{F_i^{1/2660}}{(1+\log F_i)^{10/133}}. \tag{2}
$$

For a full bridge with $r_i=1$ and $s_t=O(t+1)$, an eventual bound
$F_t\ge t^{2660+\varepsilon}$, $\varepsilon>0$, would force an exact
tail: each gap is $O(t)$, whereas the right side of (2) eventually
exceeds every constant multiple of $t$. An exact-tail consumer may then
be applied with its own word-completeness and other hypotheses.
No such future-floor bound is proved here. Both original sources must
already be divergent, or output divergence must be supplied separately
by the actual bridge. Merely choosing a paid $m$ does not supply $K_m$.

## Shallow depth does not certify the future minimum

For the one ordinary source 27, at $t=45$ we have
$x_t=4616$ and the full envelope
$D(x_t)=\sup_{h\ge0}(3d(T^h(x_t))-2h)=0$.
All five original source bits have ended, yet the remaining minimum is 1.
The eight other post-bit cuts with $D=0$ are:

| $t$ | $x_t$ |
| --- | --- |
| 46 | 2308 |
| 53 | 488 |
| 54 | 244 |
| 62 | 80 |
| 63 | 40 |
| 64 | 20 |
| 67 | 8 |
| 68 | 4 |

This is a complete fixed-source finite control: current height, shallow
full depth, and ended source bits do not exclude a later visit to 1.
It is not a counterexample to a theorem additionally restricted to
hypothetical divergent global minima.

The native cousin depth is $v_2((q-2)x+c)$. Positive-three sources
$2^r$ enter the cycle $1,2$; signed-three sources $5\,2^r$ enter
$5,7,10$; positive-five sources $2^r$ enter $1,3,8,4,2$.
For all $r\ge3$, their complete native envelopes are zero, with
future floors 1, 5, and 1. Before the odd tail they simply halve.
The cycle starts have envelopes 3, 6, and 6 respectively. At the
earlier source these contributions are shifted by $-2r$, while every
preceding even state's native depth is zero. This proves the assertion
for every $r\ge3$.

The evidence checks the literal cycles and full envelopes for
$r=3,8,16,32$. Equation (1) is asserted only for the retained
positive-three census. Its algebraic tail conversion would apply to
another signed census with suitable positive tail coordinates;
the GT parameter inequality $3<4$ is unavailable for positive five.
No sign-specific ordinary coasting exclusion is supplied here.

## Sparse output valleys remain compatible with scalar bounds

Let $p_i/q_i$ be the lower continued-fraction convergents to
$\log2/\log3$, on a sufficiently late tail. Then

$$
R_i=3^{p_i}/2^{q_i}<1,\qquad
0<-\log R_i<2/q_i,\qquad
\sum_i|\log R_i|<\infty.
$$

The last fact follows from geometric growth of the convergent
denominators. At input time $t_i=q_i^{20}$ use output advance
$k_i=q_i+1$; all other advances are one. At that edge, an input
odd count $e\in\{0,1\}$ and output odd count $p_i+e$ give relative
output-to-input multiplier $R_i$, so the label ratio is $1/R_i$.
These are admissible counts. The cumulative extra clock is at most
$q_i^2$ on a tail, since there are $O(\log q_i)$ preceding terms
and each is at most $q_i$. Hence $s_t\le2t$ eventually.

A prospective input height $t_i^4=q_i^{80}$ and an output valley
scale $V_i=\lfloor q_i^2/4\rfloor$ are compatible with the upper
bound (1), the changing-label estimate (2), and the local reciprocal
budget $(q_i+1)/(V_i+1)$: the unit defect is less than $2/q_i$,
which is smaller than both relevant upper budgets for large $q_i$.
The lower Diophantine bound is also compatible with these genuine units.

This is a construction of counts, clocks and numerical test scales,
not of full row equations. It supplies no actual parity histories,
offset recurrence, finite-palette incidence, or ordinary divergent
orbit. Its precise consequence is that the scalar estimates alone,
even together with a linear total clock, do not contradict infinitely
many sparse valleys. A new argument must constrain the actual returns
from those valleys for the same originally paid source.

The exact first test uses rational power-series enclosures for
$\log2,\log3$, certifies eighteen continued-fraction digits, and
checks four lower convergents with $q_i\ge1000$. No floating-point
comparison decides a mathematical inequality. The geometric majorants,
clock checks and full-envelope controls are in `util/future_floor.py`
under the [evidence owner](evidence/_index.md).
