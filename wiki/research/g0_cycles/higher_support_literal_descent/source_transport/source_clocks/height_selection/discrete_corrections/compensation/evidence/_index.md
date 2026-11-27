---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/evidence
desc: "Exact regeneration, complete declared finite censuses and separate scalar replay for cyclotomic compensation and integer source-clock tubes."
tags: []
sources: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/evidence

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/evidence/main.py|main.py]]: ...

***

Run the full check from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/evidence/main.py
```

The deterministic run uses Python integers, `fractions.Fraction`, installed
SymPy and the repository `Checker`/`evidence_parser`. It typically takes
tens of seconds on one core. There is no quick subset. An optional
`--outdir` selects disposable working storage; the default is ignored
`output/`. Each invocation creates fresh temporary products, never
accepts cached success, and propagates every failed obligation as a
nonzero exit, including under optimization.

Exact words and finite domains are constants in `util/`. The accepted
literal inputs in `assets/witnesses.json` include the shared-prime
example, complete 193 source and target words and roots, the six native
kernel-source inputs, retained four-phase relation, both sharp tube
certificates and the normalized sign-gap traces. They were obtained by
the declared exact searches and are now read by the separate scalar
replay. Their role is mathematical input, not a success manifest.

| Program under util/ | Checked finite domain and obligations |
| --- | --- |
| cyclotomic_checks | Exact shared-factor witness; three marked joint-distribution slices; all cyclic anchors for disjoint paired swaps in(10,20),(12,20),(14,24). |
| compensation_search | Whole primitive-part common-height censuses in(6,12),(6,18),(9,18),(12,24); all marked3-to6-arc permutations; regeneration of the six ranked inputs; all binary profiles and named controls. |
| block_repairs | Every cyclic four-block reordering for the six sources, normalized edge-pruned heights 0..2, native and signed controls, retained115-target prime test, exact four-phase return. |
| three_blocks | All 11626 triples in the five stated equal-block slices;4450 words in five full-D identity slices, including shared factors. |
| ray_rounding | Every rational parameter event in theta[0,3] for the named inputs and[0,7] for native 347; exact valuations and cyclic equations. |
| integer_tubes | Native347 lower census below 3397 at counts(17,27); all 17 aligned tube radii; complete cap 3 integer-clock seed ranges for twelve positive controls and exact negative conjugates. |
| tube_bounds | Complete native 13 slice census through phase bound26156 at presented counts(15,24), all lower-class alignments, an independent exact interval-radius calculation, and normalized unit sign-gap traces. |

The entry point separately walks the retained literal source and target
words from their supplied roots, checking all phases, the seam and
primitive phase rank. It recomputes the four-phase relation and the two
tube clocks independently of the search routines. Named checks pin the
declared finite counts and witness properties, not byte hashes.

The proof of each infinite algebraic clause is on its claim page.
Finite searches establish only their stated scopes. The all-scale
native obstructions additionally use the complete cycle census,
uniqueness of a normalized clock for each alignment, and the proved
fact that dyadic rescaling cannot improve radius. Nothing here proves
ordinary-unit nonemptiness or confers an independent verification tier.
