---
name: theory/g2_divergence/L14534_tracking_by_fixed_populations
desc: |
  A finite population tracks a target in relative mean
  exactly when every member merges with it. For each escape,
  if one exists, one fixed countable population of starts
  reaching one can track it with summable powers of the
  relative error for all powers above one. Power one forces
  every member to merge.
tags: []
sources: []
id: L14534
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on the positive integers.
  Fix a positive integer z and a finite or countably infinite
  family of positive integers x_i with fixed weights p_i>0,
  sum_i p_i=1 and sum_i p_i x_i finite. For t>=0 put
  z_t=T^t z, M_t=sum_i p_i T^t x_i and E_t=M_t/z_t-1.
  Member i merges if T^t x_i=z_t for some t>=0. For a finite
  family, E_t tends to zero iff every member merges. For
  any such family, sum_t |E_t| finite implies every member
  merges. For every z with z_t tending to infinity there
  exists one countably infinite family as above, each x_i
  reaching one, such that sum_t |E_t|^p is finite for
  every real p>1. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14150]
created: 2026-12-24T04:45:56Z
updated: 2026-12-24T04:45:56Z
---

# theory/g2_divergence/L14534_tracking_by_fixed_populations

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14534_tracking_by_fixed_populations/_proof|_proof]]: Parity disagreements have the same sign in the update of
the mean. On an escape a fixed countable family can move
its contribution between members at each change from
even to odd. Each member needs only a finite prescribed
word before halving to one.

***

**If an orbit escapes, a fixed distribution of starts that
all reach one can follow it in relative mean with summable
errors at every power above one. Power one is impossible.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers, continuing
through the cycle of one. Fix a positive integer $z$. A
population is a finite or countably infinite family of positive
integer starts $x_i$ with fixed probabilities $p_i>0$ summing
to one and $\sum_i p_i x_i<\infty$. Write
$$
 z_t=T^t z,\qquad M_t=\sum_i p_iT^t x_i,\qquad
 E_t=M_t/z_t-1\quad(t\ge0).
$$
A member merges with the target if $T^t x_i=z_t$ for some
$t\ge0$, which may depend on $i$.

**Finite populations.** For a finite family $E_t\to0$ if and
only if every member merges.

**Absolute summability.** For any population,
$\sum_t|E_t|<\infty$ forces every member to merge.

**Higher powers.** For every $z$ with $z_t\to\infty$ there
is one countably infinite population with every $x_i$ reaching
one and
$$
              \sum_{t\ge0}|E_t|^p<\infty\qquad(p>1).
$$

## What it says

Each member follows its own true orbit. The starts and their
weights stay fixed over all dates and all exponents. For an
escaping target each start reaching one contributes a fraction
of the target tending to zero. The sum of the fractions can
still tend to one because different members can supply the
mean at different dates.

## What it does not give

The construction assumes an escaping positive integer and may
use its whole orbit. It neither constructs nor excludes one.
For countable support the proof gives only a necessary
condition for absolute summability. It gives no common merger
date for an infinite family.

## What was on file and what is new

[[theory/spine_potential/L1551_synchronous_ratio_rigidity/_index|L1551]]
forces a pair of divergent integer orbits to merge when their
ratio tends to a positive finite limit. Here only the ratio
of the mean to the target is assumed to converge to one.
[[theory/g0_cycles/L2175_population_integer_closure/_index|L2175]]
allows corrections to weights in periodic representations
and gives integrality tests for population means. Here the
weights stay fixed, and the distinction is between absolute
summability and summability at every higher power.

**The search behind "new".** On 2026-12-23 the ledger, theory,
research, library and article were searched for population
means, populations of starts or visitors, countable populations,
tracking an orbit, escape or trajectory, summable relative
errors, $M_t/z_t$ and $p_i T^t x_i$. An outside search covered
averages of Collatz iterates, invariant measures and
divergence. This comparison makes no claim of priority.

## Standing

Proved, tier 0. The statement and arguments come from the
working texts described in the
[[research/g2_divergence/tracking_by_fixed_populations|report on tracking a single orbit]].
Their writers' models are unspecified. The GPT-6 card
author read sections 1 to 3 and 5 and the opening result of
section 6 of the first text and the whole second text. The
author derived the parity estimate, the domination argument,
the allocation of mass at changes from even to odd and the
replacement of each prescribed finite word by a start reaching
one. The alternative construction and stronger moment
questions in the first text are outside the claim.

Independent readers using Opus 5.5 and Fable 5.2 examined
the finite test, the summability obstruction and the
construction separately from the writers and the card author.
No independent verification record is filed.

**Dependency roles.** Only the construction uses
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150's reciprocal bound along an unbounded orbit]].
This tier 0 estimate bounds the accumulated affine corrections
and makes the total normalized contribution after arrival
summable. The bound is taken as given. The stronger occupation
estimate using the Subspace Theorem is unnecessary.

## How to verify

In the [proof](_proof.md), check that at one date all
parity disagreements contribute with the same sign. Check
the integrable bound before passing the limit through the
countable mean. In the construction check that each positive
intersection has row index smaller than column index and
that both changes at a valley sum to the required increment.
Then check summability of each individual tail before
choosing its cutoff and the bound on the combined contribution
after arrival.

## Roadmap

The assertions are complete at the stated standing.
