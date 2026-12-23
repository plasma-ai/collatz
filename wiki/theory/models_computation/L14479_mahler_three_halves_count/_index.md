---
name: theory/models_computation/L14479_mahler_three_halves_count
desc: |
  In any translated interval of length X at least one, Mahler
  Z-numbers at base 3/2 number O(X^0.498914). The same bound
  counts distinct integer parts in a finite test. It uses the
  finite-place Subspace Theorem and a fourfold integer certificate.
  Whether any Z-number exists remains open.
tags: []
sources: []
id: L14479
statement: |
  Assume the published finite-place rational Subspace Theorem.
  Let A>=0 and X>=1 be real. Put h=max(1,ceil(log_2 X)) and
  N=ceil(h/(1-(log_2 3)/6)). The number of distinct floors of
  positive real xi in [A,A+X) satisfying {xi (3/2)^i}<1/2 for
  all integers 0<=i<=N is O(X^0.498914). Braces mean fractional
  part. The same bound counts the real xi themselves if the
  condition holds for all integers i>=0. The implied constants
  are independent of A and ineffective. [map: powers of 3/2]
status: proved
tier: 0
depends_on:
  - L13533
created: 2026-12-23T04:47:07Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/L14479_mahler_three_halves_count

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14479_mahler_three_halves_count/_proof|_proof]]: A fourfold difference count for eight states controls the third norm
by a finite integer certificate. Projection onto one third of the
blocks gives the count in translated intervals.

[[theory/models_computation/L14479_mahler_three_halves_count/evidence/_index|evidence/]]: Check the eight-state language and all 36,864 ordered
coordinates of the third norm inequality. Bound the
logarithms by rational series with explicit remainders.

***

**The number of Mahler Z-numbers in any interval of length $X$
is $O(X^{0.498914})$ for $X\ge1$.**

## Statement

Assume the finite-place rational Subspace Theorem. For real
$A\ge0$ and $X\ge1$ put
$$
 h=\max(1,\lceil\log_2 X\rceil),\qquad
 N=\left\lceil h/(1-(\log_2 3)/6)\right\rceil.
$$
Among positive real $\xi\in[A,A+X)$ satisfying
$$
 \{\xi(3/2)^i\}<1/2\qquad(0\le i\le N)
$$
there are $O(X^{0.498914})$ distinct integer parts. Braces
denote fractional part and $i$ is integral. With the test at
every $i\ge0$ the same bound holds for the number of $\xi$.
The constants are uniform in $A$.

## What it says

The first eight digits from the upper endpoint of the doubled
fractional interval rule out five words at all positions.
A fourfold difference count on the remaining language bounds
the number of possible floors below the square root scale.
A projection onto one third of the blocks makes a third norm
of this count sufficient.

## What it does not give

The threshold is ineffective. The estimate leaves
[[problems/diophantine/mahler_three_halves_problem/_index|Mahler's existence question]]
open. The finite statement concerns floors, since the real
numbers passing a finite test can contain intervals.

## What was on file and what is new

[[../library/mahler_1968_powers_three_halves/statement_24|Mahler's bound (24)]]
has exponent $0.7$ from the origin.
[[../library/flatto_1992_z_numbers_beta_transformations/_index|Flatto (1992), Theorem 6.1]]
and [[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_1|Flatto, Lagarias and Pollington (1995), Theorem 1.1]]
give exponent $\log_2(3/2)$ there. Here the smaller exponent
also applies to the finite test. The
[[research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/_index|sparse confinement question]]
allows missing dates and is separate.
[[theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/_index|L13694(b)]]
studies algebraic inputs with other hypotheses.

**The search behind "new".** On 2026-12-23 the ledger, problem
and research pages, library entries and proposed additions
were checked for Mahler, Z-numbers, Flatto, ceiling maps and
the count exponent. This is a corpus comparison. No outside
priority search was made.

## Standing

Proved at tier 0 under the cited input. The fourfold method,
count and integer witness come from working notes on Mahler
numbers. A separate reader of those notes reported checking the
operator and flagged the extra floor possible at a nonintegral
translate. The report does not establish the reader's model or
independence from the writers. It did not cover this version.
The card author derived the argument with the finite horizon
above and wrote and ran a check on all ordered state tuples.

**Dependency roles.** The tier 0
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533(a)]]
separates the $2b/3$ remaining coordinates in Section 3. Its
input is the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in $2b/3+1$ variables at infinity, two and three for fixed $b$.
The library checked the statement on the page image in Corvaja
and Zannier (2005), page 741, and imports the proof.

## How to verify

In the [proof](_proof.md) check the reversed language, the
three lifts of a quotient and the margin in the projection
step. The [exact evidence](evidence/_index.md) checks the
transition table, support, all cubed inequalities and the
strict exponent comparison.

## Roadmap

A further saving requires controlling which block values
can occur together. The projection bound sums over all
possibilities in each selected third.
