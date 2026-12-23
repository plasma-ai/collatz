---
name: theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights
desc: |
  A positive fraction of sites below a quadratic or cubic bound
  on a distinct segment forces linearly many short rises and falls
  by factors above 8 or 24/5 respectively. Other heights are free.
  The proof uses the finite-place rational Subspace Theorem.
tags: []
sources: []
id: L14350
statement: |
  Assume the finite-place rational Subspace Theorem at infinity, 2 and 3.
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Fix C>0 and
  (A,R)=(2,8) or (3,24/5). Put L=ceil(2 log_2(C N^A)).
  (1) For some eta>0 and nu<1, as integers N tend to infinity,
  at most O(N^nu) positive y<=C N^A admit a partition of the
  L sites y,Ty,...,T^(L-1)y into at most eta L consecutive
  nonempty pieces with maximum at most R times minimum on each.
  (2) Fix 0<rho<=1. There are b,epsilon>0 and positive integers
  B,N_0 such that on any segment of N>=N_0 pairwise distinct sites
  x_i=T^i x, 0<=i<N, with at least rho N sites <=C N^A, there
  are at least bN disjoint closed intervals of dates [i,j] with
  1<=j-i<=B and x_j>(R+epsilon)x_i. Separately there are at
  least bN such disjoint intervals with x_i>(R+epsilon)x_j.
  The constants are uniform in the start and segment.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13851]
created: 2026-12-23T00:41:46Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/_proof|_proof]]: Reset the rotation phase at each cut. Four vanishing offset
differences force all six to vanish. Count pairs with a common
neighbor by cubic sums and recover the reverse direction by
clipping the log heights.

[[theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/evidence/_index|evidence/]]: Check the two rotation return words at spread eight, the cubic
counts of offset differences for both spreads and the strict
inequalities for the two exponents.

***

**A positive fraction of sites at quadratic height forces short
rises and falls by more than a factor of eight. At cubic height
the factor is $24/5$.**

## Statement

Assume the finite-place rational Subspace Theorem at $\infty,2,3$.
Take $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Fix $C>0$
and one of
$$
             (A,R)=(2,8),\qquad (A,R)=(3,24/5).
$$
Write $h=\log_2(CN^A)$ and $L=\lceil 2h\rceil$.

**(1) Starts.** For some $\eta>0$ and $\nu<1$, at most $O(N^\nu)$
positive integers $y\le CN^A$ have the following property as the
integer $N$ tends to infinity. The $L$ sites $T^i y$, $0\le i<L$,
can be partitioned into at most $\eta L$ consecutive nonempty
pieces, each having maximum at most $R$ times its minimum.
Each piece may choose its own interval of values. Repeats are allowed.

**(2) Segments.** Fix $0<\rho\le1$. There exist $b,\epsilon>0$
and positive integers $B,N_0$ such that the following holds for
$N\ge N_0$. Consider any $N$ pairwise distinct consecutive sites
$x_i=T^i x$, $0\le i<N$, with
$$
                 \#\{i<N:x_i\le CN^A\}\ge\rho N.
$$
There are at least $bN$ disjoint closed date intervals $[i,j]$
in this segment with $1\le j-i\le B$ and $x_j>(R+\epsilon)x_i$.
There are also at least $bN$ disjoint such intervals with
$x_i>(R+\epsilon)x_j$. Disjointness is required within each family.
The constants depend only on the fixed parameters.

## What it says

The start may vary with $N$. There is no bound on the remaining
heights. In particular a nonrepeating positive orbit with
$T^i x=O((1+i)^A)$ satisfies both conclusions of (2) on every
sufficiently long prefix.

## What it does not give

The falls need not land below the original start. Frequent
oscillation is compatible with the conclusions. The argument
gives no effective threshold for the segment length.

## What was on file and what is new

[[theory/g2_divergence/div/L13911_short_falls_and_rises_in_translates/_index|L13911]]
gives both directions at factor three in arbitrary translates.
The word exponent in
[[theory/g2_divergence/div/L14032_confinement_and_short_swings/_index|L14032]]
already exceeds $1/2$ at width six and $1/3$ at width $24/5$.
Indeed in its formula $b=\log_3 R-1$ is above $0.63$ and $0.42$
respectively at those two widths, $1-\log_3 2>0.369$ and
$\log_2(3/4)>-0.42$. The exponent is nondecreasing in the width.
Those exceptional counts therefore do not give (2) at the two
powers here.

The proof counts differences of affine offsets on six groups
of rotation blocks. It derives the pair estimate from the paper's
section "Counting pairs with a common neighbor" with three groups
on each side. The count allows a fresh phase at every cut.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library pages for short rises,
short falls, short swings, confinement, quadratic and cubic
heights and the counts $64962$ and $4122796$. The comparison is
with the stated bounds. No outside literature search was made.

## Standing

Proved at tier 0 on the stated input. The statement and argument
come from working notes on changes of height interval. Two Astra
readers separate from the writer and the card's author reconstructed
and challenged the argument independently. Both checked the finite
counts. The [proof](_proof.md) derives both assertions, including
the choice of modulus at each spread and the two directions.
The cited integer estimate is taken as an input. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|The integer gap inequality of L13851]]
at tier 0 bounds simultaneous divisibility at two and three for
at most four distinct nonzero integers in part (1). Its
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem input]]
is recorded at statement level. Only fixed dimensions are used.
Part (2) uses the count in (1).

## How to verify

Check that at all seven boundaries the odd counts refer to the
whole path from $y$. For coincident integers in the tree estimate
use the earliest ternary and latest binary bounds. The
[[theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/evidence/_index|finite checks]]
reproduce the two different offset counts and exponent margins.
In the final step verify that clipping preserves the chosen
intervals because each selected window starts below the cutoff.

## Roadmap

The two estimates leave the behavior of individual starts with
frequent large changes undecided.
