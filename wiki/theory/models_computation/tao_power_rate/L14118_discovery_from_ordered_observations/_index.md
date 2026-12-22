---
name: theory/models_computation/tao_power_rate/L14118_discovery_from_ordered_observations
desc: |
  Six symbols per position of the reflected walk recover
  its common high sites up to vanishing mean fractional
  error. At fixed depth even the full tree records leave
  a positive error at each fixed positive time scale.
tags: []
sources: []
id: L14118
statement: |
  Retain each shortcut arrow x to T(x) inside [1,2J]
  as an undirected edge of conductance 1/(8x), with
  vertex mass 1/x and holds. Start at stationarity.
  Write H for the harmonic sum through 2J, N=log_2 J.
  At each position x the depth k record is the list
  of unordered inverse path trees of depth k at x
  through T^k x, unlabeled, with no identifications,
  using the full positive map. Keep time order.
  With k=ceil(8000 ln N) a six-symbol function of this
  record has bounded mean inspection depth. From the
  symbols at m positions one can certify a subset of
  the visited sites in [J,2J) with expected omission
  O((m/H) N^(-3)+N^10). For any fixed A>0, 6<=m<=AJH
  and k=o(N), every estimate from the full records
  of the set visited there in both adjacent blocks of
  m positions has expected symmetric difference at least
  c_A J (m/(JH))^2 3^(-k), for some c_A>0. This also
  bounds the mean shortfall of any estimate of its
  size that never overestimates. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13814, L14115, L14116]
created: 2026-12-19T13:20:27Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14118_discovery_from_ordered_observations

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14118_discovery_from_ordered_observations/_proof|_proof]]: Reverse the walk at a cut to bound the missed visits.
Exchange two parents with identical records to force errors.

***

**Time order lets a small alphabet identify individual
vertices.** At fixed depth even the full observations
can hide an excursion to a high leaf.

## Experiment

Use $T(2y)=y$ and $T(2y+1)=3y+2$ on positive integers.
For an integer $J\ge 2$ keep each arrow $x\to Tx$ with
both ends in $[1,2J]$ as an undirected edge of conductance
$1/(8x)$, counting parallel edges separately. The walk
at $x$ takes each incident edge with probability $x$
times its conductance and otherwise holds. Write $K$ for
its matrix. Start at $\pi_x=1/(Hx)$ on the whole box,
where $H=\sum_{i=1}^{2J}1/i$. Put $N=\log_2 J$.

Observe one record at each date, including holds.
At $x$ take the ordered list of the trees of all inverse
paths of length at most $k$ ending respectively at
$x,Tx,\ldots,T^k x$. These use the full positive map
even at the boundary. Roots are empty paths. Children
are unordered, labels erased and no vertices identified,
even for paths leading to the same integer. Give no
other information about the walk. The observer knows
$J$ and the order of the observations.

Write $S_1,S_2$ for the sets of distinct integers in
$[J,2J)$ visited at dates $[0,m)$ and $[m,2m)$.
Put $S=S_1\cap S_2$ and $u=m/(JH)$.

## Recovery

At $k=\lceil8000\ln N\rceil$ a deterministic function
of one record takes at most six values and can be evaluated
by inspecting records of increasing depth up to $k$,
with bounded expected largest depth at stationarity.
This does not bound the number of nodes inspected.

From the resulting symbols in block $i$ alone a
deterministic rule reports $\widehat S_i\subseteq S_i$
on every path, with
$$
 \mathbb E|S_i\setminus\widehat S_i|
       \ll (m/H)N^{-3}+N^{10}.
$$
In particular the expected size of $S$ differs from that
of $\widehat S_1\cap\widehat S_2$ by $o(Ju^2)$ for
$m=\lfloor JH/a\rfloor$ at every fixed $a>0$. This
transfers limits with $J$ tending to infinity before
$a$. It does not give the upper bound at the power
deadline in [[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]].

## Obstruction

For fixed $A>0$, $6\le m\le AJH$ and $0\le k=o(N)$
every estimator $S'$ from both blocks of full records
satisfies, for some $c_A>0$,
$$
             \mathbb E|S\mathbin{\triangle} S'|
                 \ge c_A Ju^2 3^{-k}.
$$
The same lower bound holds for $\mathbb E(|S|-Z)$
if $Z$ estimates the size from these records and never
exceeds $|S|$. Randomization is allowed. At fixed depth
the lower bound persists after normalization by $Ju^2$.

## Roadmap

The argument gives no such obstruction for estimates
of the size with errors of either sign.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14116_threshold_for_unlabeled_inverse_records/_index|L14116 §5]]
recovers departure bits from the tree tests.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1),(2)]]
supplies strict arrivals at one in prescribed classes
and their reciprocal mass.
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115 §§1,3,4]]
controls the remaining route and the reflected walk.
Only the unconditional edge estimate (7) is used from §4.
