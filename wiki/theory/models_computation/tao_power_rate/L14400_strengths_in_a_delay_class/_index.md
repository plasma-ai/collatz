---
name: theory/models_computation/tao_power_rate/L14400_strengths_in_a_delay_class
desc: |
  At each large ordinary delay the least predecessor of an
  odd target prime to three has positive linear strength in
  each class of every subexponential modulus. Each fixed
  strength occurs exponentially often at compatible delays.
tags: []
sources:
  - "Eric Roosendaal, Class Records and 3x+1 strength and strength records"
  - "Nikzad et al., hexagonmath.org 2611.00033, Theorems 3.5 and 6.3, Lemma 6.2"
  - "Alex Skryl, Uniform inverse pressure from the carry argument, Section 5"
  - "Anthony Garcia-Labiad, Exact totals and moment spectra for Collatz inverse trees, version 1, Theorem 5.1"
id: L14400
statement: |
  Take the ordinary map (halve if even, triple and add one
  if odd). Let D be the first visit time to a positive odd y
  and k the number of odd steps. Call 8k-3D the strength.
  Let K_D(y) be the largest k there. In increasing order of
  the starts the strengths descend from 8K_D(y)-3D to -3D
  with successive differences 0 or -8. K_D is nondecreasing
  and K_(D+2)<=K_D+1. Let p_* be the positive solution of
  H_2(p)=p log_2 3 for binary entropy H_2. Put
  alpha_*=8p_*/(1+p_*)-3>0. For any M(D)>=1 with ln M=o(D),
  uniformly for 3 not dividing y and all classes modulo any
  m<=M, the least start at delay D in that class exists and
  has strength at least (alpha_*-o(1))D. For each fixed integer
  s and D tending to infinity with s=-3D mod 8 the number of
  starts there of strength s is at least (3125/2916)^(D/8-o(D)).
  For y=1 uniform convergence of the least starts' normalized
  strengths to alpha_* for all such M is equivalent to
  limsup t_1(x)/ln x = 1/(ln 2-p_* ln 3) over x tending to
  infinity that reach one. Here t_1 uses the shortcut map
  T(2n)=n, T(2n+1)=3n+2. [map: ordinary and shortcut]
status: proved
tier: 0
depends_on: [L14179]
created: 2026-12-23T03:05:53Z
updated: 2026-12-23T03:05:53Z
---

# theory/models_computation/tao_power_rate/L14400_strengths_in_a_delay_class

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14400_strengths_in_a_delay_class/_proof|_proof]]: Order the predecessors by their odd count using the product
bound. Apply the uniform inverse path count at each fixed
fraction below the stopping-time threshold.

***

**The order within a delay class.** A visit to an odd target
after $D$ ordinary steps with $k$ odd inputs takes $H=D-k$
shortcut steps. The strength $5k-3H$ is largest at the least
start. A prescribed residue class may lose levels of the
strength progression. Nevertheless each fixed compatible
strength occurs exponentially often in every class in the
range of the statement.

## What it does not give

The limiting slope of the maximum strength at $1$ is unknown.
A lower bound for that maximum leaves open an upper bound and
the existence of starts that never visit $1$.

## Standing

Proved, tier 0. Two independent readers of the argument for
the manuscript checked the counting input and the scope of the
source claims. These readings are separate from tier grading.

**Prior work.** For $y=1$ the
[strength questions](http://www.ericr.nl/wondrous/strengths.html)
and the [class records](http://www.ericr.nl/wondrous/) are due to
Roosendaal. The qualitative answers already follow from
[Nikzad, Frinkle and Bagherzadeh](https://hexagonmath.org/pdf/2611.00033v1)
and the lower bounds on long paths discussed in the manuscript.
The bound for each fixed strength without a residue condition
also follows from Garcia-Labiad's Theorem 5.1.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date/_index|L14179]]
gives first visits at a prescribed shortcut time and odd count
in every class of a subexponential modulus. The product bound
in the paper orders the odd counts.

## How to verify

Read `ph_strength` and `ph_slow_paths` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Check the product estimate, the rule removing an odd step
and the change of variables between the two clocks.

## Roadmap

The bound $K_D(1)\le (p_* /(1+p_*)+o(1))D$ would give
the upper side of the stopping-time prediction.
