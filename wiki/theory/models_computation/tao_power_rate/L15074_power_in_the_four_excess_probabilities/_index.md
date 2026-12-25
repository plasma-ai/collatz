---
name: theory/models_computation/tao_power_rate/L15074_power_in_the_four_excess_probabilities
desc: |
  At the arrival scale the excess in four digit
  tests is bounded below using power 11.674 of
  the density of starts that miss one.
tags: []
sources: []
id: L15074
statement: |
  For T(2u)=u,T(2u+1)=3u+2 choose x uniform through X
  and p(r,m)=Pr(T^t x == r mod m) as X,t tend to infinity
  with (log2 X-gamma t)/((log2 3)sqrt(t)/2) tending to
  b>=0 finite, gamma=1-(log2 3)/2 and R=Phi(-b).
  Let d be the density missing 1. The lower limit of
  each of p(1,2)-1/2, p(2,3)-(1-R)2/3-R/2,
  p(3,4)-(1-R)/4-Rd/6 and p(8,9)-(1-R)22/63-Rd/6
  is at least c R d^11.674 for an absolute c>0.
  Use the inputs of L15072 and T1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13815, L15065, L15066, L15073]
created: 2026-12-25T01:26:07Z
updated: 2026-12-25T01:26:07Z
---

# theory/models_computation/tao_power_rate/L15074_power_in_the_four_excess_probabilities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15074_power_in_the_four_excess_probabilities/_proof|_proof]]: Cut at the first maximum of the penalized log
inverse multiplier. Two offset intervals at each
cut give disjoint groups with separated phases.

***

**The same choice of cut estimates the mass of exceptions
and separates the shifts in each phase integral.**

## Statement

Take $g=0.093689$, $T(2u)=u,T(2u+1)=3u+2$ and $x$
uniform through $X$. Put $\theta=\log_2 3,\gamma=1-\theta/2$,
$p_{r,m}=\Pr(T^tx\equiv r\bmod m)$. Take $X,t\to\infty$
with $(\log_2 X-\gamma t)/((\theta/2)\sqrt t)\to b$
for $0\le b<\infty$, and let $R=\Phi(-b)$. Write
$\delta=\delta_c+\delta_e$ for the density missing one,
split between the extra cycles and escaping components.
The lower limit of each of
$$
 \begin{gathered}
 p_{1,2}-1/2,\qquad p_{2,3}-(1-R)2/3-R/2,\\
 p_{3,4}-(1-R)/4-R\delta/6,\qquad
 p_{8,9}-(1-R)22/63-R\delta/6
 \end{gathered}
$$
is bounded below by a positive absolute constant times
$$
 R\left(\delta_c+\delta_e^{1+1/g}
                 +\sum_{C\ \mathrm{escaping}}(\min C)^{-2}\right).
$$
In particular $1+1/g<11.674$. The joint estimate is
$$
 \liminf(p_{2,3}/2+p_{8,9})\ge
 (1-R)(1/3+22/63)+R(1+\delta)/4 .
$$

## Standing

[[../library/freund_2026_delayed_parity/minima|Freund]]
quantifies the excess in one parity.
[[theory/models_computation/tao_power_rate/L13815_excess_in_four_terminal_tests/_index|L13815]]
gives the four tests and the joint estimate at $b=0$.
Use the phase formula in
[[theory/models_computation/tao_power_rate/L15065_parity_at_several_cutoffs/_index|L15065]]
and the residue computation in
[[theory/models_computation/tao_power_rate/L15066_sparse_residue_tests_at_arrival/_index|L15066]].
The exponent here uses
[[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_index|L15073]]
including its vector and separation inputs.

## How to verify

See `floor_excess` in
`paper/parts/p05_non_reaching_orbits/sparse_values.tex`.
The shorter image proof there gives power $11.91$.
The groups are disjoint as sets of starts.

## Roadmap

The estimates are lower bounds on the departure from
the prediction under full convergence. A matching upper
bound for one test at its baseline would decide the conjecture.
