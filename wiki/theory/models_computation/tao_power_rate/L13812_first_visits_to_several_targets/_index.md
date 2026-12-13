---
name: theory/models_computation/tao_power_rate/L13812_first_visits_to_several_targets
desc: |
  Marking overlaps among three predecessors per target
  gives a disjoint count of first visits.
  At each possible future minimum the upper cutoff for
  measuring its frequency can be chosen separately.
tags: []
sources: []
id: L13812
statement: |
  Let T(2x)=x, T(2x+1)=3x+2 and let S be odd return.
  Put H=3750000000. Take a nonempty finite set Z of
  positive odd integers prime to three with z<=2y whenever
  z,y in Z and S^j z=y for j>0. For integer e>=0 and
  X >= (max Z) 2^(H+11+max(2^27,2048e)), in each class
  modulo 3^e at least X sum_(y in Z)(1/y)/(2^(H+11) 3^e)
  odd x in (X/4,X) first reach Z at some y within
  ln(x/y)/ln(4/3) odd returns and 3 ln(x/y)/ln(4/3)
  ordinary steps. Write m(x)=min_(j>=0) T^j x. For any
  set E invariant in both directions with density r,
  put F_d(X)=#{x<=X in E:m(x)=d}/X. Then sum_d sup_(X>=1)
  F_d(X) <= 2^(H+18) r. The limits p_d exist, sum to r
  and satisfy sum_d sup_(X>=R) |F_d(X)-p_d| -> 0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13795]
created: 2026-12-12T23:44:08Z
updated: 2026-12-12T23:51:03Z
---

# theory/models_computation/tao_power_rate/L13812_first_visits_to_several_targets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13812_first_visits_to_several_targets/_proof|_proof]]: Marking overlaps among three predecessors per target
  gives a disjoint count of first visits.
  At each possible future minimum the upper cutoff for
  measuring its frequency can be chosen separately.

***

**One lower bound counts first visits to targets of different
sizes. It also bounds how often each future minimum can occur,
even if one picks a different sample size for every minimum.**

## Statement

On the positive integers put $T(2x)=x$, $T(2x+1)=3x+2$.
Let $S$ be the next odd return on odd inputs. An ordinary
step halves an even integer and takes an odd $x$ to $3x+1$.
Put $H=3750000000$.

Take a nonempty finite set $Z$ of positive odd integers
prime to three. Suppose
$$
             z,y\in Z,\quad S^j z=y,\quad j>0
                       \quad\Longrightarrow\quad z\le2y .        \tag{1}
$$
For an integer $e\ge0$ and real
$X\ge(\max Z)2^{H+11+\max(2^{27},2048e)}$, in every one
class modulo $3^e$ at least
$$
                    \frac{X}{2^{H+11}3^e}\sum_{y\in Z}\frac1y    \tag{2}
$$
odd $x\in(X/4,X)$ first visit $Z$ at some $y$ within
$\ln(x/y)/\ln(4/3)$ odd returns and within
$3\ln(x/y)/\ln(4/3)$ ordinary steps.

Let $E$ be any set of positive integers with $x\in E$ if
and only if $Tx\in E$. Write $r$ for its natural density.
For $d\ge1$ integral and $X\ge1$ real put
$$
   m(x)=\min_{j\ge0}T^j x,\qquad
   F_d(X)=X^{-1}\#\{x\in E:x\le X,\ m(x)=d\}.
$$
Then
$$
                 \sum_{d\ge1}\sup_{X\ge1} F_d(X)\le2^{H+18}r .   \tag{3}
$$
The limits $p_d=\lim_{X\to\infty} F_d(X)$ exist, sum to $r$
and satisfy
$$
       \lim_{R\to\infty}\sum_{d\ge1}\sup_{X\ge R}
                           |F_d(X)-p_d|=0 .                     \tag{4}
$$

## A consequence for moving intervals

One can measure each $d$ on its own interval $Y_d<x\le2Y_d$.
As $\inf_d Y_d\to\infty$, the sum over $d$ of the harmonic
masses on these intervals, restricted to $E$ and to $m(x)=d$,
tends to $r\ln2$. In particular the sum of $1/x$ over
$x\in E$ with $A<x/m(x)\le2A$ tends to $r\ln2$ as $A\to\infty$.

## Standing

Proved, tier 0, recorded by Plasma AI. The proof uses the
single target count of
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
and convergence of the tilted minimum law in
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
The comparison covers the ledger, theory, research and
library on first visits and future minima. For a joint
limit with the time and odd count retained see
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]].
The bounds allow a positive density missing one.

## How to verify

Check that an unmarked predecessor gives the first visit
to the entire set. At a change of future minimum count the
mark only once for each old minimum. Check the passage from
odd integers prime to three to all integers before summing
the suprema.

## Roadmap

- [x] Count first visits to several targets and control the sum of the largest frequencies.
- [ ] Independent adversarial verification for tier 1.
