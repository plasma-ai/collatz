---
name: theory/models_computation/L9695_high_denominator_class_roots
title: "L9695: arbitrarily high nonmechanical roots of coprime descent"
desc: "Reduced denominators make class minima unavoidable, and a modular switching construction places nonmechanical roots above every fixed label floor."
tags: []
sources: []
id: L9695
statement: "A rational cycle edge x'=(alpha*x+beta)/C with integer coefficients, C nonzero and gcd(C,D')=1, where D' is the target cycle conductor, has target reduced denominator dividing the source reduced denominator. In any edge-closed set of positive rational cycles, a nonempty subclass whose denominators divide a fixed positive integer q has a whole-height minimum with no strictly decreasing such edge. Moreover, for every real L>0 there is a type (n,E), n<E<2n and D=2^E-3^n>1, for which every phase of every positive word exceeds L, the class 5|N is nonempty, and none of its words is mechanical. A whole-height minimum in this class therefore admits no strictly decreasing same-type edge of the displayed form with gcd(C,D)=1. This disproves universal fixed-floor coverage of nonmechanical rational words by those edges; it does not assert an ordinary nonterminal cycle or refute a selector proved only for ordinary sources."
status: proved
tier: 0
depends_on: [L9696]
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T14:05:01Z
---

# L9695: arbitrarily high nonmechanical roots of coprime descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9695_high_denominator_class_roots/_proof|_proof]]: A denominator lattice supplies roots, and four independent adjacent switches populate a high nonmechanical divisor class.

***

The [_proof.md](_proof.md) separates the denominator invariant from the
nonempty-class construction. A real floor or a change of type does not
invalidate the denominator invariant, although either can change which
minima lie in the asserted coverage domain.

**Dependency role.**
[[theory/models_computation/L9696_word_level_relations/_index|L9696 supplies primitive mechanical coprimality and its exact repeated-word correction]].

**Standing.** Author-recorded tier 0. The root is defined by finite
minimization; the explicit switched word proves the class is nonempty
and is not claimed to be that root.

## Verification

The [[research/models_computation/native_offset_descent/closed_decoders/evidence/_index|exact modular-switch witness at type (7621,12079)]]
checks a common label floor greater than 100 without enumerating its
words or factoring its conductor.

## Roadmap

The fixed-floor obstruction is proved. It leaves source-dependent floors,
resonant transformations, cross-type coverage and genuinely ordinary-only
selectors outside its conclusion.
