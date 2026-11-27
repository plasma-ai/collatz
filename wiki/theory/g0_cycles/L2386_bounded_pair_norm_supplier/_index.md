---
name: theory/g0_cycles/L2386_bounded_pair_norm_supplier
desc: "A bounded smooth-weight pair supplier fails on a primitive large-minimum coprime rational word."
tags: []
sources: []
id: L2386
statement: |
  For every primitive positive rational 3x+1 cycle with coprime odd totals
  K,A, A<2K, minimum at least 3 and at least two fine-clock half phases,
  there exist distinct half phases i,j and integers u,v with |u|,|v|<=8
  such that Gamma=2^u*3^v*S_i-S_j is nonzero and J_6(N(Gamma))<1,
  where S is the quadratic half coordinate and J_6 removes all powers
  of two and three from the absolute rational norm.
status: refuted
tier: 0
depends_on: [L2380]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:06:20Z
---

# theory/g0_cycles/L2386_bounded_pair_norm_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2386_bounded_pair_norm_supplier/_refutation|_refutation]]: A bounded smooth-weight pair supplier fails on a primitive large-minimum coprime rational word. Argument and exact scope.

***

The quantified rational supplier is false. The witness has totals (41,65)
and minimum greater than 388. This refutes neither unbounded weights nor
operations conditioned on a full ordinary source.

**Dependency role.** [[theory/g0_cycles/L2380_quadratic_half_clock/_index|L2380 defines the tested fine-clock coordinates]].
The [[research/g0_cycles/primitive_parity_bridge/norm_selection|norm-selection analysis]] gives successful
three-phase and offset repairs on the same word.

**Standing.** Author-recorded refutation, tier 0. No independent verification or Lean warrant is claimed.

**Verification.** Read [_refutation.md](_refutation.md). Run `uv run --no-sync python -O wiki/research/g0_cycles/primitive_parity_bridge/evidence/main.py` from the repository root. The [[research/g0_cycles/primitive_parity_bridge/evidence/_index|exact evidence]] states its finite domain and limitations.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/primitive_parity_bridge/_index|parity-bridge sketch]] retains the missing uniform ordinary-source implication.
