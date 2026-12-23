---
name: theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles
desc: |
  With at most thirty exponents above one, the shifted
  denominator satisfies the sharp bound, with all equality
  cases. Separately an integer cycle with odd exponents
  and prime power sites needs over 7800 primes in one class.
tags: []
sources: []
id: L14461
statement: |
  For a nonempty cyclic word of positive integers e_i of
  length K and sum E with D=2^E-3^K>0, write its unique
  positive cycle 2^e_i x_(i+1)=3x_i+1 in reduced form
  x_i=n_i/q. Set G=gcd_i(n_i+q), H=gcd_i(e_i-1),
  M=2^H-1 and d=2qM/G. If H>=2 and at most 30 letters
  exceed one, then d>=2M-1, with equality exactly for
  rotations of powers of (H+1), (1,1,3) or (1,1,1,1,4).
  Thus G<=2q whenever at most 30 letters exceed one.
  Separately, with no length or block limit, if q=1,
  every e_i is odd and every n_i is a prime power greater
  than one, then at least 7801 distinct primes congruent
  to 11 modulo 12 divide the product of the n_i.
  [map: positive rational odd returns]
status: proved
tier: 0
depends_on:
  - L376
  - L2731
  - L2732
  - L2921
  - L13889
  - L14036
created: 2026-12-23T04:50:06Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles/_proof|_proof]]: Bound the first shifted integer at a maximum of the
exponent discrepancy. Read its low digits from admissible
prefixes. Bound prime power pairs by Pell indices.

[[theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles/evidence/_index|evidence/]]: Compute both lists of shifted coordinates, their first
returns and the exact inequalities for the determinant.

***

**Thirty exponents above one still force the sharp
shifted denominator bound. For integer cycles a separate
prime support test applies without a block limit.**

## Statement

Let $e_i\ge1$ be a nonempty cyclic list of integers of
length $K$ and sum $E$ with $2^E>3^K$. Write the unique
positive solution of $2^{e_i}x_{i+1}=3x_i+1$ in reduced
form $x_i=n_i/q$ with a common positive denominator. Put
$$
 G=\gcd_i(n_i+q),\quad H=\gcd_i(e_i-1),\quad M=2^H-1,
 \quad d=2qM/G,\quad m=\#\{i:e_i>1\}.
$$
Then $m\le30$ implies $G\le2q$. If also $H\ge2$, then
$d\ge2M-1$, with equality precisely for rotations of
positive powers of
$$
 (H+1),\qquad(1,1,3),\qquad(1,1,1,1,4).
$$

At arbitrary $m$, if $q=1$, every $e_i$ is odd and every
$n_i$ is a prime power greater than one, then at least
$7801$ distinct primes congruent to $11$ modulo $12$
divide $\prod_i n_i$.

## What it says

This proves the indicated ranges of
[[theory/g0_cycles/shifted_gcd/L2730_global_bound/_index|L2730]]
and [[theory/g0_cycles/shifted_gcd/L2764_sharp_shifted_denominator/_index|L2764]].
It also excludes the sequences in
[[theory/g0_cycles/shifted_gcd/L2744_consumer_exclusion/_index|L2744]]
with at most thirty positive $k_i$. The prime power
restriction instead concerns one integer case where the
block count may grow. Odd exponents mean $2\mid H$.

## What it does not give

Neither bound excludes an arbitrary integer cycle.
The finite calculation uses the full return to the
initial value. The local restrictions in
[[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/_index|L10137]]
can hold at nonintegral trial values.

## What was on file and what is new

[[theory/g0_cycles/shifted_gcd/L2762_four_block_exclusion/_index|L2762]]
gives $d\ge M$ through four blocks under a published
logarithm estimate and the sharp inequality on specified
cells. Here one rational approximation and the prefix
inequalities at a chosen rotation give two small lists
for the entire sharp test. L14036 bounds unrestricted
prime support. Its proof also limits how often an
unordered pair of primes can occur in the special case here.

**The search behind "new".** The search on 2026-12-23
covered the ledger, the shifted gcd research index and
theory pages on the global bound, exact denominator,
consumer exclusion, prime powers and Pell indices.
The comparison is internal. No literature search was made.

## Standing

Proved at tier 0. Working notes on shifted gcds proposed
the thirty-block test for $G\le2q$, the sharp test through
twenty-eight blocks, the reduction at minimum at most one,
the first large exponent congruence and counting primes
in the class $11$ modulo $12$. The card author derived
the prefix enumeration, extended the sharp range, derived
the prime pair estimate and ran the exact checks here.

**Dependency roles.** The tier 0
[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731]]
gives the integral coordinates and the tier 0
[[theory/g0_cycles/shifted_gcd/L2732_cyclic_block_bound/_index|L2732]]
bounds the length and the first coordinate.
The finite estimate in the
[[theory/g1_tower/L376_no_u1_return_pw/_proof|proof of L376, Lemma PW]]
at tier 1 and the tier 0
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
bound logarithmic forms. Only the prime power part uses the
[[theory/g0_cycles/L13889_distinct_odd_product/_proof|two descent checks of L13889]]
and the index argument of
[[theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_proof|L14036]],
both at tier 0.

## How to verify

Check the direction of the determinant bound, the truncation
of the final exponent and the exact first return in the
[proof](_proof.md). The [evidence](evidence/_index.md)
recomputes both lists and the numerical inequalities.
For the prime count, count adjacent pairs of unit
exponents and charge each reciprocal to the next
unit exponent.

## Roadmap

For larger block counts the length bound increases
geometrically. Can divisibility of the return denominator
limit the binary prefixes that require testing?
