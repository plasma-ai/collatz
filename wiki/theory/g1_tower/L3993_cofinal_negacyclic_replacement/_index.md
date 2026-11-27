---
name: theory/g1_tower/L3993_cofinal_negacyclic_replacement
desc: "Negacyclic inversion and multiplicity descent give cofinal complete ternary replacement at aligned singular windows."
tags: []
sources: []
id: L3993
statement: |
  For the complete critical TM source and weighted inverse loss mu of L3991,
  let B=2^m, d=2B, b=2B+1. Infinitely many even m>=4 have the
  explicit limiting border R_B invertible modulo three. On this selection,
  mu(d,b)<=12B+44<10b-3, so the entire original pencil has
  k3=-53d(b+d-1)+v3(det M), uniquely at its constant coefficient.
  More generally, for dyadic B>=8, inverse loss e_B<6 of R_B implies
  mu(d,b)<=12B+44+e_B. The universal e_B<6 assertion is false:
  m=46 and 50 have Smith valuations (0,0,5,11) and (0,0,3,6).
  No all-window inverse bound, source-content estimate or L527 conclusion
  is asserted.
status: proved
tier: 0
depends_on: [L3991]
created: 2026-10-29T10:20:00Z
updated: 2026-10-29T10:39:08Z
---

# theory/g1_tower/L3993_cofinal_negacyclic_replacement

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3993_cofinal_negacyclic_replacement/_proof|_proof]]: Exact signed inverse, paid four-dimensional border and cofinal unit selection by root multiplicity.

[[theory/g1_tower/L3993_cofinal_negacyclic_replacement/evidence/_index|evidence/]]: Rebuild signed inverses, cofinal-selection identities, both loss-four controls, and the loss-eleven witness.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) supplies an
infinite selection by polynomial root multiplicity, not by extrapolating
finite losses. The complete original head remains 5(35+27X)/448.

**Dependency roles.** [[theory/g1_tower/L3991_four_mode_coefficient_replacement/_index|L3991 supplies the exact four-mode recurrence, weighted inverse criterion and coefficientwise replacement]].

The [evidence](evidence/_index.md) reconstructs the signed inverse,
both positive-loss controls, the two high-loss border witnesses and the
reciprocity/multiplicity identities. These are author checks only.

[[theory/g1_tower/L3994_aligned_critical_full_content_loss/_index|The same selected pencils have negative primitive gain even after every coefficient gcd is divided]].
The cofinal inverse result therefore settles a specified coefficient
input, while the corresponding price calculation limits its use.

## Roadmap

The stated selection and conditional bound have no open proof step.
Other starts and macro-patterns, singular derivative placements and
the arbitrary-H1 supplier remain separate. A general inverse theorem
must retain the positive losses and actual non-Hankel complements.
