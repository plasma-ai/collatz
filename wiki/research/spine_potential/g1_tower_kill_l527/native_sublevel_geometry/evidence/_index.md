---
name: research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence
desc: Exact full-source ledgers, source-polynomial witnesses, finite grammar classifications and signed or quinary control replays.
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:45:37Z
---

# research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence

[[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence/main.py
```

The entry point uses `tools.Checker` and returns its failure status. Every
helper guard raises explicitly, including under optimized Python. `--quick`
runs the same fixed witness sets. No network or external file is required.
Arithmetic uses Python integers, `Fraction`, and the repository's installed
SymPy for exact symbolic determinants and factorizations. The full fixed
suite normally takes a few seconds; no floating-point sampling is used.
The files in `assets/` contain exact mathematical witnesses, not success logs;
the driver reconstructs them from the ordinary inputs and compares their
complete data. Reproducible output goes only to the ignored `output/` folder.

`util/native_checks.py` reconstructs every complete head, prime exponent,
time weight and composed toll at sources 2386 and 1934, cuts 27, 36, 63 and
70. It verifies the core decomposition, affine source eliminants, source-27
private-prime losses, the moving-realizer quantifier examples, 18 complete
ladder realizations, and the pd transitions of four finite ordinary sources.
It also checks the filtered Hankel identity at sizes 1 through 5, binary
products through eight factors, and paired-prime second and fourth moments.
The corresponding witness is `assets/native_checks.json`. Illustrative
floating logarithms are excluded from witness comparison; no guard uses them.

`util/circuit_checks.py` checks the normalized source equations for both
specified returns, all finite cases in the four-head and five-head
classifications, the exact cores at 97 and 146, the generic source-polynomial
construction on all four sources, and 48 ordinary two-block realizations with
depths through 64. Formal cubic inputs at depths 0, 1, 2, 10 and 100 are
explicitly marked as calibrations. It tests the fixed-width denominator
calculation on 216 depth triples and unbounded-depth faces. The corresponding
witness is `assets/circuit_checks.json`.

Both modules retain the state-period controls: 3x+1 at 1; 3x-1 at 5 and 17;
and 5x+1 at 13 and 17. Their state periods are respectively 2, 3, 11, 7 and
7, and the multipliers retain both endpoint bands.

The infinite root-tail estimates, the all-depth denominator bound, the
3-adic exclusion of an unbounded cubic face, the analytic cost floors and
the character consumer require their written proofs. The finite checks
are author evidence, not independent review, a numerical integration bound,
or a supplier for one hypothetical divergent H1 original.
