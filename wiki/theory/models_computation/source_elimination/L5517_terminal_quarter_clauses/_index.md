---
name: theory/models_computation/source_elimination/L5517_terminal_quarter_clauses
desc: "Two literal terminal quarter-companion clauses with unchanged original ranks, unequal clocks and odd meeting endpoints."
tags: []
sources: []
id: L5517
statement: "For the shortcut 3x+1 map, put U=3^J*w, n0=2^J*w-1 and p0=2^(J-2)*w-1, with positive w coprime to6. On U=37811 mod65536 and J>=14 the native fifteen-letter words EOEOOEEEEEOEEEO and EOEEOEOOOOEEOEE merge the heads U-1,U/9-1 at (3^5*U+19735)/32768, odd. On U=5709692851 mod2^34 and J>=15 the native thirty-three-letter words in the proof also merge those heads at an odd endpoint. In each case rho(p0)=rho(n0)/4, the original clocks are J+L and J-2+L, and no source rank falls below rho(n0) through the meeting. For k>=5, k=5 or11 mod18, the distinct original n=(2^(k+3)-4)/9-1 has rank R=n+1; the fifteen-letter clause on k=87509 or136661 mod147456 gives an eligible original p=2^(k-2)-1 at clocks k+18,k+13, without earlier source rank reduction. The thirty-three-letter clause similarly applies on k=8059355861 or33829159637 mod38654705664 at clocks k+36,k+31. The canonical fifteen-letter corrections preserve atom2^(-J)*w^(-2), boundary delta_n0-delta_p0, and have total weighted length below29/2048. These are guarded subfamilies, not a complete exit grammar."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:50:00Z
updated: 2026-10-28T04:57:54Z
---

# theory/models_computation/source_elimination/L5517_terminal_quarter_clauses

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5517_terminal_quarter_clauses/_proof|_proof]]: Exact quarter-head identities, native binary guards, canonical rank coefficients and ordinary-source compositions.

[[theory/models_computation/source_elimination/L5517_terminal_quarter_clauses/evidence/_index|evidence/]]: Exact native words, power guards and rank coefficients for both terminal quarter clauses.

***

The [proof](_proof.md) distinguishes the canonical head supplier's rank
from the smaller original rank in the ordinary-source composition.
Standing is author-recorded. The [evidence](evidence/_index.md) reconstructs
both affine identities, their native guards and the exact forward rank prices.

## Roadmap

The stated guarded clauses are closed at author scope. Their complements
remain part of the [[research/models_computation/recursive_source_guards/_coverage_compiler|global original-source coverage problem]].
The [[research/models_computation/recursive_source_guards/_native_steering_gap|native-gap analysis]]
gives an exact exit missed by a proposed finite return grammar. Arbitrary
finite corridors are available through
[[theory/models_computation/source_elimination/L5518_constructive_affine_corridors/_index|L5518]],
but actual coverage is a separate obligation.
