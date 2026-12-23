---
name: theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks
desc: |
  One incoming path of exact odd depth q per peak q suffices
  to test convergence. Assuming coverage below 2^71, the depth
  can be as small as ceil(13q/100). The criterion gives no
  bound on the wait for a strict loss.
tags: []
sources:
  - Improved verification limit for the convergence of the Collatz
    conjecture, J. Supercomput. 81, article 810 (2025),
    doi:10.1007/s11227-025-07337-0, Section 6.
id: L14399
statement: |
  On positive odds put Sx=(3x+1)/2^(v_2(3x+1)) and
  P_n(x)=prod_(0<=i<n)(1+1/(3 S^i x)). For each positive
  q=5 mod 12 let W_n(q) maximize P_n(x) over all positive
  odds x with S^n x=q, including multiples of three.
  For any integer function h(q)>=q on these q, all positive
  integers reach one under the shortcut map iff for every
  such q, with n=h(q), some integer d>n and positive odd y
  satisfy S^d y=S^(d-n)q and P_d(y)>P_d(W_n(q)).
  Assuming every positive integer below 2^71 reaches one,
  the same holds for any h(q)>=ceil(13q/100).
  At the largest odd site q of any cycle missing one, and
  at all sufficiently late strict records q followed by
  a fall on each escaping odd orbit, no such loss occurs
  for any n in the respective range.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13876, L13889, L14150]
created: 2026-12-23T02:48:04Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/_proof|_proof]]: Compare a challenger at first cycle entry with consecutive
pairs on the cycle. For the shorter depth bound distinct
departures by their odd return images and use blocks of
306 cycle sites.

[[theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/evidence/_index|evidence/]]: Recompute the occupation grid, the integral tail comparisons
and every placement of the minimum in a cycle block.

***

**At each positive $q\equiv5\pmod{12}$, test the best path
into $q$ at one prescribed depth. Depth $q$ suffices.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. For positive
odd $x$ write
$$
 g(x)=v_2(3x+1),\qquad Sx=\frac{3x+1}{2^{g(x)}},\qquad
 P_n(x)=\prod_{i=0}^{n-1}\left(1+\frac1{3S^i x}\right).
$$
For odd $q$ prime to three, let $W_n(q)$ be the unique positive
odd source maximizing $P_n(x)$ subject to $S^n x=q$. Sources
divisible by three are allowed. Say this winner **loses later**
if some integer $d>n$ and positive odd $y$ satisfy
$$
 S^d y=S^{d-n}q,\qquad P_d(y)>P_d(W_n(q)).                     \tag{1}
$$

Fix any integer function $h(q)\ge q$ on positive $q\equiv5\pmod{12}$.
All positive integers reach one under $T$ if and only if
$W_{h(q)}(q)$ loses later for every such $q$.

Under the additional hypothesis $F_{71}$ that all positive
integers below $2^{71}$ reach one, this holds for any
$h(q)\ge\lceil13q/100\rceil$.

In both versions a cycle missing one has no loss at its largest
odd site $q$ for **any** depth $n$ in the stated range. The same
holds at all sufficiently late record peaks on any escaping odd
orbit. These are strict records entered by a rise and followed by
a fall under $S$.

## What it says

The two paths in (1) use the same number of odd departures.
Their numbers of shortcut steps may differ. For a cycle the
comparison only needs the challenger's path up to first entry.
Its correction product must beat that of an equally long path
on the cycle.

## What it does not give

There is no upper bound here on $d$, no proof that every test
succeeds and no assertion that the depth thresholds are optimal.

## What was on file and what is new

L13876 gives the test for $h(q)\ge128q$. Pairing consecutive
departures on a cycle and using L13889 on its incoming path
reduces this to $q$. The shorter conditional test counts
distinct images at a fixed odd depth across several shortcut
durations. It compares their occupation bound with a lower
bound from blocks of 306 cycle sites.

## Standing

Proved, tier 0. The first-entry comparison and occupation
estimates come from working notes. A separate Astra reader checked
the arguments and replayed the occupation calculation
independently of this writeup. Independence from the writers
of the notes is unspecified. The [proof](_proof.md) derives
both thresholds and the finite reduction. The cited results
are inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_index|L13876]]
gives existence and uniqueness of the winners and permanence
at late sites for all depths at least the site index.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the product over distinct odd departures above one for
the depth $q$ comparison.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds the index of a record peak by its elementary occupation
estimate. All three inputs are tier 0.
Only the shorter cycle comparison assumes
[[../library/barina_2025_improved_verification_limit/section_6|the published coverage in Section 6]]
below $2^{71}$.
The library checked the reported claim. The distributed
computation has not been rerun here.

## How to verify

Check cancellation up to first entry and the lower bound on
each pair of cycle departures. For the shorter depth, verify
that the six duration classes use a single count of small
images. Run the [[theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/evidence/_index|integer and rational checks]]
for the grid, integral tail and cycle blocks.

## Roadmap

It remains to force one strict inequality (1) along every
tested continuation.
