---
name: theory/g2_divergence/L14026_aligning_shortcut_parities
desc: |
  Count parity edits when either shortcut path may wait.
  On a least cycle every sufficiently short rotation by d
  has edit distance exactly twice d.
tags: []
sources: []
id: L14026
statement: |
  For positive rational shortcut starts X/q and Y/q with an odd
  common denominator q use the parities of the numerators. A column
  advances one or both paths, charging one edit if only one advances
  or the two departing parities differ. Suppose the states at all
  n+1 aligned cuts differ, including at both ends. Use binary logs,
  H=log(q+max(X,Y)), L=n/H. The cost k is at least a positive
  absolute constant times log L log log L for all sufficiently
  large L. For r>=1 an integer, the lengths n with k<=r, n>=32H
  and n>=32(r+1)log q occupy at most 2^O(r) dyadic scales in total
  over all such comparisons, including varying denominators.
  For full parity laps of two positive rational cycles with common
  denominator q, put N equal to the larger least period, A=N/(1+log q)
  and R=c log A log log A with a sufficiently small absolute c>0.
  For sufficiently large A, distinct cycles have edit distance at
  least R. For two rotations of the same cycle at shorter separation
  d the distance lies between min(2d,R) and 2d, and substitutions
  alone cost at least R if d>0. Each insertion, deletion and
  substitution costs one.
  [map: shortcut on rationals with positive odd denominator]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-16T23:50:00Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14026_aligning_shortcut_parities

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14026_aligning_shortcut_parities/_proof|_proof]]: Keep separate advance counts on the two paths. At every
edit the ratio of their multipliers changes. This gives
finitely many forms per pair of consecutive edits.

***

**Compare the shortcut parities of two positive starts. Even if
one track can wait for the other, a sufficiently cheap alignment
forces the paths to share an actual state.**

Represent both starts over the same odd positive denominator $q$.
The shortcut updates a positive numerator $X$ to $X/2$ if even
and $(3X+q)/2$ if odd. Its parity is that of $X$. Use binary
logs except for $\ln$. In each of $n$ columns advance either or
both paths by one step. Charge one edit when only one advances
or when both advance with different parities. At each of the
$n+1$ cuts, including the two ends, read the two current states.

1. Suppose the states differ at every cut. Put
   $H=\log(q+\max(X_0,Y_0))$ for the two initial numerators and
   $L=n/H$. The cost $k$ satisfies
   $$
                      k\gg\log L\log\log L                      \tag{1}
   $$
   for sufficiently large $L$. The constants are absolute. In
   particular this holds for substitutions alone if the states
   differ at the final date, since a synchronous meeting persists.
2. Each dyadic interval $[2^i,2^{i+1})$ of lengths counts as one
   scale. For each integer $r\ge1$, among the comparisons in part 1
   with $k\le r$, at most $2^{O(r)}$ scales occur with
   $$
                 n\ge32H,\qquad n\ge32(r+1)\log q.             \tag{2}
   $$
   This is one count across all allowed starts and denominators.
3. Take the full parity words of two positive rational cycles,
   each read once around its least period. Put $N$ equal to the
   larger period, $L_*=N/(1+\log q)$ and
   $R=c\log L_*\log\log L_*$ for an absolute $c>0$.
   For sufficiently large $L_*$, if the cycles are distinct,
   the Levenshtein distance is at least $R$. For two rotations of
   the same cycle, let $d$ be their shorter separation. Then
   $$
               \min(2d,R)\le\operatorname{dist}\le 2d.          \tag{3}
   $$
   In particular the distance is exactly $2d$ when $2d\le R$.
   For integer cycles take $q=1$. The substitution count of any
   distinct rotations also satisfies the lower bound $R$.

## Roadmap

The distance uses single parity insertions, deletions and
substitutions, with cost one per edit. For disjoint integer orbits,
[[theory/g2_divergence/L4912_bounded_edit_common_future/_index|L4912, a bounded edit comparison]]
gives an elementary bound exponential in the cost. Here the
arithmetic estimate gains the second logarithm. The
[[theory/models_computation/L5213_closed_seam_run_bounds/_index|closed schedules in L5213]]
count matched runs with additional balance and size restrictions.
The present argument requires neither restriction.
It supplies no upper bound on the edit cost of a pair extracted
from an unknown escape, and it does not exclude a cycle.
