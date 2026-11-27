---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/ps_barrier_verification/evidence
desc: Frozen mathematical inputs, selected author reproduction and independent exact checks for the conditional L2320 review.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:44:27Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/ps_barrier_verification/evidence

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/ps_barrier_verification/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/ps_barrier_verification/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/ps_barrier_verification/evidence/main.py
```

The driver needs the installed repository tools and `gmpy2`, takes a few
minutes, and stays below 2 GiB resident in the examined run. Every failed
obligation exits nonzero under `python -O`. Its default is the complete
coverage described here. `--work-dir PATH` relocates reconstructed inputs
and disposable output; otherwise they are under ignored `output/`.

`assets/frozen/MANIFEST.json` is the supplied 51-file read contract, frozen
2026-10-27. Every listed input is preserved underneath `assets/frozen/` with
its original relative path. Markdown and Python files have an additional
`.txt` suffix to preserve them as data rather than live pages or programs.
Other files keep their names. The driver restores the original filenames in
a temporary directory before execution. No source claim in the current tree,
private checkout, previous output, or network resource is read.

The driver performs three sequential legs:

1. The frozen author `main.py --quick`: all 30 retained 15601-row same-height
   pair scans, retained strict witnesses and close gaps, both streamed
   190537-row sources, finite phase certificates, the 306-row source, controls,
   and the complete small conditional-cylinder grid. This explicitly omits
   the seven exhaustive bottom-triangle scans, the 400000 large-source bounded
   samples, and the minority-coefficient sample.
2. `util/author_structural.py`: the frozen full structural calls
   `wide_test(source(1), 12000)` and `narrow_test(source(1), 1000)`.
   These reproduce the proof's 23935 wide forms, 65 complementary narrow
   forms, 168 mixed-region forms and 107 valuation-certified opposite-sign
   cases. This leg is author reproduction, not an independent derivation.
3. `util/independent.py`: rational-series phase enclosures; backward affine
   construction of rational cycles; direct block elimination and conditional
   tails for nine coefficient vectors on all 2048 small words; rational-kernel
   construction of degenerate presentations; and exact peak transfers on the
   retained 306-row source. It imports no author module.

The independent leg covers 18432 form evaluations, 124 nonzero-form internal
contexts, 2560 formal-zero evaluations, 3584 nonzero formal constants, 2048
one-zero-component cases, 8400 synthetic presentations, 4608 literal peak
arcs and 576 small rational ratios in the exact-vanishing test. The synthetic
presentations check coefficient bookkeeping, not realizability as cycles.

These are finite attacks. They establish neither the asymptotic constants nor
an explicit completely avoiding source. The [report](../report.md) supplies
the independent mathematical reasoning and states the conditional scope.
