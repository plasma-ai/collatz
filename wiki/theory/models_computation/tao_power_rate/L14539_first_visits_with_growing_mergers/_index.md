---
name: theory/models_computation/tao_power_rate/L14539_first_visits_with_growing_mergers
desc: |
  With at most M sites having two parents in a forward closed
  set, first-entry variation on two clocks costs O(M^(1-p))
  below power one and O(1+log M) at one. Visitor density
  thresholds attain both orders. Separate first visits admit
  a related bound with individual deadlines.
tags: []
sources: []
id: L14539
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers and binary logs.
  Let G be forward closed with at most M sites having two parents
  in G, M>=1. Put s=0.906311 and s<=p<=1. At first entry to G
  from positive x, including time zero, record site y and minimum
  w through entry inclusive. Sum 1/x by y,w at date n in F and
  at cost n in C. Omit misses, use zero at negative indices.
  Costs per odd and even departure are fixed coprime integers
  P>=0,Q>=1. Put b=(P-Q)/log 3, a=Q+b, r=(P+Q)/2,
  k=floor(an+b log(y/w)), Delta f(n)=f(n)-f(n-1).
  Let V(D) sum |Delta F(n)|^p+|Delta C(n)|^p+|r C(k)-F(n)|^p
  over y in G, w>=D and n>=0.
  Put H(M)=M^(1-p) for p<1 and 1+log M at p=1.
  Then V(1)=O(H(M)), also O(M^(1-s)) with weight w^(p-s).
  For some fixed s0<s and each 0<epsilon<s, D>=M,
  V(D)=O(D^(s0-p)+M D^(-p)(D/M)^epsilon). For first entry
  to any subset of G these bounds hold for the first two terms.
  For G the sites with visitor density above t, V(1) is
  comparable to H(1/t) as t decreases to zero.
  Separately take odd starts and individual odd targets in G
  with deadlines in odd departures, possibly infinite. Assume
  each odd start qualifies at most R times, once per target.
  For each target y and minimum w let A_(y,w) be the supremum
  of the reciprocal sum for qualifying first visits with odd
  and even counts in a set of expected occupation at most one
  from every nonnegative count pair for the walk adding
  independent (1,g-1) with Pr(g=j)=2^(-j), j>=1, including
  time zero. Then sum w^(p-s) A_(y,w)^p=O(R M^(1-s)).
  Also #(G intersect [1,X])=O(X^s+M(1+max(0,log(X/M)))) for X>=1.
  Constants may depend on p,P,Q and epsilon where used. The
  exponent uses the finite-place rational Subspace Theorem
  and three vector checks of L14098. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14098, L14132, L14411, L14423, L14519]
created: 2026-12-24T06:23:55Z
updated: 2026-12-24T07:24:58Z
---

# theory/models_computation/tao_power_rate/L14539_first_visits_with_growing_mergers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14539_first_visits_with_growing_mergers/_proof|_proof]]: Choose a common image date using the height divided by
the merger budget. Count cuts with a weight for the first
failure of the tilt. Apply the signed strict arrival formulas
for the two clocks and test individual arrivals by the walk.

***

**The number of sites where paths merge controls first-entry
variation even when the set contains infinitely many paths.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and
$\log=\log_2$. Suppose $TG\subseteq G$ and at most $M$ sites
have two distinct parents in $G$, where $M\ge1$. Write
$s=0.906311$. For $X\ge1$,
$$
 \#(G\cap[1,X])\ll X^s+M(1+\max(0,\log(X/M))).                \tag{1}
$$

For each positive start $x$ hitting $G$, take the first
date $t\ge0$ with $T^t x\in G$. Mark the site $y=T^t x$ and
the minimum $w=\min_{0\le i\le t}T^i x$. An odd departure
costs $P$ and an even one $Q$, for fixed coprime integers
$P\ge0,Q\ge1$. Sum $1/x$ for each mark at date $n$ in
$F_{y,w}(n)$ and at total cost $n$ in $C_{y,w}(n)$. Omit
misses and extend by zero to negative indices. Write
$$
 \begin{aligned}
 b&=(P-Q)/\log 3,\qquad a=Q+b,\qquad r=(P+Q)/2,\\
 k&=\lfloor an+b\log(y/w)\rfloor,\qquad
 \Delta f(n)=f(n)-f(n-1).
 \end{aligned}
$$
For $s\le p\le1$ put
$$
 \begin{aligned}
 U_{y,w}(n)&=|\Delta F_{y,w}(n)|^p+|\Delta C_{y,w}(n)|^p\\
           &\quad+|rC_{y,w}(k)-F_{y,w}(n)|^p,\\
 V(D)&=\sum_{\substack{y\in G,\ w\ge D\\n\ge0}}U_{y,w}(n).
 \end{aligned}
