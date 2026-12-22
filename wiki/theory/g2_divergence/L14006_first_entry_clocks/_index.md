---
name: theory/g2_divergence/L14006_first_entry_clocks
desc: |
  First visits counted by two clocks agree up to a
  summable error after a shift depending on the site.
  Without the shift, normalized finite sums converge
  to a constant times the escape density.
tags: []
sources: []
id: L14006
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. Fix
  coprime integers p>=0, q>=1, the costs of an odd and
  even departure respectively. Put b=(p-q)/log2(3),
  a=q+b, r=(p+q)/2 and c=ln(4/3)/2. Let the count of A
  through V be at most C V^(1-d) for V>=1 with fixed
  C>=1, 0<d<=1. At each y in A, F_n(y) and B_k(y)
  sum 1/x over starts first visiting A at y at step n
  and at cost k respectively. Include step zero and use
  zero at negative indices. Both arrays have bounded
  total variation summed over time and sites. The sum
  over n>=0 and y in A of |r B_floor(an+b log2 y)(y)
  - F_n(y)| is O(1). All bounds are uniform in A.
  For A={y}, omitting b log2 y gives absolute sum
  c lambda_y |b| log2(y)/a + O(1) uniformly in y, where
  lambda_y is the density of starts ever visiting y.
  For X=2^m, A=[X,2X) intersect T^m([1,X]), p=0,q=1,
  the unshifted sum through n=X divided by log_(3/2) X
  tends to c times the density of escape. So does
  (sum of B_k(y)/(2a) through k=floor(aX) minus sum of
  F_n(y) through n=X, both over A) divided by log_(3/2) X.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L13817, L14003]
created: 2026-12-16T16:31:24Z
updated: 2026-12-16T16:34:34Z
---

# theory/g2_divergence/L14006_first_entry_clocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14006_first_entry_clocks/_proof|_proof]]: Compare first visits on two counters by subtracting
the next return. A change in the cost of each path
gives a shift determined by its terminal site.

[[theory/g2_divergence/L14006_first_entry_clocks/evidence/_index|evidence/]]: Compare first visits and signed sums over strict
prefixes by exact integer and rational arithmetic.

***

**Counting even departures instead of all steps shifts
the first-visit profile by an amount proportional to the
logarithm of the target.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and
binary logarithms. Put $\theta=\log 3$, $c=\ln(4/3)/2$.
Fix coprime integers $p\ge0$, $q\ge1$. An odd departure
costs $p$ and an even departure costs $q$. Write
$$
 b=(p-q)/\theta,\qquad a=q+b>0,\qquad r=(p+q)/2 .
$$
Fix $C\ge1$, $0<d\le1$. Let $A$ be any set of positive
integers with at most $CV^{1-d}$ members through each $V\ge1$.
For $y\in A$ sum $1/x$ over starts $x$ first visiting $A$
at $y$. Write $F_n(y)$ for the sum at shortcut date $n$
and $B_k(y)$ for the sum at cost $k$. The latter counts
every first visit of that cost, whatever its date. Include
date zero, omit misses and use zero at negative indices.

Each array has bounded total variation. For example
$\sum_{n\ge0}\sum_{y\in A}|F_n(y)-F_{n-1}(y)|\ll1$.
Moreover
$$
   \sum_{n\ge0}\sum_{y\in A}
       |rB_{\lfloor an+b\log y\rfloor}(y)-F_n(y)|\ll1 .       \tag{1}
$$
Constants may depend on $p,q,C,d$ only. The set is fixed
through the entire sum. It need not be closed under $T$.

For $A=\{y\}$ let $\lambda_y$ be the natural density of starts
ever visiting $y$. Uniformly in $y$,
$$
   \sum_{n\ge0}|rB_{\lfloor an\rfloor}(y)-F_n(y)|
     = c\lambda_y\,\frac{|b|}a\log y+O_{p,q}(1).               \tag{2}
$$
In particular take $p=0,q=1$, $a=1-1/\theta$. For first
visits to one, the sum over $n\ge2$ of
$$
 \left|\frac12 B_{\lfloor an\rfloor}(1)-
                 \sum_{T^{n-2}x=4}\frac1x\right|
$$
is finite. Indeed a first visit at such a date ends with
$4,2,1$, and a visit to four cannot follow a visit to one.

## Finite sums for escape

Keep $p=0,q=1$. Take $X=2^m$ for positive integers $m$,
$D_X=\log_{3/2}X$ and
$$
       A_X=[X,2X)\cap T^m(\{1,\ldots,X\}) .
$$
Use $A=A_X$ throughout the two expressions
$$
 \begin{aligned}
 J_X&=\sum_{n=0}^{X}\sum_{y\in A_X}
        |B_{\lfloor an\rfloor}(y)/2-F_n(y)|,\\
 S_X&=\frac1{2a}\sum_{k=0}^{\lfloor aX\rfloor}
             \sum_{y\in A_X}B_k(y)
       -\sum_{n=0}^{X}\sum_{y\in A_X}F_n(y).
 \end{aligned}
$$
If $\delta_e$ is the natural density of starts escaping to
infinity then
$$
       J_X/D_X\longrightarrow c\delta_e,\qquad
       S_X/D_X\longrightarrow c\delta_e .                     \tag{3}
$$

## What it does not give

A bound $o(\log X)$ for either numerator along a subsequence
would rule out escape. The shifted comparison (1) does not
give that bound. No single finite evaluation decides
escape by this argument. Neither limit detects extra cycles.

## Comparison and standing

[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]]
keeps date and odd count at each first visit. Here separate
sums over the two counters admit a comparison with finite
total absolute error. Formula (2) measures the cost of
dropping the shift. The proof of (3) uses the elementary
deadline $X$.

Author-recorded at tier 0.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the law of the first tilted minimum and invariant densities.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
identifies the strict arrival constants.
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
identifies the limiting first-site mass using a clock on
starting intervals.
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_index|L14003]]
supplies the estimate for signed errors at fixed odd count
and duration in Section 1 of its proof.

## How to verify

Check the series at zero odd cost, the subtraction of the
first return after a cut expires, and the endpoint shift in
(1). In (3) compare the two clocks at the same set of sites.
Run the [[theory/g2_divergence/L14006_first_entry_clocks/evidence/_index|finite checks]].

## Roadmap

- [ ] Bound $S_X$ from above by $o(\log X)$ on an unbounded
  sequence of dyadic heights.
