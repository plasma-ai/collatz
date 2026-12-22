---
name: theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram
desc: |
  Two sorted endpoint masses at one date detect extra cycles
  and escape separately. The larger rank has a limit after
  scaling even with infinitely many cycles.
tags: []
sources: []
id: L14079
statement: |
  For positive shortcut T put theta=log_2 3, g=1-theta/2,
  N=floor(b/g), R=theta sqrt(N)/(2g). Sort the endpoint
  probabilities of T^t X decreasingly as P_(k), keeping ties.
  Draw X uniformly through 2^b or in (2^b,2^(b+1)], or with
  weights proportional to 1/x in (2^b,3*2^b]. For integer
  b tending to infinity and (t-N)/R tending to z real or
  plus infinity, P_(3) has positive lower limit with an
  extra cycle and tends to zero otherwise. For k/R tending
  to any finite positive number, R P_(k) has a finite limit
  positive exactly with escape. The limit inverts the
  averaged Gaussian superlevel lengths of the escaping
  component profiles. At z=plus infinity, R P_(3) tends
  to infinity with an extra cycle, to a finite positive
  number with escape alone, and to zero under convergence.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13782, L13817]
created: 2026-12-17T21:12:11Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram/_proof|_proof]]: Count the sites on each escaping path. Keep the clock
phase for uniform starts and truncate the first sites before
counting contributions from cycles.

***

**In the limit, one histogram per sample size separates escape
from additional cycles without reading any endpoint label.**

## Two tests

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Put
$$
 \theta=\log_2 3,\qquad g=1-\theta/2,\qquad
 N=\lfloor b/g\rfloor,\qquad R=\theta\sqrt N/(2g).
$$
Take positive integers $b\to\infty$ and integer dates $t$
with $(t-N)/R\to z\in\mathbb R\cup\{+\infty\}$. Draw $X$
uniformly through $2^b$, uniformly on $(2^b,2^{b+1}]$, or
with weights proportional to $1/x$ on $(2^b,3\cdot2^b]$.
Sort $P(y)=\Pr(T^t X=y)$ decreasingly as $P_{(k)}$, with
one entry per site, retaining ties and padding by zeros.

* $P_{(3)}$ tends to zero if the only cycle is $1,2$.
  Any additional cycle gives positive lower limit.
* If $k/R\to\lambda\in(0,\infty)$ then $RP_{(k)}$ has
  a finite limit, positive exactly when some orbit escapes.
  Any number of cycles is allowed.

Thus at $t=N$ convergence of every start is equivalent to
$$
 \liminf_b\big(P_{(3)}+RP_{(\lceil R\rceil)}\big)=0.
$$
At $z=+\infty$, for example $t=5b$, $RP_{(3)}$ alone
tends to zero under convergence, to a finite positive limit
with escape alone, and to infinity with any additional cycle.
The growing rank still detects escape in the last case.

## The limiting count

In each component $C$ under eventual meeting at arbitrary
dates let $d_C$ denote natural density. Write $\langle\cdot\rangle$
for the normalized integral on the circle of length $\theta$,
and $\phi$ for the standard normal density. Each escaping
component has a continuous nonnegative profile $F_C$ of mean
$d_C$, defined in the proof. For harmonic weights $F_C=d_C$.
For each $v>0$,
$$
 \lim_b R^{-1}\#\{y:RP(y)>v\}
   =H_z(v)=\sum_{C\ {\rm escaping}}
       \left\langle\left|\{u\le z:F_C(w)\phi(u)>v\}\right|\right\rangle ,
$$
where bars denote length. With escape the rank limit above is
the unique positive solution of $H_z(v)=\lambda$. At late
dates the scaled limit for any fixed rank above the number
of periodic sites is $\phi(0)\max_C\|F_C\|_\infty$ over
escaping components, with empty maximum zero. Every fixed rank at most the
number of periodic sites then diverges after scaling.

## Roadmap

[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
supplies the first-arrival estimate and its stopped comparison.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
ensures positive component densities. The first-arrival curve
and the periodic clock profiles for uniform starts build on
the corresponding arguments of Plasma AI. The proof derives
the profiles from the stopped comparison and counts all
endpoint visits. Check the distinction between a fixed and
a growing rank, the order of the truncations for long cycles
and the inversion at the central date. There is no estimate
here forcing either test to vanish.
