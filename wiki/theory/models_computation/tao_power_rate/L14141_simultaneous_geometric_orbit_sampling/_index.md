---
name: theory/models_computation/tao_power_rate/L14141_simultaneous_geometric_orbit_sampling
desc: |
  For almost every multiplier, geometric samples of a mark
  recover its mean at the stated ratios. At ratio 4/3 both
  extremes occur along any prescribed unbounded set of lengths,
  simultaneously for all nondegenerate binary marks and all
  increasing index sequences of positive lower density.
tags: []
sources: []
id: L14141
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. A mark is a
  bounded real function satisfying f(Tx)=f(x) outside a finite
  set, extended by zero at nonpositive integers. Write d(f) for
  its limiting mean over uniform integers 1 through X as X tends
  to infinity. For every mark f and all rationals r,s with
  q=2^r 3^s>1 and r+2s nonzero, for Lebesgue almost every t>0
  the average of f(floor(t q^k)) over k=1,...,N tends to d(f)
  as N tends to infinity. At ratio 4/3 fix any unbounded set S
  of positive integers. For Lebesgue almost every t>0, simultaneously
  for every {0,1}-valued mark f with 0<d(f)<1 and every strictly
  increasing sequence of positive integers k_i=O(i), the average
  B_N of f(floor(t (4/3)^(k_i))) over i=1,...,N satisfies
  liminf B_N=0 and limsup B_N=1 as N tends to infinity in S.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14141_simultaneous_geometric_orbit_sampling

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14141_simultaneous_geometric_orbit_sampling/_proof|_proof]]: Sum the errors of dyadic smoothing by a rotation maximal
inequality. At ratio 4/3 transfer persistence to every interval
and use countably many strict first-arrival tests.

***

**At ratio $4/3$ one set of multipliers of full measure gives
both extreme averages for all the marks and index sequences
below once the averaging lengths have been fixed.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. A mark is
a bounded real function satisfying $f(Tx)=f(x)$ off a finite
set. Extend it by zero on nonpositive integers and write
$$
 d(f)=\lim_{X\to\infty}\frac1X\sum_{1\le x\le X}f(x).
$$

For each mark $f$ and all $r,s\in\mathbb Q$ with $q=2^r3^s>1$
and $r+2s\ne0$, for Lebesgue almost every $t>0$,
$$
 \frac1N\sum_{k=1}^N f(\lfloor tq^k\rfloor)\longrightarrow d(f)
 \qquad (N\to\infty).
$$

For ratio $4/3$ fix any unbounded set $\mathcal N$ of positive
integers. For Lebesgue almost every $t>0$, simultaneously for
every $\{0,1\}$-valued mark $f$ with $0<d(f)<1$ and every
strictly increasing sequence of positive integers $k_i=O(i)$,
put
$$
 B_N=\frac1N\sum_{i=1}^N f(\lfloor t(4/3)^{k_i}\rfloor).
$$
Then
$$
 \liminf_{\substack{N\to\infty\\N\in\mathcal N}}B_N=0,\qquad
 \limsup_{\substack{N\to\infty\\N\in\mathcal N}}B_N=1 .
$$

## What it says

The index sequence may be chosen after the multiplier. Its
range must have positive lower density, equivalently $k_i\le di$
for all $i$ and some integer $d\ge1$. In particular this allows
every sequence $k_i=hi$ with a positive integer $h$.

## What it does not give

The exceptional null set may depend on $\mathcal N$. Choosing
only lengths with high averages after observing $t$ would
exclude the lower extreme. The assertion gives no conclusion
for an individual multiplier such as $t=1$.

## What was on file and what is new

Under the finite-place rational Subspace Theorem, L13861
preserves a mark's ordinary mean on integer polynomial values
of degree at least two with positive leading coefficient.
Here the arguments are integer parts along a geometric
progression. Since $\log_2(4/3)=2-\log_2 3$, two shortcut steps
per index cancel precisely this height increment at the mean
odd count.

## Standing

Proved, tier 0. This is clause (6) of
`theorem_d_mark_at_related_starts` in
`paper/parts/front_matter/introduction.tex`. The proof derives
the two limits from row estimates and persistence in
`paper/parts/p02_two_starts/geometric_progressions.tex`.

**Dependency roles.** The paper supplies the ordinary means,
the comparison of dyadic averages and the lower bound for a
whole block of marked indices. The proof uses the maximal
inequality for a measure-preserving rotation and the Lebesgue
density theorem in the forms proved there. Strict first
arrivals above the defects allow countably many tests to cover
all the binary marks.

## How to verify

In [_proof.md](_proof.md) check the slope in the binomial
estimate and sum the errors over dyadic lengths and ranks
separately. For $4/3$ check the lower bound on every interval
and take the countable intersection before choosing the mark
or the sampled indices.

## Roadmap

Convergence at the specified ratios and the simultaneous
oscillation assertion at $4/3$ are proved.
