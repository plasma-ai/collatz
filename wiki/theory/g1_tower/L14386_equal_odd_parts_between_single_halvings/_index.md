---
name: theory/g1_tower/L14386_equal_odd_parts_between_single_halvings
desc: |
  Before two consecutive even inputs, equal odd parts of x+1
  at odd run starts require over ten million odd departures
  and at least 45 run transitions if every shifted run start
  after the first through the second exceeds 2^41. The transition
  bound uses L328. Smaller minima are outside the result.
tags: []
sources: []
id: L14386
statement: |
  Use T(x)=x/2 for even x and (3x+1)/2 for odd x. Begin at
  any odd integer x>1. Read consecutive odd runs up to the
  first pair of consecutive even inputs, or indefinitely if
  there is no pair. The initial site begins a run. Choose two
  run starts in order and index the consecutive run starts
  from the earlier to the later one by x_0,...,x_k, k>=1.
  Write y_i=x_i+1=2^(d_i)c_i with c_i odd. Let
  z=min_(1<=i<=k) y_i and J=sum_(0<=i<k) d_i.
  If c_0=c_k and z>2^41, then (1) J>10000000 and
  (2) k>=45, where (2) uses the effective irrationality
  measure of L328 derived from Rhin (1987), Proposition,
  display (7).
  [map: shortcut T on positive integers]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-23T00:43:24Z
updated: 2026-12-23T01:03:31Z
---

# theory/g1_tower/L14386_equal_odd_parts_between_single_halvings

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L14386_equal_odd_parts_between_single_halvings/_proof|_proof]]: The correction at each even step is controlled by its output.
Three rational approximations bound the odd count and, after
cutting at the smallest output and applying L328, the number
of transitions.

***

**Before two consecutive even inputs, a repeated odd part above
the stated minimum requires more than ten million odd departures
and at least 45 transitions between runs.**

## Statement

Use $T(x)=x/2$ at even inputs and $T(x)=(3x+1)/2$ at odd inputs.
Begin at any odd integer $x>1$ and count it as the start of an odd
run. Read the successive maximal strings of odd inputs until two
consecutive even inputs occur. If they never occur, continue
indefinitely. Successive runs in this list have exactly one even
input between them.

Choose any two distinct positions in the list and denote the run
starts from the first through the second by $x_0,\ldots,x_k$.
Here $k\ge1$ and the subscripts count runs. Put
$$
 y_i=x_i+1=2^{d_i}c_i,\qquad c_i\ \text{odd},\qquad
 z=\min_{1\le i\le k}y_i,\qquad J=\sum_{i=0}^{k-1}d_i.
$$
Suppose $c_0=c_k$ and $z>2^{41}$. Then

1. $J>10\,000\,000$ by elementary inequalities.
2. $k\ge45$ using the effective irrationality measure in L328.

## What it says

The minimum includes the later occurrence and excludes the earlier
one. Each $d_i$ counts the odd departures in its run, so $J$ counts
from $x_0$ up to but excluding $x_k$. The second bound applies
even when individual runs have arbitrarily many odd departures.
Neither bound requires distinct orbit values or any size condition
on the initial odd integer beyond $x>1$.

## What it does not give

The argument does not cover $z\le2^{41}$ or a pair separated by
two consecutive even inputs. It gives no exclusion when both counts
exceed the indicated thresholds, and no termination theorem.

## What was on file and what is new

[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]
gives the transition identity for general even gaps.
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]],
[[theory/g1_tower/L377_u1_residual_collapse/_index|L377]] and the
[[research/g1_tower/sqrt_recycling_cost_l426/doors/c_pin_and_join/_index|proposed refinement for L426]]
relate odd and even counts to a floor on all segment values.
[[theory/g1_tower/L3803_uniform_floor_return_price/_index|L3803]]
bounds returns using minimum edge sizes and total counts.
For a fixed number of transitions,
[[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725(b)]]
and
[[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_index|L13743(b1)]]
give finiteness for a wider family of ratios and gaps. The latter
bound is ineffective. Here single even steps let us use their
outputs alone for the minimum. Cutting at that minimum gives an
explicit exclusion through 44 transitions without a cap on $J$.

**The search behind "new".** A search on 2026-12-23 covered the
ledger, theory, research and library pages for equal odd parts,
equal banks, mantissa returns, tight hops, run transitions and the
denominator $190537$. The comparison is internal. No outside
literature search was made.

## Standing

Proved at tier 0. The statement and argument come from working
notes on equal odd parts at run starts. Two Astra readers separate
from the writer and the card's author independently checked the
argument for large minima. The card's author derived the product,
the estimates on both sides of the minimum and the three rational
comparisons. The irrationality measure is taken as given. No
exhaustive search of orbit segments enters either part.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
supplies $|\log_2 3-M/J|>1/(360J^{143/10})$ for part (2), with
$M=J+k+d_k-d_0$. Its tier 1 derivation uses
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition, page 160, display (7)]]
at its recorded read status of claims checked, proof unverified.
Part (1) uses no external estimate.

## How to verify

In the [proof](_proof.md), check which end of each step contributes
to the logarithmic correction. For the three rational comparisons
use the displayed finite series with its tail bound. Check the
cases $Mq-Jp>0$ and $Mq-Jp=0$ separately, including the divisibility
in the second case. The minimum can occur at the last run start,
leaving an empty sum after the cut in part (2).

## Roadmap

One way to address smaller minima would be to bound the number
of earlier runs reaching each such minimum and the number of odd
departures before the next pair of even inputs, then compare the
possible odd parts on the two sides.
