---
name: theory/g0_cycles/shifted_gcd/L11909_short_square_payment
title: "L11909: A proper-square payment retaining ordinary closure"
desc: "Two consecutive copies of a proper reference force a nonzero full-modulus numerator and an exponential phase-height payment."
tags: []
sources: []
id: L11909
statement: "For either C=K or C=K/5 in L11906, let an ordinary primitive positive closed itinerary have least period m. If VV with t=length(V)<m starts at its phase z, then D_V*z-C*S_V is a nonzero integer divisible by 2*3^266*Q_V^2. Consequently z+C*t >= 2*3^266*(2^422/beta)^t > 2^(422+421*t). No existence of such a square at a sufficiently small phase is asserted."
status: proved
tier: 0
depends_on: ["L11906"]
created: 2026-10-29T07:59:09Z
updated: 2026-10-29T07:59:09Z
---

# L11909: A proper-square payment retaining ordinary closure

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11909_short_square_payment/_proof|_proof]]: A shorter periodic reference supplies a nonzero ordinary multiple of the complete two-copy context modulus.

***

The [proof](_proof.md) keeps the closing denominator-one case by using
a genuinely shorter reference. Equality of the numerator to zero would
force a smaller period, which is excluded by t<m.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906 supplies exact full-context residues and deterministic ordinary itineraries]].

**Standing.** Author-recorded, tier 0. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/failed_suppliers|minimum-only selection counterexample and its all-phase repair]]
explain the scope of this payment.

## Roadmap

The stated payment is complete. The universal height-based supplier fails
by [[theory/g0_cycles/shifted_gcd/L11907_geometric_matching_counterfamily/_index|L11907 for complete nonordinary words]]; retaining
actual ordinary source arithmetic is still necessary.
