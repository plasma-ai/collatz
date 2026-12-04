---
name: research/g0_cycles/changing_mass_trace/evidence
desc: "Exact trace cells, convex-cone certificates, rational counterwords, affine rows and complete bounded graphs."
tags: []
sources: []
created: 2026-10-26T06:06:41Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/changing_mass_trace/evidence

[[research/g0_cycles/changing_mass_trace/_index|..]]

[[research/g0_cycles/changing_mass_trace/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/research/g0_cycles/changing_mass_trace/evidence/main.py` from the repository root. Default and
`--quick` run the same full domain. Arithmetic is integer and Fraction only;
dependencies are Python and the repository tools package. The run is normally
below one minute, uses less than 2 GiB and writes no files.

The accepted inputs in [assets/witnesses.json](assets/witnesses.json) are
explicit exponent words, cycle vertices and separating functionals found by
finite searches and deterministic formulas. They contain no success verdict.
The checker reconstructs literal states, compares the formula-built long word
with the retained word, and checks every dual inequality. The binary rank is
reconstructed and its defining equations are verified on the complete domain.

The full domain consists of 3003 (9,15) words, 5005 (10,16) words, all six
(3,5) targets for each of the 2997 primitive (9,15) sources, the 51-letter
family witness, all 918 rows of the critical fixture and its affine repair,
all 21 or 19448 fixed-cell binary targets for the stated sources, all 279
forcing-59 vertices below the source maximum, the 306-letter binary core
model, and eight literal sign and multiplier controls. The code stops with
nonzero exit on a failed obligation, including under optimized Python.

The scope and mathematical bridges are on
[[theory/g0_cycles/L2900_changing_mass_trace_descent/_index|the trace claim]], [[theory/g0_cycles/L2901_support_cover_obstruction/_index|the support-cover claim]],
[[theory/g0_cycles/L2902_rational_binary_target_supplier/_index|the rational binary refutation]] and the
[[research/g0_cycles/changing_mass_trace/_index|whole-target sketch]]. The infinite trace construction
and unbounded-family theorem rest on their written proofs. This is author
evidence and does not award an independent tier.

`assets/README.md` and `util/README.md` describe the files in those
folders.
