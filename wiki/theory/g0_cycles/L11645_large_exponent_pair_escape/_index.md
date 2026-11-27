---
name: theory/g0_cycles/L11645_large_exponent_pair_escape
desc: "Large source-selected dyadic exponents escape a native period-15 pair terminal."
tags: []
sources: []
id: L11645
statement: |
  At forcing d=2428309, let x_i be the phases, starting at the minimum, of the primitive word (1,2,1,2,1,2,2,1,1,2,2,2,1,1,3). The positive pair 2^1556*x_8+x_12 reaches a primitive period-5 cycle of maximum 121975829 after 4638 odd steps. The signed pair 2^3112*x_14-x_7 reaches the fixed point 186793 after 9014 odd steps. Both seeds have gcd 186793 with d and both target unit conductors are 13; both targets are non-distinguished and have lower original lexicographic rank than (15,134002709).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:44:08Z
---

# theory/g0_cycles/L11645_large_exponent_pair_escape

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11645_large_exponent_pair_escape/_proof|_proof]]: Large source-selected dyadic exponents escape a native period-15 pair terminal. Exact proof and finite verification scope.

***

**Statement.** At forcing d=2428309, let x_i be the phases, starting at the minimum, of the primitive word (1,2,1,2,1,2,2,1,1,2,2,2,1,1,3). The positive pair 2^1556*x_8+x_12 reaches a primitive period-5 cycle of maximum 121975829 after 4638 odd steps. The signed pair 2^3112*x_14-x_7 reaches the fixed point 186793 after 9014 odd steps. Both seeds have gcd 186793 with d and both target unit conductors are 13; both targets are non-distinguished and have lower original lexicographic rank than (15,134002709).

**Conventions.** T_d(x)=oddpart(3x+d). Unit conductor is the reduced common
denominator after dividing native states by d. Original rank uses actual
primitive odd period first and odd maximum second. Only x=d is distinguished.

**Standing.** Author-recorded finite computational proof, tier 0. No independent
review or Lean warrant is claimed. Read [_proof.md](_proof.md).

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_coupling/evidence/pair_seeds.py`.

The [[research/g0_cycles/nonaffine_words/source_coupling/pair_selection|source-selection analysis]]
explains the consequence for native pair reconstruction and the remaining
ordinary coverage gap. This result does not settle L526.

## Roadmap

The stated finite result is complete at author standing. Uniform ordinary
source selection remains open in the linked research.
