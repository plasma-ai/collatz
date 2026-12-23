---
name: theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths
desc: |
  On a fixed escape with rare large gains, bound the part of
  each nonzero source residual supported on fixed primes.
  One exceptional set of centers suffices for all short
  incoming paths. Arbitrarily long arrivals are outside the bound.
tags: []
sources: []
id: L14341
statement: |
  Assume the finite-place rational Subspace Theorem. Use binary logs
  and T(2v)=v, T(2v+1)=3v+2 on positive integers. Let x_i=T^i x_0
  tend to infinity from one fixed x_0. Write m_i=floor(log x_i).
  Along horizons N tending to infinity suppose for every fixed
  epsilon>0 only o(N) dates 0<=i<N have x_(i+t)>=2^(epsilon m_i)x_i
  at some 0<=t<=min(m_i,N-i). Fix A,eta>0 and a finite set S of
  primes containing 2 and 3. Write [z]_S=prod_(p in S) p^v_p(z)
  for nonzero integers z. Outside o(N) centers 0<=i<N the following
  hold simultaneously for all j,b>=0 with abs(j-i),b<=A m_i,
  all positive integers u with T^b u=y=x_j and all integers c>0,d
  with z=cu-d nonzero. Put nu=3^J_b(u)/2^b where J_b(u) counts
  odd departures in the b steps and v_*=min_(0<=h<=b) T^h u.
  Then log[z]_S<=2 log c-log nu+log max(1,abs(nu z/c-y))+eta m_i
  and log[z]_S<=log c+log max(abs(d),cu/v_*)+eta m_i.
  In particular u/[u]_S>=2^(-eta m_i)v_* and if A<1/log(3/2)
  every such source has a prime divisor outside S, after discarding
  at most o(N) centers. All dates, durations and horizons are
  integers. Only the gain test stops at N.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14034]
created: 2026-12-23T00:42:39Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths/_proof|_proof]]: Use one witness per endpoint and group the witnesses by real
error. Products over equal-size subsets cancel the coefficient
heights. The incoming multiplier then gives the bound by the
minimum along the path.

***

**Near almost every center, the same divisibility bound applies
to every short path arriving at a nearby state.** The source,
the path and the coefficients can all change with the endpoint.

## Statement

Assume the finite-place rational Subspace Theorem. Use binary
logarithms and the shortcut $T(2v)=v$, $T(2v+1)=3v+2$ on
positive integers. Fix $x_0$ with $x_i=T^i x_0\to\infty$.
Write $m_i=\lfloor\log x_i\rfloor$. Suppose that along a
sequence of integer horizons $N\to\infty$, for every fixed
$\epsilon>0$,
$$
 \#\left\{0\le i<N\ \middle|\quad
   \max_{0\le t\le\min(m_i,N-i)}
     \log(x_{i+t}/x_i)\ge\epsilon m_i\right\}=o(N).          \tag{1}
$$
All dates and durations are integers. Fix $A,\eta>0$ and a
finite set $S$ of primes containing two and three. For a
nonzero integer $z$ put $[z]_S=\prod_{p\in S}p^{v_p(z)}$.

Outside $o(N)$ centers $0\le i<N$ on these horizons, take
any $j,b\ge0$ with $|j-i|\le A m_i$, $b\le A m_i$ and any
positive integer $u$ with $T^b u=y=x_j$. Let $J_b(u)$ count
the odd departures from $u$ before date $b$. Put
$$
 \nu=\frac{3^{J_b(u)}}{2^b},\qquad
 v_*=\min_{0\le h\le b} T^h u.
$$
For all integers $c>0$ and $d$ of either sign or zero with
$z=cu-d\ne0$, both bounds hold simultaneously,
$$
 \log[z]_S\le 2\log c-\log\nu+
    \log\max(1,|\nu z/c-y|)+\eta m_i,                       \tag{2}
