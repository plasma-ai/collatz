---
name: theory/models_computation/tao_power_rate/L14083_hitting_times_from_the_third_endpoint_mass
desc: |
  Rates for the third most common endpoint at one late
  date test individual hitting times, even on samples
  conditioned to avoid early descent.
tags: []
sources: []
id: L14083
statement: |
  Use positive shortcut T. Take uniform starts in
  [2^b,2^(b+1)) at integer b and sort the endpoint masses
  at date 5b in decreasing order with ties. Let Q_b be
  sqrt(b) times the third mass. For fixed 0<g<=1,
  Q_b=O(exp(-c b^g)) for some c>0 iff every input x hits
  {1,2} within O((1+ln x)^(1/g)) steps. Some power saving
  in b is equivalent to a polynomial individual bound in x.
  Dyadic b suffice. These tests persist with any prescribed
  short parity prefix, or conditioning on no descent or
  on first descent at a specified short date, and one short
  ternary restriction. An optional sharper reverse power
  uses the inputs to L13886. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13814, L13822, L13886, L14055]
created: 2026-12-17T22:05:09Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14083_hitting_times_from_the_third_endpoint_mass

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14083_hitting_times_from_the_third_endpoint_mass/_proof|_proof]]: Keep a single duration at a rare target and transfer its mass to the late date.

***

**A rate for the third largest endpoint mass tests how long
each integer can take to reach the ordinary cycle.**

## The test

Use $T(2x)=x$, $T(2x+1)=3x+2$. Let $\tau(x)$ be the first
date in $\{1,2\}$, possibly infinite. For each large integer
$b$ draw $X$ uniformly on the integers in $[2^b,2^{b+1})$.
Sort the probabilities $\Pr(T^{5b}X=y)$ in decreasing order,
counting ties and padding with zeros. Write
$$
                    Q_b=\sqrt b\,p_{(3)} .
$$

* For every fixed $0<\gamma\le1$,
  $Q_b\ll\exp(-c b^\gamma)$ for some $c>0$ if and only if
  $\tau(x)\ll(1+\ln x)^{1/\gamma}$ for all $x\ge1$.
* $Q_b\ll b^{-\delta}$ for some $\delta>0$ if and only if
  $\tau(x)\ll x^A$ for some $A>0$ and all $x\ge1$.
  A saving $\delta$ gives $A=1/\delta$. In reverse one
  may use $\delta=1/(25A)$. With the inputs of
  [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]],
  including the finite-place Subspace Theorem and its integer
  checks, any $\delta<(1-0.90679804)/A$ with $\delta>0$ works.
* $\liminf_b Q_b=0$ if and only if every input reaches one.
  In that case $Q_b\to0$.

All tests may use only $b=2^j$. In particular the first
test includes the uniform logarithmic bound at $\gamma=1$.
No decay estimate of this kind is proved here.

## Conditioned samples

The same conclusions hold for any one sequence of the
following nonempty samples. Fix a sufficiently small absolute
$\epsilon>0$. At each $b$ one may prescribe $X$ modulo $3^e$
and impose one of these conditions, with $0\le d,e\le\epsilon b$.

1. Prescribe all first $d$ departure parities.
2. Require $T^iX\ge X$ for every $1\le i\le d$.
3. Require the first strict descent below $X$ at $d\ge1$.

The sample is uniform after conditioning. The word, residue,
lengths and choice of condition can vary with $b$. The scale
factor remains $\sqrt b$ and the observation date remains $5b$.

## Comparison

[[theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram/_index|L14079]]
treats qualitative ranks and recovers a limiting curve.
[[theory/g2_divergence/L14025_midpoint_and_crossing_rates/_index|L14025]]
uses midpoint minima. The test in
[[theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_index|L14055]]
keeps unequal neighbors and checks missing one. Here neither
endpoint labels nor the earlier trajectory are needed in the
unconditioned statistic. The proof uses strict arrivals,
building on the local clock estimates of Plasma AI for
individual durations, including the harmonic shell and the
fixed odd count comparisons.

## Roadmap

The rate for the third largest endpoint mass still needs to
be bounded to deduce individual hitting-time bounds.
