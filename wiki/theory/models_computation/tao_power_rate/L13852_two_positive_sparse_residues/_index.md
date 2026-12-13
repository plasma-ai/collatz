---
name: theory/models_computation/tao_power_rate/L13852_two_positive_sparse_residues
desc: |
  The frequency of two consecutive sparse positive
  residues at linear trit precision detects a visit
  to one. A bound on the sum of precisions controls
  this frequency at a fixed start.
  Forcing any of the required frequencies is open.
tags: []
sources: []
id: L13852
statement: |
  Let z be fixed positive odd, x_i=S^i z for odd returns,
  A_i total shortcuts in i returns, P_i=2^A_i x_i-3^i z.
  Write theta=log_2 3, q=theta-1, tau=q/(theta+q).
  Assume the finite-place rational Subspace Theorem.
  Let p_i=max({0} union {v_3(x_i-y) for y in
  {1,5,1/2,5/2} different from x_i}). Then
  liminf_N max_{1<=i<=N} p_i/N <= tau/4.
  For fixed 0<alpha<1 a horizon N is successful
  if some ceil(alpha N)<=i<N has each of P_i,P_(i+1)
  a sum of at most two positive powers of two modulo
  3^ceil(alpha N) with exponents from 0 through 3N.
  On a miss the upper logarithmic density of successes
  is at most the supremum for 0<u<1 of
  max(0,ln((1-alpha)tau u/(alpha(1-tau u))))/(-ln(1-u)).
  Reaching one is equivalent to eventual success
  for any fixed tau/4<alpha<1, and also equivalent
  to upper logarithmic density at least 1/50 when
  alpha=1/4.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13851]
created: 2026-12-13T20:03:25Z
updated: 2026-12-13T20:18:26Z
---

# theory/models_computation/tao_power_rate/L13852_two_positive_sparse_residues

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13852_two_positive_sparse_residues/_proof|_proof]]: Classify sparse representatives by carrying.
Use positivity backwards and estimate the loss
on repeated displacements. A finite iteration
controls strict records. Merging all intervals
of precision bounds logarithmic density.

***

**A trit match need not be exact at a given horizon.**
To test a fixed positive odd start it suffices to
force matches often enough.

## Statement

Use binary logs except $\ln$. Write $\theta=\log 3$,
$q=\theta-1$, $\tau=q/(\theta+q)$. For a fixed positive
odd integer $z$ put
$$
 x_0=z,\quad g_i=v_2(3x_i+1),\quad
 x_{i+1}=(3x_i+1)/2^{g_i},\quad A_i=\sum_{h<i}g_h,\quad
 P_i=2^{A_i}x_i-3^iz .
$$
Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Set $Y=\{1,5,1/2,5/2\}$. Omitting exact equalities, put
$$
 p_i=\max\big(\{0\}\cup
       \{v_3(x_i-y):y\in Y,\ y\ne x_i\}\big),
 \qquad M_N=\max_{1\le i\le N}p_i .
$$
Then
$$
      \boxed{\liminf_{N\to\infty} M_N/N\le\tau/4.}             \tag{1}
$$

Fix $0<\alpha<1$ and let $t=\lceil\alpha N\rceil$.
Call $N$ successful if at some $t\le i<N$ **each** of
$P_i,P_{i+1}$ is congruent modulo $3^t$ to a sum of one
or two terms $2^a$, $0\le a\le3N$. Eventually this test
at a given $i$ is equivalent to
$$
        x_i\equiv y\pmod{3^t}\quad\text{for some }y\in Y.     \tag{2}
$$
Write $\mathcal H$ for the successful horizons and
$\overline d_{\log}$ for upper logarithmic density,
the upper limit of the reciprocal sum through $X$
divided by $\ln X$. If $z$ misses one then
$$
 \overline d_{\log}\mathcal H
   \le\sup_{0<u<1}
     \frac{\left[\ln\left(
       \frac{(1-\alpha)\tau u}{\alpha(1-\tau u)}
                  \right)\right]_+}{-\ln(1-u)}.               \tag{3}
$$

## What it says

Each of the following is equivalent to reaching one.

- Every sufficiently large horizon succeeds, at any
  one fixed $\tau/4<\alpha<1$, for example $0.0674$.
- At $\alpha=1/4$, the upper logarithmic density of
  successful horizons is at least $1/50$.
- At $\alpha=\tau$, the upper logarithmic density of
  successful horizons is positive.

## What it does not give

The argument bounds the precision of nonzero errors.
No lower bound on the frequency of matches for every
ordinary input follows from that estimate. The first
assertion makes no claim at $\alpha=\tau/4$.

## Comparison

[[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|L13851]]
charges the full precisions at distinct displacements.
Here repeated displacements force long runs with gap
two. Inverting positive labels also bounds the height
through the entire interval of each test. The comparison
covers sparse sums, odd trajectories, trit precision and
first visits in the ledger, theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
The estimates have no effective starting horizon.

## How to verify

Check the sparse classification including negative
exponents after division by the common power of two.
Check positivity through inverse steps and the cost of
repeating a displacement. For (1) use finite record
chains. For (3) take a minimal cover before charging.

## Roadmap

- [x] Bound nonzero precisions and their coverage.
- [ ] Independent adversarial verification for tier 1.
- [ ] Force enough successful horizons at each fixed start.
