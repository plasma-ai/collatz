---
name: theory/models_computation/L14477_class_transposition_generator_bounds
desc: |
  Transitivity on the nonnegative support is Pi^0_2-complete
  for every fixed generator count at least 14. With moduli
  using only two and three the same holds from 104, and
  finiteness of every integer orbit is Pi^0_2-complete from 88.
tags: []
sources: []
id: L14477
statement: |
  A canonical class transposition swaps a+mt with b+nt for
  all integers t and fixes the remaining integers, with
  0<=a<m, 0<=b<n and disjoint classes. For every fixed k>=14,
  deciding whether k distinct such generators act transitively
  on the nonnegative integers in their support is Pi^0_2-complete
  under computable many-one reductions. Hardness holds with
  full support on Z and all moduli supported on the primes
  2,3,5,7,11,13,113,163. With all moduli restricted to
  powers of two times powers of three, transitivity has the
  same completeness for every fixed k>=104, again even with
  full support. Under this two-prime restriction deciding
  whether all group orbits on Z are finite is Pi^0_2-complete
  for every fixed k>=88, also with full support. Each hardness
  assertion uses uniform FRACTRAN halting (Endrullis, Grabmayer
  and Hendriks, Theorem 2.2) and prime intervals (Dusart,
  Proposition 6.8).
status: proved
tier: 0
depends_on:
  - L13480
created: 2026-12-23T04:45:48Z
updated: 2026-12-23T06:31:56Z
---

# theory/models_computation/L14477_class_transposition_generator_bounds

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14477_class_transposition_generator_bounds/_proof|_proof]]: Simulate a shifted binary mask by valuation changes, then by
a two-counter machine. Connect all terminating computations
for transitivity or bound all backward paths with a valuation
clock for the finite-orbit problem.

[[theory/models_computation/L14477_class_transposition_generator_bounds/evidence/_index|evidence/]]: Exact unit group, residue cover and small argument checks
for the odd component in the fourteen-generator reduction.

***

**Fourteen class transpositions suffice for an undecidable
transitivity problem. Two primes in the moduli suffice for
both transitivity and finiteness of every orbit when more
generators are allowed.**

## Statement

A canonical class transposition $\tau_{a(m),b(n)}$ exchanges
$a+mt$ with $b+nt$ for every integer $t$ and fixes the rest.
The classes are disjoint, $0\le a<m$ and $0\le b<n$.
For each fixed $k$ in the indicated range the input is a list
of $k$ distinct canonical class transpositions. Each problem
below is $\Pi^0_2$-complete under computable many-one reductions.

| Question about the generated group | Permitted prime factors of moduli | Range |
| --- | --- | --- |
| Transitivity on nonnegative support | $2,3,5,7,11,13,113,163$ or unrestricted | $k\ge14$ |
| Transitivity on nonnegative support | $2,3$ | $k\ge104$ |
| Every orbit on $\mathbb Z$ finite | $2,3$ | $k\ge88$ |

The support is the union of the moved sets. All reductions
have support $\mathbb Z$. A prime in a machine register
does not necessarily occur in the moduli. The first row uses
six register primes and two further multipliers. All three hardness
claims use the uniform halting theorem and the prime interval
estimate specified below.

## What it says

A fixed number of generators suffices even with only the primes
two and three in the moduli. The transitivity and finite-orbit
problems use different exits from one register table.

## What it does not give

The thresholds are sufficient. No minimal generator count
or answer for arbitrary triples follows.

## What was on file and what is new

[[theory/models_computation/L14007_six_transposition_finite_orbits/_index|L14007]]
and [[theory/models_computation/L14008_five_transposition_finite_orbits/_index|L14008]]
address finiteness of every orbit with fewer generators
without the two-prime restriction. The
[[research/models_computation/ct_finite_orbits/four_generators|four-generator construction]]
and those reductions address a different issue from
connecting the entire nonnegative half-line. Here the
transitivity reductions combine termination with a connected
set of destinations. The two-prime construction also gives
finite backward trees after a change to two exits.
These are sufficient counts. Neither three-generator question in
[[problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|Kourovka 18.47]]
is settled.

**Search scope.** On 2026-12-23 the standing list, the
18.47 problem page, the finite-orbit research, related cards
and pending claims were compared for class transpositions,
fixed generator counts, prime restrictions and transitivity.
This is a corpus comparison only.

## Standing

Tier 0. The reductions use the mask construction in
Sections 1 through 6 of the
[[research/models_computation/ct_finite_orbits/eight_generators|proof of record]]
for [[theory/models_computation/L13480_eight_transposition_finite_orbit_completeness/_index|L13480]].
The conclusion about eight generators alone would not suffice.

**Dependency roles.** In each hardness proof the mask encodes
uniform halting on positive integers for first-applicable-fraction
FRACTRAN. Its Pi^0_2-completeness is
[[../library/endrullis_grabmayer_hendriks_2009_fractran_productivity/_index|Endrullis, Grabmayer and Hendriks, Theorem 2.2]]
(statement checked, proof read). The two phase primes exist by
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_6_8|Dusart, Proposition 6.8]]
(proof partially verified). For each fixed positive relative width,
the construction needs a prime in every such interval at sufficiently
large scale.

The fourteen and 104 generator constructions and the
71 residue rows come from working notes on transitivity.
The clock argument in the finite-orbit notes uses a separate
92-generator table. The proof here places two clock factors in
the transitivity table and removes the connections to the
terminal state. The finite checks were run in both modes.
The record does not identify a reader of the original notes
or establish independence from their authors.

An independent mathematical reader (Codex, GPT family)
checked the statement and proof on this card before inclusion.
That reading concerns the card, not the original working notes.

## How to verify

In the [proof](_proof.md) check the scan at bit zero,
the overlapping moves before a restart and the behavior
of a computation started inside a loop. The
[integer checks](evidence/_index.md) certify the connected
odd component for fourteen generators. They do not test
uniform halting.

## Roadmap

Reducing these sufficient counts would require retaining
control of arbitrary starts and of paths traversed backward.
