---
name: theory/models_computation/L7707_automatic_finite_height_cut
title: "The finite-height part of an automatic Collatz comparison is sparse"
desc: "An automatic strict transitive all-edge comparison has a regular finite-height domain with a power saving in its integer count."
tags: []
sources: []
id: L7707
statement: "Let R be an irreflexive transitive synchronous relation on canonical least-significant-first positive binary words with fresh right padding, in the descent direction, containing (n,T(n)) for every n>1 under the halted shortcut 3x+1 map, including 2->1. The set A={x: {y:R(x,y)} is finite} is regular and satisfies #{x<=X:x in A}<=C X^alpha for some C>0 and 0<alpha<1 and all X>=1. It is exactly the set of elements with finite R-height. If R is well founded, its elements of ordinal height at least omega have natural density one."
status: proved
tier: 0
depends_on: ["L7701", "L7600"]
created: 2026-10-27T12:10:11Z
updated: 2026-12-04T02:10:50Z
---

# The finite-height part of an automatic Collatz comparison is sparse

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7707_automatic_finite_height_cut/_proof|_proof]]: Finite-fibre pumping and dense expanding cylinders exclude complete productive components of the height language.

***

Synchronous means that canonical least-significant-first binary words are
read together, with a fresh padding symbol after the shorter word ends.
This is the encoding used by the retained comparison construction. The
statement does not silently change the direction or placement of padding.
Finite height means a uniform finite
bound on lengths of strict descending chains from the element.

**Dependency roles.**
[[theory/models_computation/L7701_finite_fibre_length_obstruction/_index|The finite-fibre pumping bound]]
gives a uniform positive length distortion for finite fibres.
[[theory/models_computation/L7600_expanding_periodic_local_order/_index|Expanding periodic centres in every binary cylinder]]
supply arbitrarily long literal blocks on sufficiently large ordinary
integer representatives. The [proof](_proof.md) restates the exact fragments
used and derives the regular-language growth bound.

**Standing and verification.** Author-recorded proof, tier 0. No automatic
comparison is constructed, and no higher ordinal cut is classified.

## Roadmap

The necessary condition is closed at author standing. It prevents extracting
a finite longest-chain height from a hypothetical automatic certificate.
The [[research/models_computation/automatic_order_compatibility/_index|full comparison construction]]
remains open, including relations with genuinely ordinal height.

- [ ] The paragraph above calls the full comparison construction open,
  "including relations with genuinely ordinal height". That construction is
  excluded:
  [[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486 proves that no synchronous regular relation that is irreflexive and transitive contains every edge (n,T(n))]],
  in this claim's encoding among others and with no well-foundedness
  assumed, at author-recorded tier 0. So no relation meets this claim's
  hypotheses. A Roadmap that says so would close this.
