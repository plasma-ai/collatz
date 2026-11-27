---
name: theory/models_computation/L9484_periodic_invariant_units
title: "Infinite ultimately periodic invariants contain every ternary unit"
desc: |
  Any infinite ultimately periodic forward-invariant subset of the positive
  integers contains every integer coprime to three. Thus an infinite
  invariant separating 62 from 41 must be genuinely nonperiodic.
tags: []
sources: []
id: L9484
statement: |
  Let V be an infinite subset of the positive integers whose membership is
  ultimately periodic, and suppose T(V minus {1}) is contained in V for
  the halted shortcut map T(n)=n/2 on even n and T(n)=(3n+1)/2 on odd
  n>1. Then V contains every positive n not divisible by 3. Consequently
  no infinite ultimately periodic forward invariant contains 62 while
  excluding 41. The infinitude hypothesis is essential, and the result
  does not exclude arbitrary binary regular languages.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# Infinite ultimately periodic invariants contain every ternary unit

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9484_periodic_invariant_units/_proof|_proof]]: Halting-safe affine images remove the binary part of a period; a finite affine action then fills every unit residue.

***

Ultimately periodic means that there are q>=1 and N such that membership
of n>=N depends only on n modulo q. Binary regular sets need not have this
property. The finite invariant {1,2} shows why infinitude is required.

For the
[[research/models_computation/automatic_order_exploration/_index|automatic-order construction]],
the result rules out infinite invariants specified by finitely many residue
classes with finitely many exceptions as separators of 41->62. Saturation
under doubling makes every nonempty invariant infinite, so the same exclusion
applies to every ultimately periodic saturated separator.

The
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|finite dyadic-ray cut obstruction]]
separately excludes the synchronous strict comparison needed after selecting
invariants, on all positive integers or on the complement of a saturated
separator, which omits the ternary unit 41. These restrictions do not provide
convergence for the inputs outside a constructed invariant.

**Standing and verification.** [The proof](_proof.md) is elementary and
author-recorded, tier 0, without an independent review or Lean warrant. It
has no computational or external mathematical premise.

## Roadmap

The stated periodicity obstruction is closed at author-recorded standing.
The existence of a regular separator with unbounded odd-step height remains
open.
