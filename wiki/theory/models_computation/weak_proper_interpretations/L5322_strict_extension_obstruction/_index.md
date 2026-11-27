---
name: theory/models_computation/weak_proper_interpretations/L5322_strict_extension_obstruction
desc: "Strict increase under every binary extension is incompatible with literal Collatz weakness."
tags: []
sources: []
id: L5322
statement: |
  There is no finite real value V on binary words such that V(b(n))>=V(b(C(n))) for every n>=2 and V(wu)>V(w) for every binary word w and every nonempty binary word u. Here b omits the actual leading 1 and C is shortcut Collatz.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5322_strict_extension_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

## Proof

The exact path

    27,41,62,31,47,71,107,161,242,121,182,91,137,206,103,
    155,233,350,175,263,395,593,890,445

consists of shortcut steps. Its endpoint words satisfy b(445)=b(27)ttft.
Weakness gives V(b(27))>=V(b(445)), whereas strict extension growth gives
the reverse strict inequality.

In particular a positive definite norm readout H cannot simultaneously
satisfy weakness and A_f^T H A_f>=rho H, A_t^T H A_t>=rho H with rho>1
and nonzero initial state. This obstruction does not exclude
[[theory/models_computation/weak_proper_interpretations/L5315_block_norm_properness/_index|block expansion in a different form G]]; that criterion
establishes uniform properness without claiming strict extension growth
for the observed value. No infinite trajectory is inferred from the
finite path.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the argument below and its stated boundary hypotheses. No computation is a premise.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
