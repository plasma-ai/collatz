---
name: theory/g2_divergence/div/L14343_odd_pairs_with_large_rational_heights
desc: |
  At a positive fraction of dates two successive odd steps occur
  and every nearby state has large rational height at its own
  binary precision. The starts may vary and the paths may repeat
  states if visits to each bounded set are negligible.
tags: []
sources: []
id: L14343
statement: |
  Assume the finite-place rational Subspace Theorem. Let x_i=T^i x_0
  for 0<=i<=N on positive integers with T(2u)=u, T(2u+1)=3u+2.
  Put m_i=floor(log_2 x_i). Along any sequence with N tending
  to infinity suppose m_0=o(N) and for every fixed A the number
  of i in [0,N) with x_i<=A is o(N). Starts may vary and states
  may repeat. For a fixed nonnegative integer radius function r
  on the nonnegative integers let J_r count i with i,i+1 in
  [0,N), x_i and x_(i+1) odd, and [i-r(m_i),i+r(m_i)] in [0,N).
  Require also that for every integer j in this neighborhood,
  positive odd q and integer a with 2^(m_j) dividing q x_j-a,
  max(q,|a|)>2^(m_j/4). Write L=log_2 3, b=L-1, p=2/L-1
  and g=(1+3L)p/(5L-1). For r(m)=o(m) the lower limit of
  J_r/N is at least g>0.21761917. For r(m)=floor(delta m)
  with 0<delta<=1/20 the lower limit is at least
  g-delta(4+4bg-(2+2L-b^2 delta)(p-g))/(1-b^2 delta^2).
  It exceeds 0.11057 for delta=1/40 and 0.00337 for delta=1/20.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:44:57Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/div/L14343_odd_pairs_with_large_rational_heights

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L14343_odd_pairs_with_large_rational_heights/_proof|_proof]]: Keep the signed changes in binary height between small rational
representatives. Bound the total endpoint heights on the
intervening intervals and count the odd pairs lost at each end.

***

**Two consecutive odd departures occur with large rational heights
throughout a neighborhood, even without restricting the frequency
of large gains.**

## Statement

Use binary logarithms and $T(2u)=u$, $T(2u+1)=3u+2$ on the positive
integers. On a path $x_i=T^i x_0$ for $0\le i\le N$ set
$$
 m_i=\lfloor\log x_i\rfloor,\qquad
 H_i=\min_{\substack{a\in\mathbb Z,\ q>0\ {\rm odd}\\
                     2^{m_i}\mid qx_i-a}}\max(q,|a|).
$$
The numerator can have either sign or be zero. Exact equality
$qx_i=a$ is allowed. Assume the finite-place rational Subspace
Theorem. Take any sequence of these paths with $N\to\infty$,
possibly changing $x_0$ and allowing repeated states, such that
$$
 m_0=o(N),\qquad
 \#\{0\le i<N:x_i\le A\}=o(N)\quad\text{for every fixed }A.
 \tag{1}
$$

For a fixed function $r$ from nonnegative integers to nonnegative
integers write $J_r$ for the number of indices $i$ satisfying all
three conditions below.

* Both $i,i+1$ lie in $[0,N)$ and both $x_i,x_{i+1}$ are odd.
* The interval $[i-r(m_i),i+r(m_i)]$ lies in $[0,N)$.
* At every integer $j$ in this interval, $H_j>2^{m_j/4}$.

Put $L=\log 3$, $b=L-1$, $p=2/L-1$ and $g=(1+3L)p/(5L-1)$.
For every $r(m)=o(m)$, including radius zero,
$$
 \liminf\frac{J_r}{N}\ge g>0.21761917.                    \tag{2}
$$
For $r(m)=\lfloor\delta m\rfloor$, $0<\delta\le1/20$ fixed,
$$
 \liminf\frac{J_r}{N}
 \ge g-\frac{\delta}{1-b^2\delta^2}
       \big(4+4bg-(2+2L-b^2\delta)(p-g)\big).              \tag{3}
$$
The lower limit exceeds $0.11057$ at $\delta=1/40$ and
$0.00337$ at $\delta=1/20$.

## What it says

The denominator in (2) and (3) counts all departure dates.
Neighborhoods can overlap. Their radius uses the center's scale,
while each congruence uses the scale of the state tested there.
Every fixed escape satisfies (1). So do distinct segments of
length growing faster than their starting bit length.

On a sequence of cycles with minima tending to infinity these
same bounds hold for the fractions of phases in the periodic
extensions. Take enough whole laps of each cycle for $m_0/N$ to
tend to zero. Every center counted inside the segment qualifies
on the extension, whose fraction is unchanged by taking more laps.

## What it does not give

Repeating one fixed cycle violates (1). The estimates give no
effective onset and no contrary upper bound on a fixed escape.

## What was on file and what is new

[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_index|L14034]]
gives a simultaneous height profile at all precisions near almost
every date on a fixed escape under a hypothesis on rare gains.
[[theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index|L14070]]
treats affine combinations on several fixed escapes under that
hypothesis. [[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|L13851]]
controls a bounded list of distinct displacements. Here the
signed height changes between successive congruences control
the number of odd pairs left after excluding whole neighborhoods.
The estimate uses one precision at each site and allows frequent
gains, varying starts and repetitions subject to (1).

**The search behind this comparison.** A search on 2026-12-23
covered the ledger, theory, research and library pages for
“two odd departures”, “moving rational height”, “nearby states”,
$0.217619$, $5L-1$, $m_i/40$, $m_i/20$, L14034 and L14070.
The comparison is internal to the corpus. There was no literature
search.

## Standing

Proved, tier 0, subject to the stated theorem. The claim and
argument come from working proofs on moving rational heights
and joint counts. Two Astra readers independent of each other
and of the card author reconstructed and challenged the argument
from those texts. The [proof](_proof.md) derives the determinant
estimate, the sum over possibly repeated gaps and both boundary
losses. No independent verification record is filed.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated on page 741 of Corvaja and Zannier (2005) bounds the
product of two forms at each of infinity, two and three in
Section 2. The library records the statement as checked. The
theorem is imported. The other cards above are comparisons.

## How to verify

Check the signs of both valuations in the product identity.
Sum the floor errors over maximal runs of vanishing determinants.
Keep both outer intervals in the sum of endpoint heights. For
the right end of an interval count the odd departures from the
first excluded pair. The last section gives rational bounds
for the constants.

## Roadmap

An upper bound below (2) or (3) along some subsequence of every
fixed escape would exclude escape. The argument for growing
cycles does not address a single additional cycle.
