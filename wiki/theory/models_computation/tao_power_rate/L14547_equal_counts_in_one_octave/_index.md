---
name: theory/models_computation/tao_power_rate/L14547_equal_counts_in_one_octave
desc: |
  Two reciprocal draws from one octave can agree in site and
  odd count at a late date while both paths are still simple.
  Three neighboring dates recover the sum of squared densities
  of escaping components. A single date already tests escape.
tags: []
sources: []
id: L14547
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Take binary
  logs, theta=log 3, delta=2-theta, X real tending to infinity,
  N=(log X)/delta and H=ceil(5 log X). Draw x,x' independently
  from the odd integers in [X,2X) with probabilities proportional
  to 1/x. For integers a,k let P_X(a,k) be the probability of
  equal endpoints at times H+a,H respectively with first odd
  departure count minus second equal to k, requiring each path
  separately to have distinct sites through its endpoint.
  Take zero if H+a<0. Components use meeting at arbitrary dates.
  For each escaping component E let nu_E be the weak limit of
  the sum over x<=Y in E of unit atoms at log q(x), divided by Y,
  using all positive starts and q(x) the product of 3u/(3u+1)
  at all odd departures u. Write d_E for its mass, the natural
  density. Put Q=sum_E d_E^2 and
  W(t)=sum_E integral (1-|t+u-v|)_+ dnu_E(u) dnu_E(v).
  Uniformly in integers a,k,
  sqrt(N) P_X(a,k) =
  delta exp(-delta^2 k^2/(8N)) W(a-theta k)/sqrt(8 pi)+o(1).
  Summing on |a-theta k|<2 replaces W by Q with uniform o(1).
  At k=0 this uses exactly a=-1,0,1. Also
  (1-log(29/20)/2) Q <= W(0) <= Q.
  At equal dates and endpoints the counts automatically agree
  on simple paths. No orbit escapes iff liminf sqrt(N) P_X(0,0)=0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13889, L14131, L14158, L14199, L14316]
created: 2026-12-24T06:24:19Z
updated: 2026-12-24T06:24:26Z
---

# theory/models_computation/tao_power_rate/L14547_equal_counts_in_one_octave

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14547_equal_counts_in_one_octave/_proof|_proof]]: Control discarded paths by a uniform first-visit bound.
At one fixed odd site in each escaping component count
odd departures and round the duration on the input octave.

***

**At equal odd counts, summing the collision probabilities
over three dates measures the squared densities of escaping
components. The middle date alone detects escape.**

## Statement

Use the shortcut $T(2u)=u$, $T(2u+1)=3u+2$ on positive
integers. Write $J_h(x)$ for the odd departures before date $h$.
Take binary logarithms and put
$$
 \theta=\log 3,\qquad \delta=2-\theta,\qquad
 N=\frac{\log X}{\delta},\qquad H=\lceil5\log X\rceil .
$$
For real $X\ge2$ draw $x,x'$ independently from the odd integers
in $[X,2X)$, giving each integer probability proportional to
its reciprocal. For integers $a,k$ let $P_X(a,k)$ be the
probability that
$$
 T^{H+a}x=T^H x',\qquad J_{H+a}(x)-J_H(x')=k
$$
and that each path separately has distinct sites from date
zero through its endpoint. Put $P_X(a,k)=0$ when $H+a<0$.

Two starts belong to the same component if their paths meet,
allowing different dates. Sum below over the components $E$
whose paths tend to infinity. Put
$$
 q(x)=\prod_{i\ge0:\ T^ix\ {\rm odd}}\frac{3T^i x}{3T^i x+1}
       \qquad(x\in E).
$$
Let $\nu_E$ be the weak limit as $Y\to\infty$ of the sum of
unit atoms at $\log q(x)$ for **all** positive $x\le Y$ in $E$,
divided by $Y$. It has mass the natural density $d_E$. Put
$$
 \begin{aligned}
 Q&=\sum_E d_E^2,\\
 W(t)&=\sum_E\iint (1-|t+u-v|)_+\,d\nu_E(u)\,d\nu_E(v).
 \end{aligned}
$$
Here $s_+=\max(s,0)$. As $X\to\infty$, uniformly in integers
$a,k$,
$$
 \sqrt N\,P_X(a,k)
 =\frac{\delta}{\sqrt{8\pi}}\,
   e^{-\delta^2 k^2/(8N)} W(a-\theta k)+o(1).                 \tag{1}
$$
Consequently, uniformly in integer $k$,
$$
 \sqrt N\sum_{|a-\theta k|<2}P_X(a,k)
 =\frac{\delta}{\sqrt{8\pi}}\,e^{-\delta^2 k^2/(8N)} Q+o(1).
                                                               \tag{2}
$$
For $k=0$ the sum uses $a=-1,0,1$. Also
$$
       (1-\tfrac12\log(29/20))Q\le W(0)\le Q.                  \tag{3}
$$
At equal dates and endpoints on simple paths the odd counts
automatically agree. Thus no positive orbit escapes if and only if
$\liminf_{X\to\infty}\sqrt N\,P_X(0,0)=0$.

## What it says

Both tests at $k=0$ use only paths through $H+1$. There is no
need to identify components, test whether an endpoint ever
returns or compute a limiting correction measure to run the
finite experiment. Omitting identical starts preserves the
limits since their probability is $O(1/X)$.

## What it does not give

The agreement need not be the first meeting. Paths entering
a cycle need not have repeated yet at a given finite date.
The proof supplies no decay beyond the displayed estimate
and leaves extra cycles open.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram/_index|L14079]]
uses ranks of endpoint masses at a late date.
[[theory/models_computation/tao_power_rate/L14392_joint_collisions_on_two_clocks/_index|L14392]]
counts coincidences on the shortcut and ordinary clocks
with cycles retained. The paper's “Separation of the counts” in
`paper/parts/p04_backward_tree/conditional_starts.tex` gives
the count separation at a fixed shortcut first visit on an octave.
[[theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_index|L14365]]
tests a corrected height interval at a fixed number of odd
returns. Here the starting octave is imposed on the actual
integers. The observation fixes the shortcut dates and the
difference of odd counts. The dependence on their offsets
is given by the product measures in (1).

## Standing

Author-recorded at tier 0. The collision test and the proposed
product formula came from a separate calculation with many
targets. The card author derived the proof here with one
target per retained component, including the uniform estimate
and (3). No independent verification is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the component masses and their exhaustion by visitors.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
limits the range of the log products.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
bounds the time to each fixed site.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_proof|L14158, proof]]
gives the marked reciprocal row.
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199]]
bounds each endpoint and count uniformly.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
gives the limiting product measure.

## How to verify

Check the scale of the discarded pairs using the singleton
bound. Subtract the even starts before normalizing the
reciprocal octave. Verify the sign of each rounding shift and
the integral of the two Gaussian factors.

## Roadmap

An upper bound $o(1/\sqrt N)$ along a sequence at equal dates
and counts would exclude escape. No bound on the product
support alone forces this.
