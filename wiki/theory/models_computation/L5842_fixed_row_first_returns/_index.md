---
name: theory/models_computation/L5842_fixed_row_first_returns
desc: "Exact two-row returns and bounds through ten raw rows."
tags: []
sources: []
id: L5842
statement: |
  For the literal S boundary grammar, a first return to the starting rough unit through
  exactly two raw rows, with arbitrary intervening packet length, starts precisely at
  7, 33, 42, 78 or 186. More generally every same-unit first return through at most ten
  raw rows strictly lowers W=2L+3K, except those starting at 3, 7, 15 and 51.
  The global finite reductions use the explicit published Matveev corollary stated
  in the proof. The ten-row conclusion also uses the retained exhaustive census.
  No return existence or uniform bound on the number of rows is asserted.
status: proved
tier: 0
depends_on: [L5840]
created: 2026-10-27T22:57:11Z
updated: 2026-10-27T22:57:11Z
---

# theory/models_computation/L5842_fixed_row_first_returns

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5842_fixed_row_first_returns/_proof|_proof]]: Uncancelled excursion identities, certified logarithm bounds and exhaustive fixed-row reductions.

[[theory/models_computation/L5842_fixed_row_first_returns/evidence/_index|evidence/]]: Exact reproducible checks for L5842, with their stated finite scope.

***

For the literal S boundary grammar, a first return to the starting rough unit through
exactly two raw rows, with arbitrary intervening packet length, starts precisely at
7, 33, 42, 78 or 186. More generally every same-unit first return through at most ten
raw rows strictly lowers W=2L+3K, except those starting at 3, 7, 15 and 51.
The global finite reductions use the explicit published Matveev corollary stated
in the proof. The ten-row conclusion also uses the retained exhaustive census.
No return existence or uniform bound on the number of rows is asserted.

[[theory/models_computation/L5842_fixed_row_first_returns/_proof|The proof gives the complete scope and deductions]].

**Dependency roles.** [[theory/models_computation/L5840_rough_unit_boundary_grammar/_index|L5840 supplies the exact canonical normalization and boundary offsets]].

[[theory/models_computation/_index|The models and computation chapter frames the literal integer grammar]].

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/_index|The head-compiler sketch identifies the remaining occurrence and outer-termination gap]].

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is claimed.
The finite evidence is described in [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/evidence/_index|the shared evidence contract]].

```sh
uv run --no-sync python wiki/theory/models_computation/L5842_fixed_row_first_returns/evidence/main.py
```

## Roadmap

The stated local result is proved. Universal original-preserving capture remains open.
