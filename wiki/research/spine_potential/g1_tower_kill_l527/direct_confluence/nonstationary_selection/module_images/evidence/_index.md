---
name: research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/evidence
desc: Recompute full contact completion, complete characters, integral phases and positive original-image witnesses.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T09:01:42Z
---

# research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/evidence

[[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/evidence/main.py|main.py]]: ...

***

This is the executable owner for
[[theory/g1_tower/L12405_full_contact_module_completion/_index|L12405's full module completion]],
[[theory/g1_tower/L12406_complete_character_height/_index|L12406's complete character certificates]], and
[[theory/g1_tower/L12407_positive_literal_image_certificate/_index|L12407's finite positive-image certificates and cycle controls]].
The general proofs are on those cards; the computation covers precisely
the finite examples in this subtree. All standing is author-recorded.

## Command and arithmetic

From the repository root run

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/evidence/main.py
```

The default run is complete. Allow several minutes and four GiB.
No Lean, network, held paper or private file is needed. All decisive
contact, divisibility, content, norm, phase, enumeration and bit-bound
checks use exact integers or rational numbers, with python-flint from
the repository environment. Floating logarithms in disposable output
are explanatory only. Failed obligations are fatal under python -O.

## Exact inputs and coverage

`assets/finite_cases.json` records the finite source parameters and
expected clauses. All are recomputed from the explicit word formulas.
`assets/positive_witnesses.json` holds seven entire integer coefficient
vectors and their primitive original images. The cycle parameters are
explicit in the entry point. The witnesses were produced by complete weighted lattice
reduction and selected using the seed-free tail certificate. The
checker reconstructs contacts and images by direct sums independently
of the reduction, checks the entire gcd, and then verifies values on
ordinary finite realizers. It also repeats the seed-free construction.

The run includes all four complete module/index comparisons, 168 small
full-character controls, three generic restriction examples, nine
coherent staircase classes, eleven reset or integer character classes,
nine geometric and three integer phase comparisons, four reset
short-span comparisons, seven positive witnesses and fresh selections,
three signed/quinary cycle controls, and six fixed-grade basis-row
failure or repair tests. Every claimed minimum requires a completed
search; a selected-subclass minimum is never the full-class minimum.
The unevaluated (589,1141) case is outside this domain.

The helpers under `util/` reuse the declared exact contact, saturation,
CVP and odd-dual routines from the parent nonstationary_selection,
complete_classes and direct_confluence evidence owners. `modules.py`
uses a triangular integer completion and independently compares the
result with saturated contact equations. `sources.py` constructs only
literal prefixes. `suppliers.py` receives no seed for construction or
selection. `classes.py` retains the full character, kernel and phase.
No helper reads a success cache. Disposable products go to ignored
output/. The checked inequalities prove no arbitrary-H1 height bound.
