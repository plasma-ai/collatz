---
name: research/models_computation/denominator_realization_l108/doors
desc: |
  Doors of L108: the walled adversarial re-verification program
  (independent denominator arithmetic, two-directional
  admissible-set enumeration, below-floor witness hunts, lattice
  and coverage batteries, the (iii-c) scope probe), the dormant
  boundary-strip characterization program, and the dormant
  generalized-word-class interface watch on (iv-b).
tags: []
sources: []
created: 2026-07-23T17:26:33Z
updated: 2026-10-07T21:25:01Z
---

# research/models_computation/denominator_realization_l108/doors

[[research/models_computation/denominator_realization_l108/_index|..]]

[[research/models_computation/denominator_realization_l108/doors/boundary_strip_structure/_index|boundary_strip_structure/]]: Dormant door: characterize the boundary strip (j < s or a < t)
exactly. The claim carves it out — the strip contributes at most
finitely many extra residues per M, computable per instance, with
no rigidity and no pumping (a class can be met exactly once
there). A closed-form description of the strip residues and of
which classes are strip-only would sharpen (ii)/(iii) into a
statement about ALL valid pairs; no consumer needs it.

[[research/models_computation/denominator_realization_l108/doors/generalized_word_classes/_index|generalized_word_classes/]]: Dormant door: the one interface assumption. (iv-b) consumes the
certificate-word definition as an interface — a word is a parity
PREFIX of the covered integer's orbit with the exact validity
inequality 3^(a_p) < 2^|p|. If a consumer generalizes the word
class (non-prefix words, relaxed validity, richer alphabets),
(iv-b) must be re-derived against the generalized definition;
(i)-(iii) are class-independent and survive any such change.

[[research/models_computation/denominator_realization_l108/doors/refute_the_realization/_index|refute_the_realization/]]: Walled door: the adversarial re-verification program against
L108 — independent re-implementation of the denominator
arithmetic, two-directional admissible-set enumeration (M <= 64
plus spot moduli to 256), exact below-floor failure enumeration
with witnesses, lattice purity/pump/window attacks including the
floor-necessity witness, coverage sweeps, and the
consequence-sentence scope probe that produced the past-floor
restriction in (iii-c). Walled by the finite exactness of every
check.

***

Three doors stand. The adversarial re-verification program is
walled: every check is a finite exact computation, every check
against the claim's stated scope passed, and the program's one
finding (a class met exactly once, at a below-floor point) is the
past-floor restriction that (iii) carries. The
boundary-strip characterization and the generalized-word-class
interface watch are dormant -- the first is a sharpening no consumer
needs, the second is a re-derivation trigger that fires only if the
certificate-word class changes.