$$
Let $H(M)=M^{1-p}$ for $p<1$ and $H(M)=1+\log M$ for $p=1$.
Then
$$
 V(1)\ll H(M),\qquad
 \sum_{y\in G,\ w\ge1,\ n\ge0} w^{p-s}U_{y,w}(n)\ll M^{1-s}. \tag{2}
$$
There is an absolute $s_0<s$ such that for $0<\varepsilon<s$
and $D\ge M$,
$$
 V(D)\ll_\varepsilon D^{s_0-p}+M D^{-p}(D/M)^\varepsilon.     \tag{3}
$$
For first entry to any subset $Y\subseteq G$ use $y\in Y$
and omit the last term of $U$ in (2) and (3). The constants
in these estimates may depend on $p,P,Q$.

Let $\lambda_y$ be the natural density of positive starts ever
visiting $y$, allowing time zero. For $G=\{y:\lambda_y>t\}$
and all sufficiently small $t>0$,
$$
                         V(1)\asymp_{p,P,Q}H(1/t).            \tag{4}
$$

**Separate deadlines.** Take odd targets $Y\subseteq G$.
Each odd start $x$ qualifies at $y\in Y$ if it visits $y$
and its first visit uses at most $h_y$ odd departures, where
$h_y$ is a nonnegative integer or infinity. Allow time zero.
Suppose each odd start qualifies for at most $R$ targets.

On the nonnegative count pairs run a walk adding independent
increments $(1,g-1)$ with $\Pr(g=j)=2^{-j}$ for $j\ge1$.
For each $(y,w)$ sum $1/x$ over qualifying odd starts with
minimum $w$ through this visit whose odd and even departure
counts lie in $A$. Let $A_{y,w}$ be the supremum of this sum
over sets $A$ with expected number of visits at most one from
every starting count pair, including the initial visit. Then
$$
               \sum_{y\in Y,\ w\ge1} w^{p-s}A_{y,w}^p
                     \ll_p R M^{1-s}.                         \tag{5}
$$
The numerical exponent uses the finite-place rational Subspace
Theorem and the three integer vector checks of L14098.

## What it says

One can start with all cycles and one forward ray per escaping
component. Adding $M$ paths creates at most $M$ mergers since
each path contributes at most one at its first intersection
with the previous set or itself. Equation (4) shows that the
dependence on the merger budget in (2) is sharp.

## What it does not give

Small sites already supply the lower bound in (4) at date zero.
This does not control the signed threshold count in L14411.

## What was on file and what is new

L14423 controls both clocks with a fixed subexponential bound in the duration on the number
of targets reaching any one site at each duration. L14519
uses such a bound for individual deadlines. Substitution of
$1+jM$ at duration $j$ leaves the dependence on $M$ unspecified.
For disjoint lists of odd sites see
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, proof §4]].
We follow the occupation argument of
[[theory/models_computation/tao_power_rate/L14527_longest_delay_on_first_arrivals/_proof|L14527, proof §4]],
charging mergers once per step. Here we choose the observation
time according to $X/M$. The [proof](_proof.md) gives the argument in full.
Weighting the cuts by the duration before a tilted height first
falls controls both clocks with the exact minimum as $M$ grows.

**The search behind "new".** The comparison covers the corpus
claims on first visits by minimum, separate deadlines, walk
occupation and threshold counts, and the paper's chapters on
arrival profiles and odd first visits. It makes no claim about
the external literature.

## Standing

Author-recorded at tier 0. The argument comes from work on
first visits to unions of paths. A separate reader checked the
cut count and the clock displacement in the underlying argument.
The card author derived the estimates in the [proof](_proof.md).
No higher verification tier is claimed.

**Dependency roles.**
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
gives the common image exponent.
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof|L14423 §§2 to 4]]
supplies strict arrivals, subtraction and displacement.
[[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_proof|L14411]]
bounds mergers at a density threshold.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives the lower density for sites prime to three.
[[theory/models_computation/tao_power_rate/L14519_first_visits_with_separate_deadlines/_proof|L14519 §§1 and 3]]
bounds strict arrivals tested by walk occupation.
All five inputs are used at tier 0.

## How to verify

Check the image loss at a fixed cut date before summing over
dates. For the negative term recompute the minimum and use
forward closure to locate the next visit. In (5) count eligible
targets for each cut before summing the power bounds.

## Roadmap

The absolute bounds leave open whether the signed average in
L14411 (2) falls below one along a sequence of thresholds.
