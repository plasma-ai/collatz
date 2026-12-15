---
name: theory/g2_divergence/L13893_common_divisors_on_odd_arcs
desc: |
  Bound the common divisor of two odd sites in terms of
  the initial value and the later date. For a bounded list
  of shifted sites a common divisor outside any fixed set
  of primes counts once per entry against the sum of rises.
  A separate elementary bound allows arbitrarily many sites
  sharing different factors of one modulus.
tags: []
sources: []
id: L13893
statement: |
  Use odd returns x_(i+1)=(3x_i+1)/2^g_i from positive odd x_0,
  A_i=sum_{h<i} g_h, H_i=log_2(x_i+1), c=log_2(3/2).
  Assume the finite-place rational Subspace Theorem.
  For all i<j and epsilon>0, gcd(x_i,x_j)^2 is at most
  C_epsilon (x_0+1)(3/2)^j (4^j(x_0+1))^epsilon.
  For N tending to infinity and H_0=O(N), choose a bounded
  nonempty list I of r dates in [0,N] in nondecreasing order.
  At each entry take integers a_i>0,b_i of log_2(a_i+|b_i|)=o(N)
  with the numbers 2^A_i 3^(-i)(x_i-b_i/a_i) nonzero and
  pairwise distinct. Put w_i=a_i x_i-b_i. For a fixed finite
  prime set P containing 2,3 write B(w)=sum_{p in P} v_p(w) log_2 p.
  Remove those primes from gcd_i |w_i|, leaving d. Then
  r log_2 d + sum_i B(w_i) <= H_first +
  sum_(i,j successive) (H_j-min_[i,j] H) + o(N).
  For r distinct unshifted dates through N at a fixed start,
  r log_2 gcd_i x_i <= c N + o(N). For r distinct odd sites
  on a least positive cycle of shortcut period n tending to
  infinity the bound is (1-1/log_2 3)n+o(n).
  Independently, among any s odd sites at distinct shortcut
  dates in [0,L] and any integer 1<=M<=2^L, the sum of
  log_2 gcd(M,x) over these sites is O(L s^(2/3)) with an
  absolute constant and no Subspace Theorem input.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13851]
created: 2026-12-15T13:23:28Z
updated: 2026-12-15T13:24:39Z
---

# theory/g2_divergence/L13893_common_divisors_on_odd_arcs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13893_common_divisors_on_odd_arcs/_proof|_proof]]: Use a primitive pair for the two endpoints. For a list,
divide the displaced integers by their common part outside
the fixed primes before counting the lengths of the gaps.

***

**A divisor common to several odd sites counts once for
each site, even when its prime factors vary with the orbit.**

## Statement

Take odd returns from a positive odd integer $x_0$. Write
$$
 g_i=v_2(3x_i+1),\quad x_{i+1}=(3x_i+1)/2^{g_i},\quad
 A_i=\sum_{h<i}g_h,\quad H_i=\log(x_i+1).
$$
Use binary logs and put $\theta=\log 3$, $c=\theta-1$.
Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

For every $\epsilon>0$, uniformly in $x_0$ and $0\le i<j$,
$$
 \gcd(x_i,x_j)^2\ll_\epsilon
 (x_0+1)(3/2)^j\big(4^j(x_0+1)\big)^\epsilon.                 \tag{1}
$$

Let $N$ tend to infinity with $H_0=O(N)$. Take a nonempty list
of $r=O(1)$ dates in $[0,N]$ in nondecreasing order, allowing ties.
At each entry choose integers $a_i>0,b_i$ with
$\log(a_i+|b_i|)=o(N)$. Require
$$
                  2^{A_i}3^{-i}(x_i-b_i/a_i)
$$
to be nonzero and pairwise distinct. The coefficients belong to
the list entries, so they may differ at a repeated date.
Put $w_i=a_i x_i-b_i$. For a fixed finite prime set $\mathcal P$
containing two and three, let
$B(w)=\sum_{p\in\mathcal P}v_p(w)\log p$. Write $d$ for the
part of $\gcd_i|w_i|$ outside $\mathcal P$. Then
$$
 r\log d+\sum_i B(w_i)
 \le H_{\rm first}+
  \sum_{i,j\ {\rm successive}}\left(H_j-\min_{i\le l\le j}H_l\right)
  +o(N).                                                       \tag{2}
$$
The left side is at least $r\log\gcd_i|w_i|$.

For a bounded number $r$ of distinct dates with $w_i=x_i$,
at a fixed start this gives
$$
 r\log\gcd_i x_i\le cN+o(N).                                   \tag{3}
$$
On nontrivial positive cycles of least shortcut period $n$
tending to infinity, for any bounded number $r\ge1$ of distinct
odd sites the right side can be replaced by
$(1-1/\theta)n+o(n)$.

There is also an elementary bound with no restriction on the
number of dates. A shortcut halves an even input and sends an
odd $x$ to $(3x+1)/2$. From any positive integer take $s\ge1$
odd sites at distinct shortcut dates in $[0,L]$. For any integer
$1\le M\le2^L$,
$$
                 \sum_{\rm selected}\log\gcd(M,x)\ll Ls^{2/3} . \tag{4}
$$
The constant is absolute.

## What it says

Fix a starting value and $\delta>0$. For all sufficiently
large $N$, no divisor at least $2^{\delta N}$ divides more than
$\lfloor c/\delta\rfloor$ of the first $N+1$ odd sites.
Indeed, otherwise choose $\lfloor c/\delta\rfloor+1$ such dates
and apply (3). The divisor may be chosen after seeing the sites.

In (4) different sites may use different factors of $M$.
For $L>0$ at most $O(\eta^{-3})$ odd dates can contribute
at least $\eta L$ bits each, for any $\eta>0$. Apply (4) just
to the dates meeting the threshold. On a cycle one can take
$L=n$ and $M=2^n-3^k$ for $k$ odd departures. Each prime dividing
$M$ exactly once also divides the full lap correction $Mx$
exactly once unless it divides $x$. Thus (4) bounds the loss
of these primes in any selection of distinct rotations starting
at odd sites.

## What it does not give

The estimates allow unrelated moduli on different groups
of dates. They give no upper bound for the product of all primes
encountered and exclude neither escape nor a nontrivial cycle.

## What was on file and what is new

The endpoint identity in
[[theory/g2_divergence/L13005_canonical_native_endpoint_prices/_proof|L13005]]
already has the squared common divisor in the denominator.
For odd endpoints, (1) comes from bounding the expression there
divided by the terminal site. The argument below proves the bound
directly. L13851 charges prime powers at a fixed set of primes.
In (2) the common part outside that set can be removed before
applying its integer inequality.

## Standing

Author-recorded at tier 0. The two-site proof uses the classical
theorem in dimension two. The list bound uses
[[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|L13851's spanning tree bound for integers]],
including its finite-place theorem input. The first three
estimates are ineffective. The proof of (4) is elementary.

## How to verify

Check primitivity after both coordinates are divided by the
common divisor. Check that dividing every integer in the list
leaves its valuations at the fixed primes unchanged and divides
all the edge lengths, including the edge from zero.
For a cycle, cut at its minimum before using the rise bound.
For (4) count each power of a prime separately and check how
many pairs of dates span one gap in a group.

## Roadmap

- [x] Bound a divisor shared by a fixed number of odd sites.
- [x] Allow rational shifts with distinct normalized values.
- [x] Bound different factors of a single modulus.
- [ ] Independent adversarial verification for tier 1.
- [ ] Control the case of different large divisors on many groups of sites.
