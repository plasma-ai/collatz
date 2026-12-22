---
name: theory/models_computation/tao_power_rate/L14167_limits_of_minimum_inverse_corrections
desc: |
  At a fixed unit target the minimum reciprocal correction
  tends to the left endpoint of the first-visit law off cycles
  and to zero on cycles. The two extreme ratios over targets
  above one distinguish escape from an additional cycle.
tags: []
sources: []
id: L14167
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers, Sx the odd
  part of 3x+1 for odd x, and U the positive integers prime
  to six. For x in U and integers n>=0 set
  Q_n(x)=prod_(0<=i<n)(1+1/(3 S^i x)). For y in U let
  a_n(y)=1/max_{x in U, S^n x=y} Q_n(x), allowing repeats.
  For each positive x visiting y let t be its first visit
  time, possibly zero, and j the number of odd departures
  before t. Let m(y)>0 be the least point of the support of
  the weak limit as real X tends to infinity of the sum over
  all such x<=X of point masses at x 3^j/(2^t y), divided by X.
  Then a_n(y) decreases strictly to m(y) for nonperiodic y
  and to zero for periodic y. Components consist of starts
  whose T-orbits meet, possibly at different times. For each
  component C without a cycle put
  b_C=inf_{x in C intersect U} lim_{k->infinity} 1/Q_k(x).
  Over y in U with y>1 take the supremum and infimum of
  a_n(y)/m(y) at each n. As n tends to infinity the supremum
  tends to sup({1} union {1/b_C: C without a cycle}).
  The infimum tends to zero if there is a T-cycle other
  than 1,2 and to one otherwise. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14158, L14166]
created: 2026-12-22T05:54:09Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14167_limits_of_minimum_inverse_corrections

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14167_limits_of_minimum_inverse_corrections/_proof|_proof]]: Along an escaping orbit the sets of unit visitors increase
to all units in the component. For nonescaping targets
exclude the finite forward images of small nonescaping starts.

***

**The minimum correction tends to the first-visit endpoint
exactly when the target lies off cycles. Taking the extremes
over targets first separates escape from extra cycles.**

## Statement

Take $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
For odd $x$ let $Sx$ be the odd part of $3x+1$. Write $U$
for the positive integers prime to six. For $x,y\in U$ and
integers $n\ge0$ put
$$
 Q_n(x)=\prod_{i=0}^{n-1}\left(1+\frac1{3S^ix}\right),\qquad
 M_n^*(y)=\max_{\substack{x\in U\\ S^nx=y}}Q_n(x),\qquad
 a_n(y)=\frac1{M_n^*(y)} .
$$
An earlier visit to $y$ is allowed. In particular $a_0(y)=1$.

Let $P(y)$ consist of all positive integers reaching $y$.
For $x\in P(y)$ let $t$ be the first time $T^tx=y$, including
time zero, and $j$ the number of odd sites $T^ix$ for $0\le i<t$.
With $\delta_u$ a point mass, define
$$
 D_x^{(y)}=\frac{x3^j}{2^t y},\qquad
 \mu_y=\lim_{X\to\infty}\frac1X
      \sum_{\substack{x\le X\\x\in P(y)}}\delta_{D_x^{(y)}},
 \qquad m(y)=\min\operatorname{supp}\mu_y>0 ,
$$
where the limit is weak through real $X$. Then $a_n(y)$
decreases strictly and
$$
 \lim_{n\to\infty}a_n(y)=
 \begin{cases}
 m(y)&\text{if }y\text{ is nonperiodic},\\
 0&\text{if }y\text{ is periodic}.
 \end{cases}
$$

Two starts belong to the same component if their $T$-orbits
meet, possibly at different times. For each escaping component
$C$, meaning one without a cycle, put
$$
 b_C=\inf_{x\in C\cap U}\lim_{k\to\infty} Q_k(x)^{-1}.
$$
The extremes over targets above one satisfy
$$
 \begin{aligned}
 \lim_{n\to\infty}\sup_{\substack{y\in U\\y>1}}\frac{a_n(y)}{m(y)}
   &=\sup\bigl(\{1\}\cup\{1/b_C:C\text{ escaping}\}\bigr),\\
 \lim_{n\to\infty}\inf_{\substack{y\in U\\y>1}}\frac{a_n(y)}{m(y)}
   &=\begin{cases}
     0&\text{if there is a }T\text{-cycle besides }1,2,\\
     1&\text{otherwise}.
     \end{cases}
 \end{aligned}
$$

## What it says

Even if $y$ eventually enters a cycle, $a_n(y)\to m(y)$
unless $y$ itself lies on that cycle. The supremum tends to
a value above one exactly when an orbit escapes. The infimum
detects an additional cycle even if some orbits escape.

## What it does not give

The fixed-target limits alone give no uniform rate in $y$.
The existence of an escaping orbit or a second cycle remains open.

## What was on file and what is new

The ledger's L13863 gives the first-visit product law at one.
L13827 identifies a factor for each escaping component in a
product of meeting ratios. Here that factor measures the
discrepancy from the first-visit endpoint as the target varies.

## Standing

Proved, tier 0. This is clause (2) of `theorem_n_inverse_duration`
in `paper/parts/front_matter/introduction.tex`. The corresponding
statement definition is `Collatz.Paper.Duration.EndpointLimits`.
The [proof](_proof.md) derives the fixed-target and extreme
limits of `endpoint_fixed` and `endpoint_test` in
`paper/parts/p04_backward_tree/profile_endpoints.tex`.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the weak limit and its support from unit visitors.
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
gives attainment of the maximum at each depth. The proof uses
only that part of the ordering result. The paper's reciprocal
bound on distinct sites controls the first visits to large
nonescaping targets and the infinite products on escape.

## How to verify

Check where the first-hit restriction can be dropped. On an
escaping orbit take the infimum over visitors to each successive
target. In the extreme ratios hold the depth fixed while the
target moves. For the lower limit check the unit predecessors
of one as well as the odd sites of any other cycle.

## Roadmap

The fixed-target limits and both extreme ratio limits are proved.
