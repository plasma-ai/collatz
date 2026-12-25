---
name: theory/models_computation/tao_power_rate/L15050_parity_patterns_on_long_intervals
desc: |
  Long intervals can have different points of the critical
  segment. A single root sequence attains the optimal
  exponential count at every odd count simultaneously.
tags: []
sources: []
id: L15050
statement: |
  At shortcut depth H sample a path with weight t^j at any
  unit root modulo three, j the odd count. Keep any set
  between first visits from unit starts and the full tree.
  On every interval of at least delta H steps the frequencies
  of fixed patterns concentrate exponentially near the law
  of independent bits of bias t/(3+t) for 0<t<3/2, and near
  the segment from bias 1/3 to bias 1 at t=3/2. At every t>0
  these frequencies concentrate near the Bernoulli law of
  bias min(t/(3+t),p_*) outside an exponentially small
  fraction of unit classes. Above 3/2 they concentrate near
  the all-ones law at roots with maximal odd count H-o(H).
  At 3^(H+1)-1 each count attains its maximum rate in L15025
  and its whole-path pattern frequencies concentrate near
  the law given there. [map: T]
status: proved
tier: 0
depends_on: [L14148, L14177, L15025]
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# theory/models_computation/tao_power_rate/L15050_parity_patterns_on_long_intervals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15050_parity_patterns_on_long_intervals/_proof|_proof]]: Cut before and after the interval. Average over roots for
the typical law and force initial odd steps for attainment.

***

**The interval and the whole path need not have the same frequencies.**

## Statement

Use $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers. A unit
is prime to three. For each length $H$ and target $y$ a unit,
choose any set $B$ between first visits at $H$ from unit starts
and the whole level, including returns. Give each start weight
$t^j$ where $j$ counts odd departures. Normalize by the sum over
$B$. Fix $t>0$, a word length $l$, tolerance $\epsilon>0$ and
$0<\delta\le1$. On each interval of length at least $\delta H$,
repeat its letters periodically and compute the law of $l$
successive letters at a uniformly chosen position. The error
from omitting wraparound is $O(l/(\delta H))$.

Put $\theta=\log_2 3$, $f(p)=H_2(p)-\theta p$ and let $p_*$
be the positive zero of $f$. Let $\beta_p$ be the law of
independent bits of bias $p$ and $S$ the segment between
$\beta_{1/3}$ and $\beta_1$. For some $c>0$ and all sufficiently
large $H$, the probability
that any such interval has total variation distance above
$\epsilon$ from the indicated set is at most $2^{-cH}$.

1. At every root the set is the point $\beta_{t/(3+t)}$ if
   $t<3/2$ and is $S$ if $t=3/2$.
2. For all $t$, take the point $\beta_{\min(t/(3+t),p_*)}$
   except for a fraction at most $2^{-cH}$ of unit classes
   modulo $3^H$. This works for all positive representatives.
3. For $t>3/2$ along any sequence with maximum $j=H-o(H)$
   take $\beta_1$. This condition is equivalent to total
   mass $t^{H+o(H)}$. The starting depth may depend on the
   sequence.

At $a_H=3^{H+1}-1$ the number at each $j$ is $2^{Hg(j/H)+o(H)}$
uniformly, for $g$ in L15025. Given $j$, the whole path has
the law of patterns in L15025 up to the same exponential
exception. For $j\ge H/3$ the interval estimate with $S$
also holds. At $t>3/2$ in the pruned tree at $a_H$, the
number of steps left after the first inverse doubling
($-1$ if absent) converges in total variation exponentially
to a law with exponential tail and positive mass at $-1$.

## Standing

**Dependency roles.** L15025 supplies the whole-level pattern
bounds. L14177 gives the extremal weights. L14148 at a constant
profile gives the strict first visits used for lower bounds.
The proof uses the final path to an even target described in
`ph_off_center`.

The [[../library/bobcik_2026_exact_depth_asymptotics/theorem_1_3|unweighted interval law]]
and the [[../library/bobcik_2026_critical_parity_statistics/theorem_1_1|critical segment]]
for pruned trees are due to Bobčík. His
[[../library/bobcik_2026_critical_parity_statistics/theorem_1_2|two other regimes]]
use the total mass condition above the transition. These
comparisons use the published statements. Here the first
visit sandwich and conditioning on the exact count allow
a direct proof from the earlier rate estimates.

## How to verify

Read `ph_long_intervals` and `ph_first_double` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Distinguish fixed tolerances in pattern frequencies from
fixing the integer count. For $3\mid H$ and $j=2H/3$ the
whole-path frequency of $11$ concentrates at $5/9$.

## Roadmap

The result at $t=3/2$ does not determine the distribution
along the segment at the roots $a_H$.
