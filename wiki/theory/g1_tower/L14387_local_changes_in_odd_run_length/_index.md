---
name: theory/g1_tower/L14387_local_changes_in_odd_run_length
desc: |
  Suppose the odd run lengths on one positive shortcut orbit
  are eventually nondecreasing and tend to infinity, with fixed
  even gaps. When the blocks meeting [m,6m) have full length
  at most the square root of m, the change count there has a
  logarithmic lower bound in terms of m and the even count.
tags: []
sources: []
id: L14387
statement: |
  Use binary logs and T(2u)=u, T(2u+1)=3u+2 on positive integers.
  Suppose one fixed positive integer x has infinite departure
  parity word 1^(a_1)0^d 1^(a_2)0^d ... with fixed integer d>=1 and the
  positive integer lengths a_j eventually nondecreasing and
  tending to infinity. Let b_j=sum_(i<j)(a_i+d) for j>=1,
  starting with b_1=0, and let e(t) count even departures at
  dates 0<=s<t. For positive integer m put k(m) equal to the
  number of j>=2 with m<=b_j<6m and a_j different from a_(j-1).
  Let P(m) be the maximum a_j+d over blocks [b_j,b_(j+1))
  meeting [m,6m). Put R(m)=min(m^(1/3),m/(1+e(6m))).
  Along every sequence m tending to infinity with P(m)<=sqrt(m)
  and R(m) tending to infinity, liminf k(m)/log R(m)>=1/log 100.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:52:20Z
updated: 2026-12-23T01:03:31Z
---

# theory/g1_tower/L14387_local_changes_in_odd_run_length

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L14387_local_changes_in_odd_run_length/_proof|_proof]]: Subtract a periodic rational orbit on each stretch of equal
run lengths. Weight by the actual even count to get a common
recurrence. A grid near the changes propagates equal sums to
dates where their integer coefficients can be recovered.

***

**A large jump in the length of an odd run counts only once.
Each sufficiently late window with short enough blocks must
contain many distinct changes.**

## Statement

Write $T(2u)=u$, $T(2u+1)=3u+2$ and $x_t=T^t x$ for one fixed
positive integer $x$. Suppose the parities of $x_0,x_1,\ldots$
form the word
$$
                 1^{a_1}0^d\,1^{a_2}0^d\,1^{a_3}0^d\cdots
$$
with fixed integer $d\ge1$ and positive integers $a_j$ eventually
nondecreasing and tending to infinity. Use binary logarithms.
Let $b_j=\sum_{1\le i<j}(a_i+d)$ be the start of block $j$, and
let $e(t)$ count the even $x_s$ for $0\le s<t$.

For an integer $m\ge1$ count the changes
$$
 k(m)=\#\{j\ge2\mid m\le b_j<6m,\ a_j\ne a_{j-1}\}.
$$
Take $P(m)$ to be the largest $a_j+d$ among the blocks
$[b_j,b_{j+1})$ meeting $[m,6m)$, using the full length even
for a partial block. Put
$$
 R(m)=\min\left\{m^{1/3},\frac{m}{1+e(6m)}\right\}.
$$
Along every sequence $m\to\infty$ with $P(m)\le\sqrt m$ and
$R(m)\to\infty$,
$$
           \liminf\frac{k(m)}{\log R(m)}
              \ \ge\ \frac{1}{\log 100}.                       \tag{1}
$$

## What it says

The count concerns the window itself. A change at $m$ counts
and a change at $6m$ is excluded. Consecutive blocks
of equal length form a periodic stretch. Its fraction of odd
departures can differ from that of every other stretch.
The proof uses the cumulative count $e(t)$ to put all stretches
on the same multiplier. Summing (1) gives the run length
consequence in the last section of the proof.

## What it does not give

There is no bound here for windows with $P(m)>\sqrt m$ or for
a sequence of windows on different starting integers. Frequent
changes remain possible under (1). The estimate does not exclude
all such orbits.

## What was on file and what is new

For $d=1$ and $a_j=o(j)$, the
[[research/kills_and_linear_floor/common_wall|discussion of slowly growing depths]]
reports a bound conditional on Theorem 2 of Evertse (1984).
For every fixed $C$ and all sufficiently large $j$ the prefix
before block $j$ has more than $C\log j$ changes under that
bound. Here (1) applies separately to each eligible window
and allows any fixed $d\ge1$.

[[theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index|L13809]]
counts interruptions of periodic words with a common fraction of
ones. The grid argument in its proof, Sections 2 to 5, motivates
the one here. For the periods $1^a0^d$ the fraction $a/(a+d)$
changes with $a$.

[[theory/g2_divergence/L14026_aligning_shortcut_parities/_index|L14026]]
counts single parity edits. Aligning successive blocks one run
apart on the nondecreasing tail uses $a_{j+1}-a_j$ insertions at
each increase. The later path stays ahead and all states are
distinct, since a repeat would make the parities eventually
periodic. These edit costs telescope, giving a bound on the
global growth of the lengths. A single change can account for
many edits. On restarting at $m$ the height $\log x_m$ is asymptotic to
$m\log(3/2)$, so a length of $5m$ gives a bounded ratio of length
to initial height. Here (1) bounds the number of change dates in
each such window under the period cap.

**The search behind "new".** A search on 2026-12-23 covered the
ledger, theory and research pages and library cards for pure
towers, nondecreasing depths, changes of depth or run length,
common odd fractions, the words $1^{a_j}0^d$, the window
$[m,6m)$ and $e(6m)$. The comparison is internal. No outside
literature search was made.

## Standing

Proved at tier 0. The statement and argument come from working
notes on slowly growing odd runs. Two Astra readers separate
from the writer and the card author examined the local argument
and its consequence for the lengths. The Astra card author
derived the periodic references, the integer recurrence, the
grid and digit bounds and the summation over windows. No proof
step rests on a reading alone.

**Dependency roles.** The proof is self-contained. L13809 gives
the method of comparison and L14026 gives context for the global
order. Neither estimate is used to prove (1) or its consequence.

## How to verify

In the [proof](_proof.md) check the extra factor of three on an
even departure, including the last one before a change. Compare
the two rounding errors with the margins at both ends of a
shift. Check the modulus for propagating equality and the
different denominator for recovering the digits at the last
shift. Finally count only disjoint windows.

## Roadmap

For $d=1$ this is the eventually nondecreasing case of the
[[research/kills_and_linear_floor/common_wall|pure tower question]].
An exclusion would also have to address lengths that grow fast
enough to satisfy (1) or exceed its period cap.
