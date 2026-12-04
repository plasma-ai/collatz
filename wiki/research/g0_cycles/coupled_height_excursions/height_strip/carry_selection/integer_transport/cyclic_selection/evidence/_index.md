---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/evidence
desc: "Exact replay of complete literal strips, widened carries, source controls, all-shorter cell bounds, affine roots and cyclic normalization."
tags: []
sources: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T07:29:22Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```bash
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/evidence/main.py
```

The full check uses arbitrary-precision integers and Fraction arithmetic.
It usually takes seconds. The accepted --quick option keeps the full scope.
The entry point uses the shared Checker; internal failed obligations raise
explicitly, so optimization cannot erase the checks. No network, Lean,
private paths, discovery state or cached success is required.

## Inputs and dependencies

The enclosing integer_transport/evidence assets modular_transport.json and
transport_continuation.json supply the named source words. Their exact
profile constructors are in that owner's util/model.py. The two complete
half-cell source words and values come from L2113's evidence/assets/controls.json.
The local assets/overhang_sources.json holds nine explicit exponent words
and their actual forcing and minimum. These words can be reproduced by
literal iteration from the stated minimum; every required source property
is reconstructed before use. No source census is rerun or claimed complete.

## Checked clauses

- cycle_cells reproduces L2113's exact two empty target cells and their
  source properties, a positive target cell, and three empty unit cells.
- literal_composition enumerates every integer entrance in nine source
  strips, compresses zero blocks, and checks all target and carry seams.
  An independent legal-height enumeration confirms all 107 occupied targets.
- overhang reconstructs the nine exact source inputs, decides every coprime
  half target at their totals, and checks the least width and scaled carry
  seams. It also compares every widened local branch cylinder with direct
  iteration on the ordinary local example.
- shorter_cells covers all 484 size-compatible cells for periods below 50
  at forcing 251 and checks the explicit period-40 and period-19 witnesses.
- controls checks every named conductor defect, L1078's discrete endpoint
  obstruction, and the literal negative-forcing and multiplier-five cycles.
- affine_roots decides all rotations of seventeen source roots, checks seven
  complete small decoder languages, and reconstructs all 107 translated roots.
- normalization checks positivity, the decreasing integer potential, opposite
  update orders, full U seams, and the exact unit operation counterexamples.
- simultaneous enumerates every state in the stable-power entrance bounds,
  checks all 62 accepted targets against complete composition, and verifies
  both the simultaneous unit repair and the sign/multiplier controls.
- cut_coupling checks the exact rotating half numerators and S/U identities
  at every phase of 16 retained sources, the complete three small legal cells,
  all six comparison doubles, seven strict smooth cuts and the three literal
  context-width certificates. Its finite statements are on the
  [cut-coupling page](../cut_coupling.md); it uses no additional source census.

Modules run in that order. All output consumed by another module is
regenerated during the same invocation. Disposable JSON and the transcript
go only under ignored output/. Successful logs are never evidence inputs.
The checks substantiate the finite domains and explicit witnesses, not the
unproved universal ordinary-source selector or an independent verification
tier. The proofs and finite reductions remain on the owning mathematical
pages.
