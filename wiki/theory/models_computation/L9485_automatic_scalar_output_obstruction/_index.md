---
name: theory/models_computation/L9485_automatic_scalar_output_obstruction
title: "Automatic scalar outputs cannot pay the unbounded complement"
desc: |
  A binary automatic natural-valued function cannot weakly decrease on
  the complement of a saturated bounded-level invariant while strictly
  decreasing on every odd edge there. This excludes an automatic scalar
  output followed by numerical order, not arbitrary automatic comparisons.
tags: []
sources: []
id: L9485
statement: |
  Let T be the halted shortcut 3n+1 map on positive integers, and let
  L_H be the set reaching 1 with at most H odd steps, for a finite
  nonnegative integer H. Suppose V is binary regular, forward invariant,
  contained in L_H, and saturated under doubling: n is in V iff 2n is
  in V. There is no function h from positive integers to N whose graph
  is synchronous binary regular in numeric alignment and such that,
  whenever n>1 and both n and T(n) are outside V, h(n)>=h(T(n)), with
  strict inequality for odd n. The assertion covers finite-state binary
  output transducers and excludes their use with numerical tie-breaking
  on that complement. It does not assume or assert that a function with
  automatic comparison has an automatic graph.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:01:16Z
---

# Automatic scalar outputs cannot pay the unbounded complement

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9485_automatic_scalar_output_obstruction/_proof|_proof]]: Bounded doubling limits have finite range for a synchronous function; positive odd blocks force more strict drops than that range permits.

***

The graph hypothesis concerns canonical finite binary encodings of the
integer output h(n), with numeric alignment and zero or end-marker padding.
The output zero may use its one-digit canonical representation. A comparator
for h values alone is a weaker hypothesis and is not excluded by this
automatic-output argument.

The
[[theory/models_computation/L9483_padding_rank_increments/_index|padding rank obstruction]]
requires a proposed all-edge automatic order to have height at least omega
squared. Using an automatic output h(n) with numerical tie-breaking would
have enough ordinal height in principle, but this theorem rules out that
repair on a saturated bounded-level complement. The proof is self-contained
and uses no conclusion about general automatic orders.

For the
[[research/models_computation/automatic_order_exploration/_index|automatic-order construction]],
this theorem alone leaves comparisons not induced by such an automatic
output, and invariants not confined to a bounded odd-step level. The
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|finite dyadic-ray cut obstruction]]
separately excludes synchronous transitive strict comparison on any
saturated invariant complement containing a ternary unit, without a bound
on the invariant's odd-step level.

**Standing and verification.** [The proof](_proof.md) is author-recorded,
tier 0. It has no computational or external mathematical premise, independent
review, or Lean warrant. Finite synthesis failures do not establish its
universal statement.

## Roadmap

The stated automatic-output obstruction is closed at author-recorded standing.
L9486 records the stronger synchronous comparison barrier at tier 0;
comparisons outside its explicit hypotheses are not settled here.
