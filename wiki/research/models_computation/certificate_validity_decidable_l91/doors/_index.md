---
name: research/models_computation/certificate_validity_decidable_l91/doors
desc: |
  Doors of L91: the walled closure one-liner (impossible by
  part (i) — the violating set is not regular), the dormant
  Parikh/semilinear route (sound in outline, strictly dominated by
  the self-contained cycle-reduction proof), and the walled
  refutation program against the decision procedure (dual
  independent deciders, witness re-verification, exact-length
  sweeps, adversarial edge families — all agreeing with the
  theorem).
tags: []
sources: []
created: 2026-07-23T17:14:29Z
updated: 2026-10-07T21:23:57Z
---

# research/models_computation/certificate_validity_decidable_l91/doors

[[research/models_computation/certificate_validity_decidable_l91/_index|..]]

[[research/models_computation/certificate_validity_decidable_l91/doors/closure_one_liner/_index|closure_one_liner/]]: Walled door: decide family validity by the classical closure
one-liner — intersect the family with the violating set and test
emptiness. Impossible by the claim's own part (i): neither the
valid-word language nor the violating set V_m is regular, so
there is no regular object to intersect with. The wall is what
makes part (ii)'s bespoke procedure necessary rather than
convenient.

[[research/models_computation/certificate_validity_decidable_l91/doors/parikh_semilinear/_index|parikh_semilinear/]]: Dormant door: decide family validity through Parikh's theorem —
the image {(a, n)} of the family's words is effectively
semilinear, and violation is a comparison of m^a against 2^n over
that image. Sound in outline, but wholly superseded: the
cycle-reduction proof needs no semilinear machinery and yields
the witness bound and the implemented procedure directly. Nobody
needs to push this door.

[[research/models_computation/certificate_validity_decidable_l91/doors/refute_validity_decision/_index|refute_validity_decision/]]: Walled door: the refutation program against the cycle-reduction
theorem and its procedure — dual independent deciders on seeded
fuzz, from-scratch witness re-verification, exact-length sweeps
to length 20 behind every VALID verdict, and adversarial
families at each edge of the case analysis (near-critical
cycles by log2(3), the 95-length pump, the q - 1 boundary,
pure-cycle and empty-word acceptors). Walled by the complete
minimal-word case analysis; every attack agrees with the
theorem.

***

Three doors, all terminal in different senses: an impossibility
(the closure shortcut), a superseded sound route (Parikh), and an
executed refutation program (the refute_validity_decision door) — see
each door for the honest judgment.
