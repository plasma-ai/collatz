---
name: research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/evidence
desc: "Reproducible exact witnesses, complete fixed-input decisions and native controls for the closed-source image constructions."
tags: []
sources: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T04:23:05Z
---

# research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/evidence

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/evidence/main.py
```

The entry point uses `tools.Checker` and optimization-immune explicit guards.
Default and `--quick` have identical full finite coverage. Python integers,
`fractions.Fraction`, and the repository's SymPy are the arithmetic model;
floating values are display only. Runtime is several minutes, with less than
four GiB memory. Every failed check exits nonzero. No Lean build, external
service, local workspace path or cached success is required.

## Exact retained inputs

`assets/rank_two_witness.json` stores the actual integral circulation and all
rows for the long first source. `assets/shift_saturation.json` stores the five
native-saturation bases, their rational generator expressions, full windows,
paid intervals and two expanded integral witnesses each. These are raw finite
witnesses selected by exact arithmetic and replayed independently of their
discovery routines, by the same author; they are not independent reviews.

`assets/shift_templates.json` declares the five coefficient filters and their
full common windows. `assets/ordered_core_rooted.json` and
`assets/ordered_core_short.json` retain exact token boundaries and source
rotations for all five minimum-rooted core covers. The replay reconstructs
every token and both cyclic ends.

The source words and all native controls are consumed from the existing
`wiki/research/g0_cycles/cyclic_lag_minors/height_rotation/evidence/assets/sources.json`.
The shared neighboring corpus helpers are loaded by repository-relative paths.
In particular the helpers in the `source_nonvanishing` and parent residue
circuit evidence owners supply native rows and graph bases; this owner does
not silently change their input conventions.

## Checked clauses

The entry point replays the raw witnesses, decides all eight rank-one odd
pairs, checks the local zero-set and clearing counterexamples, and recomputes
the five broader forms plus all native controls. It verifies the exact
small-prime-power witnesses and signed-distribution domains, conditional
logarithm/floor-sum height certificates, 726 direct prefix-DP comparisons,
the five core decompositions, the symbolic and literal rational cover
obstructions, the splice identities and the palette/context controls.

It also checks 2500 independent small affine-box cases, the capped-solver
counterexample and a large thin negative instance; 24947 constructed strict
divisor-bound cases; all prescribed parallel quotients; exactly the declared
200-pair long-source recheck; five cyclic-filter gcd certificates and nine
shifts each; all one-parameter repair coefficients via determinant divisors;
the five complete homogeneous decisions and 1000 independent small lattice
comparisons; all 155 native saturation cases; and the coefficient-dependent
index guard. The five full homogeneous witnesses are replayed without running
the search or relying on its Hermite basis computation.

All products and per-leg diagnostic transcripts go to ignored `output/`.
The probes recompute prerequisite output before consuming it in the same run;
those products are never substituted for the required retained assets.
The main driver runs fresh interpreters to isolate the monkey-patched bounded
discovery comparison from the exact decision routines. The helper's legacy
radius cap is retained only as a specifically refuted comparison and as a
positive-witness discovery aid, never as a negative certificate.

## Limitations

These finite checks do not prove that every positive closed source admits a
useful context, filter or block cover. The uniform implications are the written
proofs of L2992--L2996 at their explicit hypotheses. The numerical core
exclusions assume the stated H and V premises; their upstream proofs and
published computation are not reverified here. The enormous mechanical
families are checked through their exact floor-formula and affine reductions,
not materialized or represented as an exhaustive word census.
