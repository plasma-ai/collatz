---
name: theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth
desc: |
  The stationary ternary density has an inverse square tail with an
  exact constant. The normalized probability of collision grows
  linearly and its increments converge. The same constant determines
  both limits. The finite densities satisfy sharp moment bounds.
tags: []
sources: []
id: L13779
statement: |
  Let g_i be independent with P(g_i=a)=2^(-a) for a=1,2,... .
  Set H_i=sum_(k=1)^i g_k, Y_n=sum_(i=1)^n 3^(i-1) 2^(-H_i).
  On Z_3 with Haar probability m put R_n(v)=3^n P(Y_n=v mod 3^n),
  R_0=1. They converge almost everywhere and in L^1 to a density R.
  Write L_g f(v)=3*2^(-g) f((2^g v-1)/3) on 2^g v=1 mod 3 and
  zero elsewhere. Let C=int sum_(g!=h) (L_g R)(L_h R) dm, over
  ordered positive pairs, and gamma=log 3-(4/3) log 2.
  (a) 0<C<infinity. For T_n=int R_n^2 dm, T_(n+1)-T_n tends to C
  and T_n/n tends to C. As t tends to infinity t^2 m{R>t} tends
  to C/(2 gamma). For t>=2, m{sup_(j>=0) R_j>t} << t^(-2) and
  m{R_n>t} >> t^(-2) when n>=K log t for an absolute K.
  (b) For 1<=p<2, R_n tends to R in L^p. For p>2 and
  a_p=3^(p-1)/(2^p-1), a_p^(-n) int R_n^p dm tends to a finite
  positive limit. So does (2/3)^n max_v R_n(v). The contribution
  to R_n(v) from H_n-n>=B is O((3/2)^n 2^(-B/20)) for every
  B>=0, uniformly in v and n.
  [map: Syracuse offset law]
status: proved
tier: 0
depends_on:
  - L13756
created: 2026-12-12T01:03:36Z
updated: 2026-12-12T01:03:36Z
---

# theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|_proof]]: Cutting each word at a maximum bounds the sum over compatible
records. Conditional moments give the critical tail estimate.
An integrable bound for products from different branches gives
the collision rate and a renewal equation gives the tail constant.

***

**The chance that two independent offsets agree through $n$ ternary
digits is asymptotic to $Cn/3^n$. The same $C$ determines the
tail of the limiting density.**

## Statement

Let $g_i$ be independent gaps with $\Pr(g_i=a)=2^{-a}$ for
$a=1,2,\ldots$ and set $H_i=g_1+\cdots+g_i$. The offsets
$$
 Y_n=\sum_{i=1}^n 3^{i-1}2^{-H_i}
$$
converge in the ternary integers. With $m$ Haar probability put
$R_n(v)=3^n\Pr(Y_n\equiv v\bmod 3^n)$ and $R_0=1$. These
densities tend almost everywhere and in $L^p$ for $1\le p<2$
to the density $R$ of the limit.

Write $X_g(v)=3\cdot 2^{-g} R((2^g v-1)/3)$ on the residue
$2^g v\equiv1\bmod 3$, and zero elsewhere. Then
$$
 C=\int\sum_{g\ne h}X_g X_h\,dm\in(0,\infty),
 \qquad \gamma=\log 3-\tfrac43\log 2>0
$$
where the sum uses ordered pairs and the logs are natural. For
independent copies $Y_n,Y'_n$ set
$T_n=3^n\Pr(Y_n\equiv Y'_n\bmod 3^n)=\int R_n^2\,dm$. Then
$$
 T_{n+1}-T_n\longrightarrow C,\qquad
 T_n\sim Cn,\qquad
 m\{R>t\}\sim\frac{C}{2\gamma t^2}.
$$
Uniformly for $t\ge2$, $m\{\sup_j R_j>t\}\ll t^{-2}$ and
$m\{R_n>t\}\gg t^{-2}$ once $n\ge K\log t$ for an absolute $K$.

For $p>2$ let $a_p=3^{p-1}/(2^p-1)$. Both
$a_p^{-n}\int R_n^p\,dm$ and $(2/3)^n\max_v R_n(v)$ have finite
positive limits. The contribution to $R_n(v)$ with $H_n-n\ge B$
is $O((3/2)^n 2^{-B/20})$ uniformly for $n,B\ge0$ and all $v$.

## What it says

Pairs with the same first gap contribute exactly the preceding
collision energy. Their probability $1/3$ cancels the extra factor
of three in the normalization. Different first gaps supply a
finite positive increment in the limit. The density has finite
moments below order two. At order two its truncations in ternary
digits have linear moment growth.

## What it does not give

Each fixed positive integer determines a nested sequence of cylinders
whose intersection has Haar measure zero. The probability estimates
leave open exceptional behavior there, a second cycle or an escaping
trajectory. The supremum
bound includes residues from negative integers.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|L1159]] proves a positive inferior limit for the increments and a
linear lower bound. The proof here supplies a matching upper bound,
convergence of the increments, the exact tail constant and estimates
at all moment orders $p\ge1$. It uses a cut at a tilted maximum of the
multipliers. The cut in
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] concerns a minimum along a positive integer orbit.

**The search behind this comparison.** Searches of the theory and
research pages and ledger for stationary Syracuse and ternary laws
and collision growth located L1159. The comparison concerns this
corpus only.

## Standing

Proved, tier 0, recorded by Plasma AI. The estimates and limiting
arguments are given on [the proof page](_proof.md). Two readers
checked working proofs of the moment estimates and limiting constants.
One identified the need to average over the first digit at the empty
prefix in (5). The proof includes that step. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756(a1), equation (E3)]] bounds the mean difference between two
finite densities. This is used only to bound the part of a word
following the cut. The maximum estimate uses only counting.

## How to verify

Read [the proof](_proof.md). For the upper bound check the summation
over gap totals in (5). For the limiting increment check domination
of the products before passing to the limit in (8). For the tail
constant check the integral of the signed error in (9) and the two
periods of each subsequential limit. No numerical input is required.

## Roadmap

- [x] Sharp tails, collision increments and moment growth.
- [ ] Independent adversarial verification for tier 1.
- [ ] Control the density at prescribed positive integers moving with
  the depth.
