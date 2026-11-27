---
name: theory/g1_tower/L3994_aligned_critical_full_content_loss
desc: "The aligned critical family has exact binary precision and a negative full primitive price on its cofinal ternary selection."
tags: []
sources: []
id: L3994
statement: |
  For the complete critical TM pencil D_(N,a) of L3981, let B=2^m
  with even m>=2, N=2B and a=N+1. Its actual source determinant is
  nonzero and, after full primitive division, H=v2(P(xi)) equals
  (260/3)N^3+(283/2)N^2-(5/3)N-18. The normalized complete tail
  determinant has valuation 30B^2-12B-18. On the infinite even-level
  selection of L3993, the fully primitive polynomial satisfies
  H-log2||P||_1 < -(44/3)N^3+(191/2)N^2+(487/12)N-18 < 0.
  The bound allows every six-free coefficient gcd. It excludes positive
  gain from this selected family, not the TM source, other starts or L527.
status: proved
tier: 0
depends_on: [L3981, L3991, L3993]
created: 2026-10-29T10:20:00Z
updated: 2026-10-29T10:39:08Z
---

# theory/g1_tower/L3994_aligned_critical_full_content_loss

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3994_aligned_critical_full_content_loss/_proof|_proof]]: Paid two-mode binary replacement and a full-content exclusion from the surviving leading three-power.

[[theory/g1_tower/L3994_aligned_critical_full_content_loss/evidence/_index|evidence/]]: Check the singular binary face, its exact two-mode repair and complete literal tail valuations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) repairs a
singular binary leading face using both signed modes before comparing
the surviving leading power of three with the exact source precision.

**Dependency roles.** [[theory/g1_tower/L3981_two_prime_complete_price/_index|L3981 supplies the complete source and primitive-pencil normalization]].
[[theory/g1_tower/L3991_four_mode_coefficient_replacement/_index|L3991 supplies coefficient replacement and the ordinary-height bound]].
[[theory/g1_tower/L3993_cofinal_negacyclic_replacement/_index|L3993 supplies the cofinal ternary selection and negacyclic inverse polynomials]].

The [evidence](evidence/_index.md) checks exact rational borders and
direct determinants, and independently sums the normalized literal
tail terms. It supplies finite checks of the written proof only.

## Roadmap

The stated family exclusion has no open proof step. The a=1 critical
selection in L3983, other starts, growing derivatives, independent
prime shifts and the arbitrary-H1 supplier are not excluded here.
