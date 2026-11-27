---
name: research/models_computation/automatic_order_compatibility/search_inputs/evidence
title: "Input replay and optional finite discovery"
desc: "Integer replay checks the retained samples; separate discovery programs expose exact bounded synthesis questions."
tags: []
sources: []
created: 2026-10-27T12:10:11Z
updated: 2026-10-27T12:10:43Z
---

# Input replay and optional finite discovery

[[research/models_computation/automatic_order_compatibility/search_inputs/_index|..]]

[[research/models_computation/automatic_order_compatibility/search_inputs/evidence/main.py|main.py]]: ...

***

Run the input check from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/search_inputs/evidence/main.py
```

It uses integer and rational arithmetic, takes a few seconds, writes nothing, and has the
same coverage with `--quick`. It checks the 25 and 33 tropical source sets,
and reconstructs all 1477 binary positive pairs from the seven retained
literal paths and four explicit finite Q chains. It does not replay solver
verdicts or certify an all-input relation. It also checks the exact native
graph certificate described below. Checks remain active under
`python -O`.

`assets/joint_path_certificate.json` retains a rational primal/dual witness
for the 44-state joint word machine. The native comparison graph has 890
states before adding its finish and 3155 edges. Exact maximal-payment
certificates leave 3152 edges and the literal residual comparison \(5\to8\),
excluding every finite tuple of nonnegative sequential weights on that
fixed transition structure. Every potential inequality, dual flow equation,
feature sign and support condition is replayed. No numerical solver verdict
is used. Z3 is used only to represent homogeneous linear costs for exact
coefficient extraction. The stronger signed-feature obstruction is L7709.

`util/sequential_search.py` compiles canonical source/quotient comparisons
for a supplied word machine. `--certificate layered` uses the complete
fixed-tuple constraints of L7708. With `--weight -1`, `--certificate greedy`
uses its arbitrary-dimension homogeneous-cone method, and
`--certificate greedy_lp` discovers exact primal/dual certificates through
linear programming. The latter uses NumPy and SciPy from the repository
environment, runs its optimizer on one thread, and accepts only exact
rational replay. Missing exact certificates return unknown.
`util/path_replay.py` checks retained certificates without an optimizer;
`util/linear_coefficients.py` separates coefficient extraction from discovery.
The graph compiler imports the path-method helpers from L7708 by corpus path.

Optional discovery uses Z3 from the repository environment. These programs
are not evidence entry points and require an explicit output path under
ignored working storage. For example:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/search_inputs/evidence/util/tropical_search.py --coordinates 2 --states 2 --weight 4 --sources wiki/research/models_computation/automatic_order_compatibility/search_inputs/evidence/assets/unit_sources.json --out wiki/research/models_computation/automatic_order_compatibility/search_inputs/evidence/output/tropical.json
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/search_inputs/evidence/util/tropical_search.py --coordinates 2 --states 3 --weight 2 --sources wiki/research/models_computation/automatic_order_compatibility/search_inputs/evidence/assets/enlarged_sources.json --out wiki/research/models_computation/automatic_order_compatibility/search_inputs/evidence/output/enlarged.json
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/search_inputs/evidence/util/automatic_search.py --states 6 --encoding bitvector --out wiki/research/models_computation/automatic_order_compatibility/search_inputs/evidence/output/comparison.json
```

Create the ignored output directory before running these commands. Change
the last state bound to eight for the other undecided comparison input.
The tropical program also accepts `--multiplier 3 --offset -1` and
`--multiplier 5 --offset 1`; it adds both corresponding literal control
cycles. A bit-vector all-one sentinel represents absent runs, with saturated
handling and enough width for every finite sampled run. Extracted models
are checked with unbounded Python integers.

The binary discovery program uses the canonical relation operations in
`wiki/research/models_computation/automatic_order_exploration/constructions/evidence/util/relations.py`.
That dependency and the literal calibration assets are ordinary corpus
paths. Every reported global check still consumes the retained comb
criterion at author standing. The finite unsatisfiable reports described
on the owning page are not theorem premises here; only a fresh exact run
re-establishes those reports. Timeouts never establish impossibility.
