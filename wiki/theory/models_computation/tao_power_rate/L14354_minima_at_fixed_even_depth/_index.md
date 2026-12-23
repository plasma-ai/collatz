---
name: theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth
desc: |
  At a fixed number of even departures minimize the shifted
  source times (3/2) to the odd count. Adjacent minima not
  linked by an actual step differ by at least three odd
  departures, sharply. Every interval of an arbitrarily long
  expanding word can minimize at its endpoint with varying starts.
tags: []
sources: []
id: L14354
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. At even
  departures record y=x+1 for the departing value x. On odd
  records y>=3 put lambda=3/2, k(y)=v_2(y+1)-1,
  A(y)=lambda^k(y) (y+1)/2 and J_h(y)=sum_(0<=i<h) k(A^i y).
  For every odd v>=3 and integer h>=0 let Y_h(v) minimize
  lambda^J_h(y) y over A^h y=v. This minimum exists uniquely.
  For h>=1 set y=Y_h(v), z=Y_(h-1)(v), m=v_3(z) and
  d=J_h(y)-J_(h-1)(z). Then lambda^m<=2z-lambda^d y<=lambda^d.
  A(y)=z iff d=m, in which case d=k(y). Otherwise d>=3,
  z>27y/16 and if d=3 then 16z-27y is in {13,15,21}.
  At v=23, h=8 the switch y=313, z=529 has d=3.
  No minimizing path from y>3 divisible by three starts with
  (2,2,2,2,2,1,1,1,2,2,a,b) for a,b in {1,2} or with
  (2,2,2,2,2,1,1,2,2,1,1,2). For every integer q>=1 there
  are arbitrarily large records u with exponent word (2,2,2,1)^q
  and A^i u=Y_(j-i)(A^j u) for all 0<=i<j<=4q. Every nonempty
  prefix has multiplier lambda^J_h(u)/2^h>1. No fixed positive
  record has this word for unbounded q.
  [map: even departures of shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:42:36Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/_proof|_proof]]: Compare adjacent depths by prepending one step and deleting one
step. A negative rational cycle maximizes the affine offset at
every depth. Its finite inverse trees transfer to positive targets.

[[theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/evidence/_index|evidence/]]: Compare exact prices at adjacent even depths, check five
substitutions and exclude entry to a rational cycle from
the entire specified range of odd numerators.

***

**One extra even departure can change the minimizing path only
at a cost of at least three extra odd departures.** The bound is
sharp. A path can also expand over arbitrarily many steps while
minimizing on every subinterval.

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. At an even
departure $x$ record $y=x+1$. One step between records comprises
the even departure and all immediately following odd departures.
On odd records $y\ge3$ put
$$
 \lambda=3/2,\qquad k(y)=v_2(y+1)-1,\qquad
 A(y)=\lambda^{k(y)}(y+1)/2,\qquad
 J_h(y)=\sum_{0\le i<h} k(A^i y).
$$
For every odd $v\ge3$ and integer $h\ge0$ there is a unique
minimizer $Y_h(v)$ of $\lambda^{J_h(y)}y$ over $A^h y=v$.
All positive records are eligible, including multiples of three.
Earlier visits to $v$ are allowed.

For $h\ge1$ write $y=Y_h(v)$, $z=Y_{h-1}(v)$, $m=v_3(z)$ and
$d=J_h(y)-J_{h-1}(z)$. Then
$$
                \lambda^m\le2z-\lambda^d y\le\lambda^d.
$$
The step is direct, $A(y)=z$, exactly when $d=m$, and then
$d=k(y)$. Otherwise call it a switch. Every switch has $d\ge3$
and $z>27y/16$. At $d=3$ a switch requires
$16z-27y\in\{13,15,21\}$. The pair $Y_8(23)=313$, $Y_7(23)=529$
gives a switch with $d=3$.

For $y>3$ divisible by three, none of the following five words of
successive $k$ values can begin a minimizing path from $y$.
$$
 \begin{gathered}
 (2,2,2,2,2,1,1,1,2,2,a,b)\qquad(a,b\in\{1,2\}),\\
 (2,2,2,2,2,1,1,2,2,1,1,2).
 \end{gathered}
$$

For every integer $q\ge1$ there are arbitrarily large odd records
$u$ whose first $4q$ exponents form $(2,2,2,1)^q$ and satisfy
$$
             A^i u=Y_{j-i}(A^j u)\qquad(0\le i<j\le4q).
$$
Every nonempty prefix of this word has multiplier
$\lambda^{J_h(u)}/2^h>1$. No fixed positive record realizes
these words for unbounded $q$.

## What it says

The depth counts only even departures. The comparison at a
subinterval includes every path of that depth to its last record,
without a separate restriction on the number of odd departures.
The multiplier per four steps in the construction is $2187/2048$.
The [proof](_proof.md) transfers the entire finite inverse tree
of a negative rational cycle, so all subinterval comparisons hold
on the same positive path for each $q$.

## What it does not give

The initial record can depend on $q$. A fixed finite test of
optimality and prefix growth cannot rule out all such paths.
The argument neither constructs an infinite expanding integer
path nor excludes nonperiodic ones.

## Comparison

[[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268]]
and [[theory/models_computation/source_elimination/L13040_fixed_source_even_minima/_index|L13040]]
minimize the odd head plus one with an upper bound on even letters.
[[theory/g2_divergence/pole_excursions/L8398_ordinary_inverse_quota_barrier/_index|L8398]]
maximizes a multiplier under an odd quota.
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]]
compares adjacent odd depths, and
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
bounds duration at fixed odd depth. Here the even depth is exact
and each source carries its own odd-count factor.

## Standing

Author-recorded at tier 0. The result comes from a working proof
on even departures. Two Astra readers separate from its writer
and the card author checked the adjacent comparison and the
expanding family and replayed the finite calculations. The card
author derived the comparisons, exclusions and transfer and
recomputed the finite cases. No verification tier is claimed
from the readings.

**Dependency roles.** The proof uses the finite checks described
below. The cited claims serve only for comparison.

## How to verify

Check both inequalities by adding or removing the first step,
then check the three short substitutions in Section 2. In the
expanding family check the sign of the price at a negative record
and the ternary precision needed by every child of a node.
Run the [[theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/evidence/_index|finite comparisons and numerator test]]
from the repository root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/evidence/main.py
~~~

## Roadmap

The comparison and the varying-start construction are complete.
An obstruction for a fixed origin would need further control
across depths.
