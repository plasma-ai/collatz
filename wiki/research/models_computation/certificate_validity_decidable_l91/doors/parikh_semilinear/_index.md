---
name: research/models_computation/certificate_validity_decidable_l91/doors/parikh_semilinear
desc: |
  Dormant door: decide family validity through Parikh's theorem —
  the image {(a, n)} of the family's words is effectively
  semilinear, and violation is a comparison of m^a against 2^n over
  that image. Sound in outline, but wholly superseded: the
  cycle-reduction proof needs no semilinear machinery and yields
  the witness bound and the implemented procedure directly. Nobody
  needs to push this door.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T21:09:46Z
---

# research/models_computation/certificate_validity_decidable_l91/doors/parikh_semilinear

[[research/models_computation/certificate_validity_decidable_l91/doors/_index|..]]

***

**Dormant** (superseded — nothing wrong with the route, but
the claim's [_proof](../../../../../theory/models_computation/L91_certificate_validity_decidable/_proof.md) discharges everything it would
deliver, with less machinery and a better witness).

**The approach.** By Parikh's theorem the set of pairs
(a, n) = (ones, length) realized by the family's accepted words is
an effectively computable semilinear set (a finite union of linear
sets with base and period vectors read off the automaton). Family
validity then reduces to: does any realized pair satisfy
m^a >= 2^n? Over each linear set this is a question about an
exponential inequality along finitely many integer rays, decidable
by exact comparison of growth rates along the period vectors.

**Why it is dormant, not open.** The route is sound in outline but
was never carried past a sketch, and there is no reason to carry
it: the cycle-reduction theorem proves the same decidability
self-contained — violation iff a short accepting path violates or a
trimmed cycle expands — and delivers, at the same time, the
polynomial procedure, the explicit witness of the pumped form
e c^t x, and the exact-arithmetic implementation the evidence runs.
A completed Parikh route would still owe the witness extraction
(semilinear membership gives a pair, not an accepted word) and the
complexity analysis (the textbook construction of the semilinear
description is not polynomial in the automaton's size, so a
polynomial bound needs a separate argument). The door stays on the page because the ray
picture is the right INTUITION for part (ii) — cycles are the
period vectors, and expanding cycles are the rays along which the
inequality eventually flips — but as a proof strategy it is
strictly dominated.
