---
name: theory/g1_tower/L10461_polynomial_selected_character_transference
title: A linear rank bound for a specified finite character
desc: Gaussian summation bounds the product of a selected primal minimum and its specified dual-coset distance linearly in lattice rank.
id: L10461
statement: |
  Let Lambda be a rank-r Euclidean lattice in its real span, r>=1, and let
  h:Lambda -> Z/m be a nonzero homomorphism, m>=2. Put mu=min{||v||_2:
  v in Lambda, h(v)!=0} and delta=min{||w||_2: <w,v>=h(v)/m modulo Z
  for every v in Lambda}. Then 1/m<=mu*delta<=(r ln(2)+2 ln(3))/pi.
  For m=3 the upper numerator can be replaced by r ln(2)+2 ln(5/2).
  If Lambda lies in R^U and mu_1 uses the ambient l1 norm, then
  1/(m delta)<=mu_1<=sqrt(U)(r ln(2)+2 ln(3))/(pi delta).
  The coset is the one specified by h, not the entire dual lattice.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:15:00Z
updated: 2026-11-26T21:53:56Z
---

# A linear rank bound for a specified finite character

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10461_polynomial_selected_character_transference/_proof|_proof]]: Dual Gaussian identities and two tail estimates give a polynomial transference factor without a whole-dual minimum hypothesis.

***

The [Gaussian proof](_proof.md) replaces an exponential rank loss by a
linear one. It permits arbitrary fixed coordinate weights by applying it
to the resulting Euclidean lattice. It does not replace an actual image
lattice by its saturation or discard its specialization index.

**Standing.** Author-recorded proof, tier 0; no independent review or claim
of priority. The proof includes the Gaussian identities it uses. The
[[theory/g1_tower/L10457_selected_character_transference/_index|separation of a selected coset from the whole dual]]
remains essential; the older upper bound is valid but weaker.

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/selected_source_characters|original-source application]]
states the literal distance estimate still needed. This theorem supplies
no such estimate and proves no Collatz exclusion.

## Roadmap

The stated transference inequality is closed at author standing. The
source-specific selected price remains open.
