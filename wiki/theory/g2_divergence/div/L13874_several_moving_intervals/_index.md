---
name: theory/g2_divergence/div/L13874_several_moving_intervals
desc: |
  A fixed number of moving threefold intervals can cover at
  most a fraction 1 - 1/log_2 3 of a fixed escape in the limit.
  Each interval can have its own growth or decay rate. The proof
  assumes the finite-place rational Subspace Theorem.
tags: []
sources: []
id: L13874
statement: |
  Assume the finite-place rational Subspace Theorem. For the
  positive shortcut T(2x)=x, T(2x+1)=3x+2, fix an orbit x_i=T^i x_0
  tending to infinity and a positive integer k. Put theta=log_2 3
  and let J_i count odd x_j for 0<=j<i. For each positive integer
  N mark at most k disjoint intervals of departures [u,v), with
  integer 0<=u<v<=N. Each must satisfy M lambda^j <= x_(u+j)
  <= 3M lambda^j for every integer 0<=j<=v-u, with real M>0
  and 1/2<=lambda<=3/2 chosen separately on each interval.
  Let C be the number of marked departures. For each maximal
  unmarked gap G=[l,r) before or between marks put
  S_G=max_{l<=i<=r} (theta (J_r-J_i) - (r-i)), over integer i.
  Omit the trailing gap. As N tends to infinity, uniformly over
  the intervals and their parameters, C<=sum_G S_G+o(N) and
  C<=(1-1/theta)N+o(N). If (log_2 x_i)/i tends to g, then
  C<=gN/(1+g)+o(N) with the same uniformity.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T04:18:17Z
updated: 2026-12-15T04:18:17Z
---

# theory/g2_divergence/div/L13874_several_moving_intervals

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L13874_several_moving_intervals/_proof|_proof]]: Choose a short shift on each interval. Apply the product
of the shifts to one sum and bound each gap by its largest
suffix gain. Cut the escaping orbit at a height threshold.

***

**On a fixed escaping orbit, a fixed number of moving threefold
intervals cover at most about $36.91\%$ of the departures in the
limit.** Each interval may grow or shrink at its own constant rate.

## Statement

Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
On positive integers put $T(2x)=x$ and $T(2x+1)=3x+2$. Fix an orbit
$x_i=T^i x_0$ tending to infinity and a positive integer $k$. Let
$\theta=\log_2 3$ and let $J_i$ count odd departures before date $i$.

Among the first $N$ departures mark at most $k$ disjoint integer
intervals $[u,v)$, with $0\le u<v\le N$. Each must admit real numbers
$M>0$ and $1/2\le\lambda\le3/2$ such that
$$
 M\lambda^j\le x_{u+j}\le3M\lambda^j\qquad(0\le j\le v-u).
$$
Let $C$ count marked departures. For each maximal unmarked gap
$G=[l,r)$ before or between marks set
$$
 S_G=\max_{l\le i\le r}\{\theta(J_r-J_i)-(r-i)\}.
$$
Include the empty suffix $i=r$. Omit the trailing gap. Uniformly over
the marks and parameters, as $N\to\infty$,
$$
 C\le\sum_G S_G+o(N),\qquad C\le(1-1/\theta)N+o(N).
$$
If $(\log_2 x_i)/i\to g$, then also $C\le gN/(1+g)+o(N)$ with
the same uniformity.

## What it says

The intervals can be chosen after seeing the path. Their parameters
can differ and can change with $N$. Adjacent intervals both test the
shared endpoint. At zero limiting speed the total marked length is
sublinear. The sharper sum counts only the largest logarithmic gain
of the multiplicative part on a suffix of each preceding gap.

## What it does not give

The argument gives no bound uniform in a growing number of intervals,
no effective threshold and no reason that an escape must exceed the
stated fraction. It does not exclude escape.

## What was on file and what is new

The [[theory/g2_divergence/div/L13872_threefold_residence/_index|fixed threefold interval bound]]
concerns the longest stay over all starts at a given floor. Applying
a separate length bound after each change of rate would count the
height at every restart. The proof here combines different shifts
before estimating a single integer sum. The suffix maximum is also
the quantity $R_w(J)$ in
[[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588(a)(1)]],
where it enters a count of starts.

Two working notes give closer comparisons. In *How long can an integer
Collatz trajectory follow a prescribed growth law?*, Theorem 1,
equation (2), the maximum duration over positive integer starts for
one interval is asymptotic to $\log_2 M$ uniformly in the constant
$1\le\lambda\le3/2$. Section 2 treats the endpoints and section 4
gives the lower construction. In *How much of an integer itinerary
can be periodic?*, Theorem 1, equations (1) and (2), the initial
height enters once, only preceding gaps contribute their suffix
maxima, and the same fraction bounds coverage on a fixed escape
for periodic pieces of period $o(N)$. See section 2, equation (3),
for the gap estimate and section 3 for the removal of the height
restriction. Here each interval is specified by its states, including
the declining range of rates. No exact periodicity of the parity
words is required.

## Standing

Proved, tier 0, recorded by Plasma AI, subject to the stated theorem.
The proof was derived from working arguments. Independent Astra
readers checked the shift comparison, the product of shifts and the
passage to a fixed escape. The two working notes are compared from
their communicated statements and section references. Neither is
used as a premise.

**Dependency roles.** The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
is imported at the level of the checked statement. It excludes an
exponentially small product for fixed rational forms at infinity,
two and three after projection to a minimal subspace. The dimension
is fixed before the theorem is applied.

## How to verify

Check the two possible switch orders near a rational slope. In the
product of shifts, check the one-date offset in the odd count and the
cost of each truncated gap. Verify that the leading coordinate cannot
be in the span of the correction coordinates. Check that each original
gap contributes at most one suffix after the height cuts.

## Roadmap

- [x] Bound total coverage for a fixed number of unrelated rates.
- [x] Refine the fraction when a limiting speed exists.
- [ ] Independent adversarial verification for tier 1.
- [ ] Find a lower bound on coverage forced by an escaping orbit.
