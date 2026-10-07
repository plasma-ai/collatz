---
name: research/wall/foundations/solenoid_grade_blindness_l211/leads/nonsingular_category_twin_blindness
desc: |
  Open lead: negation is a Haar-preserving isometric homeomorphism
  of Z_2 conjugating the twins (odd x: 3(-x)+1 = -(3x-1)), so 3n+1
  and 3n-1 are isomorphic as topological, measured, nonsingular
  systems -- Hopf decomposition, Krieger type, Maharam extension,
  transfer-operator spectrum, entropy all twin-identical. Upgrades
  the grammar-scoped twin-blindness rows (L16, L143, L211, L48) to
  the full nonsingular category; the only asymmetric datum is the
  marked positive half-lattice.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T00:00:00Z
updated: 2026-10-07T20:57:33Z
---

# research/wall/foundations/solenoid_grade_blindness_l211/leads/nonsingular_category_twin_blindness

[[research/wall/foundations/solenoid_grade_blindness_l211/leads/_index|..]]

[[research/wall/foundations/solenoid_grade_blindness_l211/leads/nonsingular_category_twin_blindness/evidence/_index|evidence/]]: Machine leg for the negation-conjugacy discharge and the
filtered-rate extension: exact replay of phi T_+ = T_- phi on
integer orbits of both signs, the Haar cylinder bijection at
every level k <= 12, the recorded cycle transports, and the
filtered-return dichotomy legs (dense-return realization,
word-length wandering intervals, basis shear).

***

**Status: open.**

Negation phi(x) = -x is a Haar-preserving isometric homeomorphism
of Z_2, and it conjugates the twins exactly: for odd x,
3(-x) + 1 = -(3x - 1), and the even branch commutes with phi. So
the 3n+1 and 3n-1 systems are isomorphic as topological, measured,
and nonsingular systems -- one conjugacy, category-wide. Every
invariant of the nonsingular category is therefore twin-identical:
Hopf decomposition, conservativity, Krieger type, ratio sets, the
Maharam extension, exactness, transfer-operator spectrum, entropy.
Even the archimedean size cocycle is negation-invariant. The only
asymmetric datum in sight is which marked null half-lattice one
watches.

**What this upgrades.** The standing twin-blindness rows are each
scoped to one instrument grammar:
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]
(backward level systems),
[[theory/spine_potential/L143_negation_mirror_transfer/_index|L143]]
(certificate check sets), the host claim (solenoid-grade orbit
data), and
[[theory/models_computation/L48_b_blindness_theorem/_index|L48]] (the
survival word level). The one-line conjugacy upgrades all four at
once to the full nonsingular category, and permanently closes the
proposal family "compute a Krieger-type / ratio-set / Maharam
invariant to separate the twins" -- a family expensive to explore
and, at grammar scope alone, unfenced.

**Extension: filtered rates, not just invariants.** The closure above is
scoped to invariants of the nonsingular category; a FILTERED rate — an
essential return gap computed under a complexity filtration, such as the
exponent-box rate the
[[research/spine_potential/no_divergent_orbit_l529/leads/dissipative_skew_product_frame/_index|L529
skew-frame lead]]'s probe identifies with
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]]'s rungs — is not an
invariant (it depends on a chosen Z-basis of the slope lattice and on
the Lebesgue representative), so the conjugacy alone does not reach it,
and a generating-set-dependent rate could in principle have separated
the branch pairs where no invariant can. It cannot: on the
inverse-branch affine group, either a filtration's admissible
translations are dense at each admissible slope — and then the rate is
determined by the admissible slope set alone, translation-blind, so the
conjugacy-closed invariant data already covers it — or they are locally
finite (in particular for every word-length ball in the two branch
generators, which differ only in their translations), and then some
interval meets none of its images and NO finite uniform rate exists at
all (wandering-interval construction, certified in the L529 lead entry's
`evidence/main.py`). Either way no filtered Krieger rate on this group
is sign-sensitive: the closure extends from invariants to filtered
rates.

**Scope fence, load-bearing.** The conjugacy lives on the Z_2 and
solenoid completions, and the positive-integer half-lattice marking
is exactly what it does NOT preserve. That is the standing
attribution law of
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]
restated, never weakened: sign(x) and its product c*sign(x) with
the fiber label are oriented atoms, the product even though the
swap (c, x) -> (-c, -x) fixes it, so the sign survives precisely in
the marking the category forgets, and no conclusion of this entry
touches which half-lattice is marked.

**The conjugacy, written out.** Let Z_2 carry Haar measure mu and the
2-adic absolute value; let T_+ and T_- be the shortcut twins (x/2 on
evens; (3x+1)/2 and (3x-1)/2 on odds) and phi(x) = -x. (1) phi is an
isometry (|-1|_2 = 1), hence a homeomorphism, and is its own inverse.
(2) phi is a group automorphism of (Z_2, +), so it preserves Haar;
concretely it carries a + 2^k Z_2 onto -a + 2^k Z_2, of equal measure.
(3) phi preserves parity (2Z_2 is a subgroup). (4) The branches match up:
for even x both sides of phi T_+ = T_- phi equal -x/2; for odd x,
phi(T_+ x) = -(3x+1)/2 = (3(-x) - 1)/2 = T_-(phi x). So phi T_+ = T_- phi
on all of Z_2, and as an involution phi also conjugates T_- to T_+.
(5) phi is thus simultaneously a homeomorphism, a mu-preserving map, and
a conjugacy of the twins: the two systems are isomorphic as topological,
measure-preserving, and nonsingular systems, and every construction
functorial in that data is twin-identical — the closure this entry
records. The machine leg (`evidence/main.py`) replays the conjugacy
exactly: T_-^k(-n) = -T_+^k(n) on integer orbits of both signs with
parity preserved throughout, the cylinder bijection at every level
k <= 12, and the recorded cycle transports -5 <-> 5 (parity word 110)
and -17 <-> 17 (parity word 11110111000), letter-for-letter.

**Scope fence, load-bearing (restated at the discharge).**
phi(Z_{>=1}) = Z_{<=-1}: the marked positive half-lattice is the one
datum the conjugacy does not preserve —
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]'s attribution
law restated, never weakened. No conclusion of this entry touches which
half-lattice is marked, and no pointwise conclusion about positive
integers follows from any of it.
