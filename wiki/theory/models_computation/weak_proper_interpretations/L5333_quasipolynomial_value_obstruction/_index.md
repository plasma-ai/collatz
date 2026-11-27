---
name: theory/models_computation/weak_proper_interpretations/L5333_quasipolynomial_value_obstruction
desc: "A proper quasipolynomial of the represented positive integer cannot be weak for shortcut Collatz."
tags: []
sources: []
id: L5333
statement: |
  For any positive integer p and real polynomials P_0,...,P_(p-1), the value W(n)=P_(n mod p)(n) cannot both tend to positive infinity and satisfy W(n)>=W((3n+1)/2) for every odd n>=3.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:45:00Z
updated: 2026-10-26T21:56:18Z
---

# theory/models_computation/weak_proper_interpretations/L5333_quasipolynomial_value_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

## Proof

Properness along n congruent to -1 modulo p forces P_(p-1) to have
positive degree D and positive leading coefficient. For positive j take
n=2pj-1. Its odd shortcut image is 3pj-1, and both numbers lie in that
same residue class. The leading term of

    P_(p-1)(2pj-1)-P_(p-1)(3pj-1)

is a positive constant times (2^D-3^D)j^D, which is strictly negative.
For sufficiently large j the required weak comparison fails. This uses
one finite positive integer for each comparison, not an infinite orbit.

## Scope

This excludes the stated exact quasipolynomial class. It does not exclude
arbitrary binary regular functions, length-weighted profiles, or sums of
functions outside this class. For 3x-1 use n=2pj+1 and its image 3pj+1
in the residue class 1 modulo p. Bounded cycles remain allowed.


## Standing and verification

Author-recorded, tier 0. No independent whole-statement verification is claimed.
The proof is given here; no numerical search is a premise.

## Roadmap

The stated result has no remaining gap. The construction needed for the
[[research/models_computation/weak_proper_interpretations/_index|whole boundedness sketch]] remains open.
