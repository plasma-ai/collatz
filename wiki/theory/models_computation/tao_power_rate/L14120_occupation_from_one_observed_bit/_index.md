---
name: theory/models_computation/tao_power_rate/L14120_occupation_from_one_observed_bit
desc: |
  One bit of the reflected walk identifies the sampled
  component. A sign test with three short words detects
  membership in the component of one.
tags: []
sources: []
id: L14120
statement: |
  On [1,2J] retain each shortcut arrow x to Tx with
  both ends inside as an undirected edge of conductance
  1/(8x). Use mass 1/x and holds. Start at stationarity
  pi(x)=1/(Hx) where H is the harmonic sum through 2J.
  Write C for the full component sampled and p_C for its
  density. If liminf log m/log J >= 1, the empirical
  fraction of m positions at fixed y, divided by pi(y),
  differs from [y in C]/p_C by o(1) in mean square.
  The ordered bits [3 does not divide x] alone recover
  the least d in C equal to 3 mod 6 with vanishing error
  and p_C in mean square. On the first m-4 starts let
  F0 be eight times the frequency of 01 and F1,F2 the
  frequencies of 010,01010. Put r=3/128, D_i=F_(i+1)-rF_i,
  W=128^2 H (D_1-(r+1/768)D_0). Then [W>0] identifies
  membership in the component of one with vanishing
  error and E max(0,-W) tends to the sum of (1/6-1/y)/y^2
  over y equal to 3 mod 6 never reaching one.
  Under the stated discovery curve hypothesis the first
  block bits predict the fraction of [J,2J) visited in
  both consecutive m-blocks in mean square at each fixed
  a>0 with m=floor(JH/a). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L14115]
created: 2026-12-19T13:26:55Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14120_occupation_from_one_observed_bit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14120_occupation_from_one_observed_bit/_proof|_proof]]: Compare local times along short routes and use
alternating bits to identify a single edge.

***

**One bit per position identifies the sampled component
in the limit.** Three short word frequencies suffice for
the question of membership in the component of one.

## Walk and occupation

For $T(2v)=v$, $T(2v+1)=3v+2$ retain the arrows with
both ends in $[1,2J]$. Use the stationary reflected walk
of [[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]].
Each arrow from $x$ gives undirected conductance $1/(8x)$
with parallel edges counted separately. Divide incident
conductances by the vertex mass $1/x$ and hold with the
remaining probability. Start with $\pi_x=1/(Hx)$, where
$H$ is the harmonic sum through $2J$.

The full component $C(x)$ consists of all positive sites
eventually meeting $x$, with no restriction on the dates
or intermediate values. Write $C_0=C(X_0)$ for the full
component sampled by the walk and $p_C$ for the natural
density of $C$. Observe only the ordered bits
$[3\nmid X_i]$ for $0\le i<m$. This bit is available from
the current unordered arithmetic inverse tree of depth
two, without observing the next tree.

Let $J$ tend to infinity with $\liminf\ln m/\ln J\ge1$.
For each fixed $y$ the empirical fraction $L_m(y)$ at
$y$ satisfies
$$
       L_m(y)/\pi_y-[y\in C_0]/p_{C(y)}\to0
              \quad\text{in mean square}.
$$
The bits alone give estimators of
$d_{C_0}=\min\{y\in C_0:y\equiv3\bmod6\}$ with vanishing
error probability and $p_{C_0}$ in mean square. They
use neither integer labels nor a component oracle.

## Testing membership

On starting dates $0\le i<m-4$ take $F_0$ equal to eight
times the frequency of $01$ and $F_1,F_2$ the frequencies
of $010,01010$. Set $r=3/128$, $D_i=F_{i+1}-rF_i$ and
$W=128^2 H (D_1-(r+1/768)D_0)$. Then
$$
 \begin{aligned}
 \Pr([W>0]\ne[1\in C_0])&\to0,\\
 \mathbb E\max(0,-W)&\to
       \sum_{\substack{y\equiv3\bmod6\\1\notin C(y)}}
                        \frac{1/6-1/y}{y^2}.
 \end{aligned}
$$
Vanishing of this last limit is equivalent to convergence
of every positive start.

## Application conditional on the discovery curve

Let $B_0=1$ and multiply successively by independent fair
factors $1/2,3/2$. Set $M=\sup B_i$, $R=8\sum B_i$.
For independent $v$ uniform on $[1,2]$, put
$$
             G(t)=\mathbb E\left[\mathbf1_{\{vM<2\}}
                         (1-e^{-t/(vR)})\right].
$$
For each fixed $a>0$ put $m=\lfloor JH/a\rfloor$.
Assume that for $l=1,2$ the fraction of $[J,2J)$
visited in the first $lm$ positions differs from
$p_{C_0}G(l/(ap_{C_0}))$ by $o(1)$ in mean square.
Under this hypothesis the first block's bits estimate
the fraction visited in both adjacent blocks of length
$m$ with vanishing mean square error. This permits
errors in either direction and does not recover the
set of common labels.

## Roadmap

The membership test needs an independent upper bound forcing
its limiting sum to vanish. The discovery curve remains a
hypothesis of the last application.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
gives the head law and
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
gives positive component masses. L14115 §1 controls
the routes to the heads. The curve assumption enters
only the last application.
