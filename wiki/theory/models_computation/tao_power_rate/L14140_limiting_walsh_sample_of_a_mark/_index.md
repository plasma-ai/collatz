---
name: theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark
desc: |
  Sample a nonconstant Walsh character by its share of the
  variance of a mark. Its rescaled digit positions converge in
  law to a union of intervals determined by Brownian zeros.
  The limit has a geometric number of connected components.
tags: []
sources: []
id: L14140
statement: |
  Assume the finite-place rational Subspace Theorem. On positive
  integers use T(2x)=x, T(2x+1)=3x+2. Let f be any fixed bounded
  real mark with f(Tx)=f(x) outside a finite set, extended by
  zero at nonpositive integers. Write d(f) for the limiting mean
  over uniform integers 1 through X as X tends to infinity and
  assume V=d(f^2)-d(f)^2>0. Put gamma=1-(log_2 3)/2. For x
  uniform on the integers in [0,2^n), number its bits b_i(x)
  from 0 at the low end. For every sufficiently large n sample
  a nonempty subset A of {0,...,n-1}, giving each such D mass
  |E[f(x)(-1)^(sum_{i in D} b_i(x))]|^2 / Var(f(x)).
  As n tends to infinity the set {i/n : i in A} converges in
  law for Hausdorff distance on nonempty compact subsets of
  [0,1] to the union of [1-s,min(1,(1-s)/gamma)] over the zeros
  s in [0,1] of standard Brownian motion from zero. This union
  has exactly j connected components with probability
  sqrt(1-gamma) (1-sqrt(1-gamma))^(j-1) for every integer j>=1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14136]
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark/_proof|_proof]]: Determine all finite block patterns by inclusion and exclusion.
Approximate the sets by midpoints. Count gaps by Brownian
excursions and restart at the first qualifying end.

***

**For every mark of positive natural variance the Walsh sample
has the same limiting law after scaling the digit positions.**

## Statement

Assume the finite-place rational Subspace Theorem. Use
$T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Fix a bounded
real mark $f$ with $f(Tx)=f(x)$ off a finite set, extended by
zero on nonpositive integers. Put
$$
 d(f)=\lim_{X\to\infty}\frac1X\sum_{1\le x\le X}f(x),\qquad
 V=d(f^2)-d(f)^2>0,\qquad \gamma=1-\tfrac12\log_2 3 .
$$
Take $x$ uniform on the integers in $[0,2^n)$, with binary
digits $b_i(x)$ numbered from zero at the low end. For each
sufficiently large integer $n$ choose a random nonempty set $A$
by giving each $\varnothing\ne D\subseteq\{0,\ldots,n-1\}$ its
share of the variance,
$$
 \widehat f_n(D)=\mathbb E\!\left[f(x)(-1)^{\sum_{i\in D} b_i(x)}\right],
 \qquad
 \Pr(A=D)=\frac{|\widehat f_n(D)|^2}{\operatorname{Var}f(x)} .
$$
For standard Brownian motion $W$ from zero, as $n\to\infty$,
$$
 K_n=\{i/n:i\in A\}\ \Longrightarrow\
 K=\bigcup_{\substack{0\le s\le1\\W_s=0}}
     [1-s,\min(1,(1-s)/\gamma)] .
$$
This is convergence in law for the Hausdorff metric on nonempty
compact subsets of $[0,1]$. If $M$ counts the connected components
of $K$, then for every integer $j\ge1$
$$
 \Pr(M=j)=p(1-p)^{j-1},\qquad p=\sqrt{1-\gamma}.
$$

## What it says

Each Brownian zero contributes an interval in the original
digit coordinates. Two such intervals can overlap. A gap between
components corresponds to an excursion long enough to separate
the intervals on its two sides.

## What it does not give

The geometric law concerns $K$. Hausdorff convergence allows
arbitrarily small gaps in $K_n$ and gives no such conclusion for
the number of its components. The hypothesis $V>0$ is needed
when normalizing the avoidance probabilities.

## What was on file and what is new

The block variances in L14136 give the mass on characters
confined to a terminal block of high digits. The full erasure
law also gives joint hit probabilities for any fixed grid.
Here those probabilities identify a random compact set.

## Standing

Proved, tier 0. This is clause (5) of
`theorem_d_mark_at_related_starts` in
`paper/parts/front_matter/introduction.tex`. The proof derives
the compact-set limit and the component probabilities from
avoidance and the excursion calculation in
`paper/parts/p02_two_starts/spectral_sample.tex`.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]]
gives the limiting covariance after refreshing any fixed finite
union of digit intervals. Its use of the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem]]
is over $\mathbb Q$ at $\infty,2,3$ with fixed forms and dimension.
The library checked the statement against the journal images.
The component calculation uses Brownian reflection, scaling and
the strong Markov property, all proved in the paper.

## How to verify

In [_proof.md](_proof.md) check both floors in the block
partition and the treatment of grid boundary points. Integrate
the intensity over excursions that leave a gap, then restart
at the first such end to recover the geometric parameter.

## Roadmap

The Hausdorff limit and the component law of the limit are proved.
