---
name: theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts
desc: |
  Differences of threshold counts at adjacent odd returns give
  the densities of escaping components. Counting all visits,
  including repeats, recovers the distribution of density per
  odd cycle site.
tags: []
sources: []
id: L14536
statement: |
  Use T(2u)=u and T(2u+1)=3u+2 on positive integers. On positive
  odd x use Sx=(3x+1)/2^(v_2(3x+1)). Components C under meeting at
  possibly unequal dates have natural densities d_C. Let delta_e
  be their total density over escaping components. On cyclic C
  let k_C be the number of odd sites in the cycle. For n>=1 and
  j=n,n+1 give each positive odd x<=8^n mass 2/(x ln(4/3)) at
  S^j x. For t>=0 count odd sites y<=3^n of mass greater than t.
  Let K_n(t) be the count at j=n+1 minus that at j=n. Write
  K_n^o(t) for the same difference using just contributions
  from starts with no visit to y at any earlier date, including
  date zero.
  Let K(t) count escaping components with d_C>t for t>0.
  Then K_n tends to K in L^1(0,R) for each finite R>0, K_n^o
  tends to K in L^1(0,infinity), and on each compact subset
  of the complement of a countable compact set in [0,infinity)
  containing zero, K_n^o=K eventually. The integral of |K_n| tends
  to one. For every bounded continuous f on [0,infinity), the
  integral of f(t/n) K_n(t) over t>=0 tends to delta_e f(0) plus
  sum over cyclic C of d_C f(d_C/k_C). For f(s)=s this also
  holds. Call this last limit m. Put e=lim integral of K_n
  from zero to one. Then e=delta_e and m<=(1-e)^2<=1.
  The first equality holds iff there is no extra cycle, the
  second iff there is no escape. Thus m=1 iff every positive
  start reaches one. [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14133, L14169, L14170]
created: 2026-12-24T05:57:51Z
updated: 2026-12-24T05:57:51Z
---

# theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts/_proof|_proof]]: Decompose the difference into summable sources. The interval
indicators telescope on escaping rays. On cycles they move
to heights proportional to the number of returns.

***

Use $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers.
Two starts belong to the same component if their orbits meet,
allowing different dates. Write $d_C$ for the natural density of
a component. It either escapes to infinity or contains a cycle.
Write $\delta_e$ for the total density of escaping components
and $k_C$ for the number of odd sites on the cycle in a cyclic
component.

## The two counts

Set $\kappa=\ln(4/3)/2$. For $n\ge1$ and $j=n,n+1$, take positive
odd starts and targets. Let $S$ be the next odd site under $T$,
continuing past one. Put

$$
 A_{j,n}(y)=\frac1\kappa\sum_{\substack{x\le8^n\\S^jx=y}}\frac1x,
 \qquad
 K_n(t)=\sum_{y\le3^n}
   \left([A_{n+1,n}(y)>t]-[A_{n,n}(y)>t]\right).
$$

Use $K_n^\circ$ for the same statistic with each contribution
restricted to the first visit of $x$ to $y$, including time zero.
For $t>0$ put $K(t)=\#\{C\text{ escaping}:d_C>t\}$. Then

$$
 \int_0^R|K_n(t)-K(t)|\,dt\to0,\qquad
 \int_0^\infty|K_n^\circ(t)-K(t)|\,dt\to0
$$

for every fixed $R>0$. There is a countable compact set
$E\subset[0,\infty)$ containing zero such that $K_n^\circ=K$
eventually on each compact subset of its complement in the
positive reals. On the scale of $n$ we have

$$
 \lim_{n\to\infty}\int_0^\infty f(t/n)K_n(t)\,dt
 =\delta_e f(0)+\sum_{C\ {\rm cyclic}}d_C f(d_C/k_C)
$$

for every bounded continuous $f$ on $[0,\infty)$, with
$\int_0^\infty |K_n(t)|\,dt\to1$. In particular,

$$
 \frac1{2n}\sum_{y\le3^n}
 (A_{n+1,n}(y)^2-A_{n,n}(y)^2)
 \to\sum_{C\ {\rm cyclic}}d_C^2/k_C .
$$

Call the last limit $m_K$ and put $e_K=\lim_n\int_0^1 K_n(t)\,dt$.
Then $e_K=\delta_e$ and

$$
                     m_K\le(1-e_K)^2\le1.
$$

The first equality holds exactly when there is no extra cycle.
The second holds exactly when no orbit escapes. Thus $m_K=1$ if
and only if all starts reach one.
The jumps of $K$ give the escaping component densities with
multiplicity. The limit after rescaling groups cyclic components
with equal $d_C/k_C$. Neither result computes the limiting
densities or gives an effective date for the exact counts.

## Related results

[[theory/models_computation/tao_power_rate/L14523_first_visit_moment_increments/_index|L14523 (3)]]
gives a uniform limit for Lipschitz tests of first visits at
different cutoffs. Integrating a bounded measurable function of
the threshold from zero gives just such a test. The exact count off a countable set uses
the positions of the jumps as well.
[[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_index|L14411]]
uses thresholds on visitor densities. Here the rows are finite.
[[theory/models_computation/tao_power_rate/L14361_increments_of_the_reciprocal_square/_index|L14361]]
uses shortcut time and divides squares by a visit count that
includes time zero. Here all targets have the same normalization.
See `mass_count_law` and `mass_count_tests` in
`paper/parts/p04_backward_tree/inverse_mass.tex`.
