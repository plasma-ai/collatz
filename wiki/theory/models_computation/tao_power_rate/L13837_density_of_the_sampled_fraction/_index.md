---
name: theory/models_computation/tao_power_rate/L13837_density_of_the_sampled_fraction
desc: |
  The sampled fraction at a large maximum has
  a density. Independent forward gaps under
  the tilted law eventually give the unique
  optimal first inverse gap at every date.
tags: []
sources: []
id: L13837
statement: |
  Use X,Z,M,R,nu of L13836. Prepend independent
  gaps G_i of law 3*4^(-g) to this inverse word,
  one at each date. Write W_n for their cumulative
  multiplier and U_n=sum_(0<=i<n) 1/(3 W_i).
  Put Z_n=W_n(Z+U_n). Then M(Z_n)/W_n and
  R(Z_n)/W_n converge almost surely to finite
  positive limits M_* and R_*. Eventually G_n
  is the unique optimal first gap at Z_n and
  M(Z_n)/W_n-U_n is constant. Put X_*=X+lim U_n.
  The law of X_*/M_* is t nu(dt) divided by the
  mean of nu. Both laws are absolutely continuous.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13779, L13834, L13836]
created: 2026-12-13T12:40:34Z
updated: 2026-12-13T12:49:40Z
---

# theory/models_computation/tao_power_rate/L13837_density_of_the_sampled_fraction

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13837_density_of_the_sampled_fraction/_proof|_proof]]: Sum a change of measure over all dates.
Use the order of mixed pairs to control
nearly resonant frequencies, then linearize
the logarithm of the limiting deficit.

***

**The fraction of a large maximum realized by a
sampled inverse path has a density.**

## Statement

For the shortcut $T(2x)=x,T(2x+1)=3x+2$, take the
random real and ternary offsets $X,Z$ of
[[theory/models_computation/tao_power_rate/L13836_tail_of_the_sampled_maximum/_index|L13836]], the maximum function $M$, the
ternary density $R$ and the limiting law $\nu$ there.
Thus $\nu$ is the limiting law of $X/M(Z)$ given
$M(Z)>Y$ as $Y\to\infty$.

Independently of this inverse path take forward gaps
$G_i$ with independent probabilities $Q(g)=3\cdot4^{-g}$.
With $L_g=3\cdot2^{-g}$ use
$$
 W_0=1,\qquad W_n=\prod_{i=1}^n L_{G_i},\qquad
 U_n=\sum_{i=0}^{n-1}\frac1{3W_i}.
$$
Put $U=\lim U_n$, $X_n=W_n(X+U_n)$ and $Z_n=W_n(Z+U_n)$.
This applies $u\mapsto (3u+1)2^{-G_i}$ to both values
at each date. Almost surely $U$ is finite and
$$
       M(Z_n)/W_n\to M_*,\qquad R(Z_n)/W_n\to R_*
$$
with both limits finite and positive. Eventually $G_n$
is the unique first inverse gap giving the maximum
at $Z_n$. In particular $M(Z_n)/W_n-U_n$ is eventually
constant. Put $X_*=X+U$. Then
$$
    \operatorname{Law}(X_*/M_*)(dt)
                       =\frac{t\,d\nu(t)}{\int t\,d\nu(t)} .
$$
Both probability measures are absolutely continuous
relative to length on $(0,1)$.

## What it says

The two independent gap laws give an expression for
the limiting distribution without a high threshold.
The random optimum becomes exact after finite time.

## What it does not give

The forward gaps here are independent of the initial
trits. Fixing the valuation sequence of a given integer
removes the random continuation used for smoothing.

## Comparison

[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]] identifies the ternary density tail.
[[theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset/_index|L13834]] controls overlapping branches.
Here summation over dates on a single inverse path
turns the overlap estimate into eventual optimality.

The search covered angular density, the sampled fraction
and the largest compatible offset in the ledger, theory,
research and library.

## Standing

Proved, tier 0, recorded by Plasma AI. The sampled
tail and the comparison at a multiplier stop are
from L13836.

## How to verify

Check the tilt of all first $n$ gaps before summing
over $n$. In the Fourier estimate keep the independent
order of each mixed pair after fixing the counts. Use
the countable family of fixed prefixes before selecting
a stabilization date.

## Roadmap

- [x] Prove absolute continuity of the limiting law.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound the density near both endpoints.
