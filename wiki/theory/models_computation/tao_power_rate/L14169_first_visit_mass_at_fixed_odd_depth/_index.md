---
name: theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth
desc: |
  At a fixed unit target the reciprocal weights of odd first
  visitors recover the correction measure on intervals and its
  closed support, even on a cycle. Convergence on intervals is
  uniform over unit targets exactly when no orbit escapes.
tags: []
sources: []
id: L14169
statement: |
  Use T(2x)=x and T(2x+1)=3x+2 on positive integers. Let U be
  the positive integers prime to six. For y in U let t_y(x)
  be the first t>=0 with T^t x=y and J_t(x) the number of odd
  T^i x for 0<=i<t. For finite t=t_y(x) put
  D_x^(y)=x 3^(J_t(x))/(2^t y). Let mu_y be the weak limit
  from L14158 of the sum of unit atoms at D_x^(y) over x<=X
  visiting y, divided by X, as real X tends to infinity.
  For every positive odd x set Sx equal to the odd
  part of 3x+1 and tau_y(x) equal to the first n>=0 with S^n x=y.
  Both first times are infinity on a miss. Put Q_n(x) equal to
  the product of 1+1/(3 S^i x) over 0<=i<n, with Q_0=1. For
  integer n>=0 let eta_(n,y) be the sum of delta_(1/Q_n(x))/x
  over all positive odd x with tau_y(x)=n, including multiples
  of three, without a size cutoff. Put kappa=ln(4/3)/2. These
  measures are finite with nonempty compact supports. For every
  fixed y in U, including periodic y, as n tends to infinity,
  e_n(y)=sup_J |eta_(n,y)(J)-kappa mu_y(J)| tends to zero and
  supp eta_(n,y) tends to supp mu_y in Hausdorff distance. J
  ranges over all real intervals with either endpoint convention,
  including singletons and the whole line. The supremum of e_n(y)
  over y in U tends to zero if and only if every positive
  T-orbit is bounded. [map: shortcut T and odd return S]
status: proved
tier: 0
depends_on: [L14158]
created: 2026-12-22T05:54:43Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_proof|_proof]]: Sum the strict arrival rows over durations at one odd count.
Cut first visits at a minimum before cycle entry. The reciprocal
tail controls large targets in the absence of escape. An escaping
start gives a persistent atom at a moving target.

***

**Reciprocal weights at one odd depth recover the distribution
of first-visit corrections and its support.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers. Write
$U=\{y\ge1:\gcd(y,6)=1\}$. Fix $y\in U$. Let $t_y(x)$ be the
first $t\ge0$ with $T^tx=y$ and let $J_t(x)$ count the odd
sites $T^ix$ for $0\le i<t$. At a finite first visit put
$D_x^{(y)}=x3^{J_t(x)}/(2^ty)$ with $t=t_y(x)$. Use the finite
measure of
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
defined by weak convergence over all positive starts,
$$
 \frac1X\sum_{\substack{1\le x\le X\\t_y(x)<\infty}}
     \delta_{D_x^{(y)}}\ \Longrightarrow\ \mu_y
     \qquad(X\to\infty).
$$
Here $X$ is real and $\delta_u$ is a unit atom at $u$.

On positive odd integers let $Sx$ be the odd part of $3x+1$.
Write $\tau_y(x)$ for the first $n\ge0$ with $S^nx=y$.
Either first time is infinite on a miss. For integers $n\ge0$
put
$$
 Q_n(x)=\prod_{i=0}^{n-1}\left(1+\frac1{3S^ix}\right),\qquad
 \eta_{n,y}=\sum_{\substack{x\ge1\ {\rm odd}\\\tau_y(x)=n}}
      \frac1x\,\delta_{1/Q_n(x)},\qquad
 \kappa=\tfrac12\ln(4/3).
$$
Take $Q_0=1$. The sum includes odd multiples of three and has
no size cutoff. Every $\eta_{n,y}$ is finite. Write
$A_{n,y}=\operatorname{supp}\eta_{n,y}$ and
$K'_y=\operatorname{supp}\mu_y$. Both are nonempty compact sets.

Let $\mathcal I$ consist of all real intervals with either
choice at each endpoint, including singletons, unbounded
intervals and the whole line. For every fixed $y\in U$, even
on a cycle, as $n\to\infty$,
$$
 \begin{aligned}
 e_n(y)&=\sup_{J\in\mathcal I}
       |\eta_{n,y}(J)-\kappa\mu_y(J)|\longrightarrow0,\\
 d_H(A_{n,y},K'_y)&\longrightarrow0 .
 \end{aligned}
$$
Here $d_H(A,B)$ is the larger of
$\sup_{u\in A}\inf_{v\in B}|u-v|$ and
$\sup_{v\in B}\inf_{u\in A}|v-u|$. Moreover,
$$
 \lim_{n\to\infty}\sup_{y\in U}e_n(y)=0
 \quad\Longleftrightarrow\quad
 \text{every positive }T\text{-orbit is bounded}.
$$

## What it says

Taking the whole line gives total mass tending to
$\kappa d(y)$, where $d(y)$ is the natural density of starts
visiting $y$. The least point of the support tends to
$\min K'_y>0$ even at $y=1$. Each further return from $1$ to
itself would multiply the mark by $3/4$. The first-visit rule
excludes these returns.

## What it does not give

Only the interval limit carries a criterion for uniformity
over targets. The Hausdorff limit is stated at each fixed
target. The measures at finite depth are atomic and the limit
is atomless of positive mass, so convergence in total variation
fails. Absence of escape allows additional cycles. The Collatz
conjecture remains open.

## What was on file and what is new

Among the ledger entries for first visits at fixed odd count,
L13784 gives the mass by duration at one. Projecting L13863 (1) onto
the correction gives the weak limit at one. Section 2 of the
proof of L14003 treats the scalar mass at nonperiodic odd
targets. Here the interval and support limits hold at every
unit, and the interval error detects escape when the target
may vary.

## Standing

Proved, tier 0. This is `theorem_o_inverse_mass` (1) in
`paper/parts/front_matter/introduction.tex`. The corresponding
proposition is `Collatz.Paper.Mass.FirstVisits`. It records
the statement only. The [proof](_proof.md) derives both limits
and the equivalence. The paper treats them in
`paper/parts/p04_backward_tree/odd_first_visits.tex`,
`mass_first_visit`, `odd_depth_support` and `mass_uniformity`.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the atomless limiting measure and identifies its support
using unit starts. The paper's strict arrival estimates give the
reciprocal weights at each odd count. Its bound on the sum of
reciprocals of large cut sites controls the error uniformly in
the target. One escaping start supplies the converse.

## How to verify

Check the factor of two from initial halvings, including depth
zero. On a cycle separate the starts on the cycle before cutting
the other paths. Check both directions of the Hausdorff limit,
especially the marks from multiples of three. For uniformity
check that the discarded mass bound is independent of the target
and test a moving singleton along an escaping orbit.

## Roadmap

The two fixed-target limits and the equivalence are proved.