$$
$$
 \log[z]_S\le\log c+\log\max(|d|,cu/v_*)+\eta m_i.          \tag{3}
$$
Only (1) stops at $N$. No bound on the intermediate maximum
of the incoming path is required. Its minimum includes the
source and the endpoint.

In particular, taking $c=1$, $d=0$ gives
$$
 \frac{u}{[u]_S}\ge 2^{-\eta m_i}v_*
 \ge 2^{-\eta m_i}\big((2/3)^b(y+1)-1\big).               \tag{4}
$$
If $A<1/\log(3/2)$, the exceptional set can be chosen so
every such $u$ has a prime divisor outside $S$.

## What it says

At $b=0$ the cost before the error in either bound is
$\log c+\log\max(c,|d|)$. Thus for fixed $0\le a\le f<1$,
$\beta>a+f$, outside $o(N)$ centers no nearby $y=x_j$ has
$$
 1\le c\le 2^{a m_j},\quad |d|\le 2^{f m_j},\quad
 cy-d\ne0,\quad [cy-d]_S\ge 2^{\beta m_j}.
$$
Here $c$ may be even. Formula (3) gives the same cost when
the incoming path stays at least as high as its source.

The factor $u/v_*$ in (3) accounts for actual drops. For the
arrival $u=2^b y$ by halvings, $v_*=y$ and $[u]_S\ge2^b$.
At $c=1,d=0$, omitting this factor would lose at least $b$
bits before the error. One can take $b=\lfloor A m_i\rfloor$.

## What it does not give

There is no estimate here on the number of arrivals or on a
prescribed exceptional center. The exclusion of sources with
all prime factors in $S$ does not reach $A=1/\log(3/2)$.
The result does not cover unlimited durations, cycles or
horizons with frequent large gains.

## What was on file and what is new

[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_index|L14034]]
controls the binary height of matches to the chosen orbit.
[[theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index|L14070]]
tests several states on finitely many fixed orbits with small
coefficients. L13851 and L13893 use bounded lists of distinct
normalized displacements on odd returns.
[[theory/g2_divergence/L14073_common_arrival_clocks_and_minima/_index|L14073]]
counts sources with constraints on their minima or clocks.
Here even a single arrival is subject to (2) and (3), with no
fixed list of sources. Keeping the error $|\nu z/c-y|$ allows
cancellation between the additive term of the arrival and
the numerator $d$.

**The search behind "new".** On 2026-12-23 the search of the
ledger, theory, research and library pages included “incoming
path”, the stem “incoming histor”, “rare large gains”, “smooth source”,
“affine tests”, “precision at distinct displacements”,
“[cu-d]” and “[z]_S”. This comparison concerns the corpus.
No literature search or priority assessment was made.

## Standing

Proved at tier 0, recorded by Plasma AI under the stated
arithmetic input. Working arguments on the minimum of an
incoming path and its signed affine error gave (3) and (2).
Separate Astra readers independent of the writers and the card
author checked the common exceptional set, the local products
and the minimum estimate. The card author derived the argument
from the block estimate and the theorem below. No independent
verification record is filed.

**Dependency roles.** The tier 0
[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_index|L14034]]
supplies the block estimate in Section 1 of its proof under
exactly (1). The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated by Corvaja and Zannier (2005), page 741, is imported
for (2) at infinity and the primes of $S$ in fixed dimension.
The library records the statement as checked. The theorem is
not derived here. The other claims above are comparisons.

## How to verify

In the [[theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths/_proof|proof]],
check that a violation bounds the size of its own coefficients
and residual independently of the block multiplier. Verify the
valuation spacing after clearing all denominators by one factor.
Sum the local estimates over the balanced subsets, then check
that padding the intervals covers all centers for each selected
endpoint. The final section passes from (2) to (3) and (4).

## Roadmap

A contradiction using (2) would require violations near a
positive fraction of centers along the same horizons. The
argument permits isolated violations.
