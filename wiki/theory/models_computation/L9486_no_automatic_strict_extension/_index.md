---
name: theory/models_computation/L9486_no_automatic_strict_extension
title: "No synchronous automatic strict extension of the Collatz edges"
desc: |
  Finite-state comparisons have only finitely many dyadic-ray cut rows.
  Integral odd blocks and padding force arbitrarily many such rows in
  any transitive irreflexive relation containing the shortcut edges.
tags: []
sources: []
id: L9486
statement: |
  Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1, halted
  at 1. There is no synchronous binary regular relation R on positive
  integers, in numeric alignment with zero or fresh end-marker padding,
  that is irreflexive, transitive, and contains R(n,T(n)) for every
  n>1. Well-foundedness is not required for the impossibility. The
  conclusion already holds on the positive integers not divisible by 3.
  More generally, let V be any forward invariant with n in V iff 2n
  in V, omitting at least one positive integer not divisible by 3.
  There is no synchronous binary regular irreflexive transitive relation
  on its complement containing all T edges with both endpoints there.
status: proved
tier: 0
depends_on: [L9483]
created: 2026-10-28T00:00:00Z
updated: 2026-11-26T21:53:56Z
---

# No synchronous automatic strict extension of the Collatz edges

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9486_no_automatic_strict_extension/_proof|_proof]]: Synchronous padding makes ray-cut rows finite, whereas exact Collatz blocks force an arbitrarily long strict chain of these rows.

***

Numeric alignment places equal powers of two in the same column. Both
canonical least-significant-first encoding with right padding and its
most-significant-first reversal are covered. Independent shifts aligning
the leading digits of the two inputs are not covered, nor are general
asynchronous or rational relations.

**Dependency role.** The integer block and padding construction in the
[proof of L9483](../L9483_padding_rank_increments/_proof.md), before its
well-founded-rank argument, forces a single source above an entire dyadic
ray. The present proof uses transitivity to compare these rays through a
finite-state quotient. It does not assume the ordinal-rank conclusion of
L9483 or a solution of the Collatz conjecture.

The
[[theory/models_computation/L13430_orbit_pair_relation_cycles/_index|orbit-pair cycle theorem L13430]]
strengthens this impossibility on all positive integers. Without transitivity
or irreflexivity, it gives every synchronous relation containing the halted
orbit pairs a cycle through a ternary unit, closed by a repeated automaton
state instead of the finite-row lemma. A transitive relation containing every
edge contains those pairs, so the cycle makes it reflexive. The unit-domain
and complement assertions here are not covered by it.

The complement assertion does not require V to be regular, bounded in
odd-step height, or resolved. In particular it applies to any saturated
forward invariant containing 62 and excluding 41. The obstruction concerns
the proposed regular strict comparison on its unchanged-coordinate edges;
it does not exclude the invariant itself.

For the
[[research/models_computation/automatic_order_exploration/_index|automatic-order construction]],
an automatic strict all-edge comparison is therefore an impossible
certificate, at the stated author-recorded standing. This is a barrier to
that certificate class, not a proof or disproof of convergence.

**Standing and verification.** [The argument](_proof.md) is author-recorded,
tier 0, and awaits independent adversarial examination. No independent
review, Lean warrant, computational premise, or claim of priority is
asserted.
The essential checks are the finite-row reduction, the all-exponent ray
domination, and preservation of the same positive integer and complement
through the literal paths.

## Roadmap

The synchronous comparison class is excluded by the recorded argument.
An escape must change an explicit hypothesis, such as synchrony or the
requirement that the presented regular relation itself be transitive.
By L13430, a synchronous escape that drops transitivity must also omit some
halted orbit pair. No terminating certificate in either larger class is
supplied here.

The
[[research/models_computation/odd_normalized_binary_costs/_index|odd-normalized binary-cost construction]]
tests a specific escape from synchrony: independently normalize the odd
parts and compare unbounded accumulated costs. Its all-edge implication
is conditional, and its general cost-existence obligation remains open.
