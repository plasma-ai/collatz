---
name: theory/models_computation/L9483_padding_rank_increments
title: "Padding forces repeated omega rank increments"
desc: |
  A synchronous relation containing halted shortcut reachability must
  place an unbounded halving chain below a suitable unit predecessor of
  every ternary unit. By L13430 no such relation is well founded, so the
  omega-squared height bound holds only vacuously.
tags: []
sources: []
id: L9483
statement: |
  Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1,
  with 1 halted. Let S on positive integers be recognized by a finite
  synchronous automaton on canonical binary words with numeric alignment,
  using zero padding or a distinct end marker on the shorter track.
  Suppose S contains every nonempty finite halted T-orbit pair and is
  well founded in the direction x S y. Write rho(x)=sup_{x S z}(rho(z)+1).
  For every positive y not divisible by 3, there is a positive x not
  divisible by 3 such that x reaches y and rho(x)>=rho(y)+omega.
  Consequently sup_x(rho(x)+1)>=omega^2. In particular, no such S can
  be contained in strict lexicographic descent of a function into
  {0,...,d-1} x N for finite d. A transitive all-edge relation satisfies
  the orbit-pair hypothesis.
status: proved
tier: 0
lean: Collatz.L9483.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# Padding forces repeated omega rank increments

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9483_padding_rank_increments/_proof|_proof]]: A unit-preserving odd block creates a pumpable zero-padding interval, and genuine halving paths give the rank bound.

***

Numeric alignment puts equally significant binary digits in the same column.
The proof uses least-significant-first reading. Reversing the entire paired
word transfers regularity to most-significant-first reading with padding on
the left. Top alignment of unequal-length words is a different convention
and is not covered.

The hypotheses of this claim are never satisfied. The
[[theory/models_computation/L13430_orbit_pair_relation_cycles/_index|orbit-pair cycle theorem L13430]]
adds a closing pair from a repeated automaton state to the same integral
block: every synchronous relation containing the halted orbit pairs has a
cycle through a ternary unit, so none is well founded. The rank increment,
the omega-squared height bound and the exclusion of finite lexicographic
descent therefore hold only vacuously. For the
[[research/models_computation/automatic_order_exploration/_index|automatic-order construction]],
no synchronous comparison containing these pairs survives, whatever its
ordinal height or number of coordinates. The
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|finite dyadic-ray cut obstruction]]
uses the same integral block to exclude every synchronous transitive strict
all-edge extension, independently of its ordinal height. Neither conclusion
settles the Collatz conjecture.

The
[[theory/models_computation/L9484_periodic_invariant_units/_index|periodic-invariant obstruction]]
separately restricts the regular invariants available to that construction.
Neither result excludes all regular forward invariants, and neither excludes
a synchronous comparison that omits some halted orbit pair.

**Standing and verification.** The elementary argument in
[the proof](_proof.md) is author-recorded, tier 0. Its quantified conclusion
has no computational or external mathematical premise; finite arithmetic
calibrations do not replace the pumping argument. The declaration named in
the `lean:` field, `Collatz.L9483.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). It states the claim for Mathlib nondeterministic automata
over both padding conventions, least-significant-first, and proves it by
the card's route. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded. By L13430 no relation meets the hypotheses, so the conclusion
holds only vacuously; the block and pumping sections of the proof carry the
substantive content that L9486 and L13430 consume.

## Roadmap

The claim is closed, and its hypotheses are never satisfied. L9486 and L13430
record the substantive obstructions at tier 0; their arguments await
independent examination.
