---
name: theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums
desc: |
  For the first n shifts of a small integer orbit, sums of states can
  agree at both ends and at prescribed intermediate times while the
  digit sums differ in exponentially many ways. This also happens with
  unrestricted octal digits. It gives no infinite binary orbit.
tags: []
sources: []
id: L14529
statement: |
  For every sufficiently large integer n, take M_(i+1) = M_i +
  floor(M_i/8), e_i = M_i mod 8, with integral M_0 <= exp(n/10000).
  Require either M_0 >= 8, or M_0 >= 2 and e_0,...,e_(2n-2) in {0,1}.
  For every subset T of {0,...,n} containing 0,n and at most
  n/(10000 ln n) other times there are at least exp(0.0004 n)
  distinct nonzero vectors (sum_(0<=j<n) b_j e_(j+i))_(0<=i<n)
  obtained with b_j in {-1,0,1}, sum_j b_j = 0,
  sum_j b_j M_(j+t) = 0 for all t in T and sum_j b_j (9/8)^j != 0.
  The coefficients may depend on T.
  [map: M -> M + floor(M/8) on integers]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T03:27:00Z
updated: 2026-12-24T05:35:20Z
---

# theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/_proof|_proof]]: A short integer relation would contradict the growth of the
states. Count independent subsets in thirteen blocks of windows
and compare their digit sums with the possible state records.

[[theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/evidence/_index|evidence/]]: Rational enclosures of the two strict logarithmic margins
and direct checks of the state and digit differences from eight.

***

**Two equal-sized sets of shifts can have the same state sums
at many specified times and different sums of digit windows.**
Even after fixing the times, exponentially many different digit
differences occur.

## Statement

Put $M_{i+1}=M_i+\lfloor M_i/8\rfloor$ and $e_i=M_i\bmod 8$.
For all sufficiently large $n$, take an integer $M_0\le e^{n/10000}$
with either $M_0\ge8$ or $M_0\ge2$ and all of
$e_0,\ldots,e_{2n-2}$ binary. Take any $T\subseteq\{0,\ldots,n\}$
containing $0,n$ and at most $n/(10000\log n)$ other times.
Here and below $\log$ is natural. Put
$$
 B_t=\sum_{j=0}^{n-1} b_j M_{j+t},\qquad
 d_i=\sum_{j=0}^{n-1} b_j e_{j+i},\qquad
 P(z)=\sum_{j=0}^{n-1} b_j z^j.
$$
At least $\exp(0.0004n)$ distinct nonzero vectors
$(d_0,\ldots,d_{n-1})$ occur with
$$
 b_j\in\{-1,0,1\},\qquad \sum_j b_j=0,\qquad
 B_t=0\quad(t\in T),\qquad P(9/8)\ne0.
$$
The coefficients may depend on $T$.

## What it says

The recurrence gives $8B_{i+1}=9B_i-d_i$. Each difference
therefore satisfies
$$
 \sum_{i=0}^{n-1}8^i9^{n-1-i}d_i=9^nB_0-8^nB_n=0.
$$
The digit polynomial vanishes at $8/9$ even though the shift
polynomial does not vanish at $9/8$.

For a small unrestricted example start at $M_0=8$ and subtract
shifts $2,5$ from shifts $3,4$. At width six the state differences
are $(0,0,0,0,-1,-1,0)$ and the digit differences are
$(0,0,0,8,-1,-9)$.

## What it does not give

The binary assertion requires a start of the stated height for
that length. Neither the count nor the octal example provides
one at every length. The count gives no upper bound independent
of $n$ on the least total coefficient mass among such differences.

## Comparison with earlier results

[[theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_index|L13775 bounds multiplicities for sums of fixed small mass]].
Here the summands are distinct on each side and the mass can grow.
[[theory/g2_divergence/L14435_rank_at_separated_digit_offsets/_index|L14435 bounds ranks at separated offsets]].
Here thirteen consecutive blocks of shifts contribute to one
count of distinct digit vectors.

The comparison uses a search on 2026-12-24 of the ledger, theory,
research and library pages for L9960, $9/8$, shifted sums,
binary followers and Hankel windows. It makes no priority claim.

## Standing

Proved at tier 0. Working notes supplied the block construction.
A separate GPT-6 reader checked the finite indices, division,
rank, subset count and numerical margin. The reader had checked
an earlier estimate and did not write the construction. The card
author derived the argument below, including the cost of fixing
the intermediate sums. These readings share a model family.
No independent verification record is filed.

**Dependency roles.** The proof uses elementary linear algebra and
integer arithmetic. The other claims are comparisons.

## How to verify

In the [proof](_proof.md), check the index range after division,
then count extensions modulo earlier choices before bounding the
number of state records. The [exact checks](evidence/_index.md)
enclose the logarithms and reproduce the octal example.

## Roadmap

[[theory/g2_divergence/L14530_sharp_endpoint_moduli/_index|L14530 gives a total mass bound that forces zero digit differences]].
The count here controls individual coefficients. A use toward
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|the two-block exclusion in L9960]]
would still have to distinguish a binary orbit from the growing
octal example.
