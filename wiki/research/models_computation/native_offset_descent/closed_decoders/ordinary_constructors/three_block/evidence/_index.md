---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/three_block/evidence
title: "Exact three-block descent evidence"
desc: "Re-runnable exact identities, full-height envelopes, ordinary finite paths, resonance fixtures and anchor classifications for L9707 through L9710."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:21:20Z
---

# Exact three-block descent evidence

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/three_block/_index|..]]

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/three_block/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/three_block/evidence/main.py
```

The default and `--quick` runs have the same coverage and take under one
minute. Only the Python standard library and the repository tools package
are needed. Every check uses an explicit guard through `tools.Checker`,
and remains active under `python -O`. No output file or private artifact
is read.

The driver checks the uniform identities; all productions of 447
admissible single-switch and 29 paired parameter choices through 30;
the complete finite coefficient certificate for the unbounded P family
and Q; exact word counts; three ordinary finite-path controls and an
unbuffered height-increase witness; rational resonance fixtures;
the finite minimum-anchor traces in L9709; the numerical bounds in
L9710; interrupted-phase anchor cycles; the composite-factor
counterexample, including its minimum over all 429 necklaces of the
specified type; and the complete modulo-1241 one-B-run obstruction.
It also checks all bounded positive odd graphs needed for the nine
explicit denominator-class fixtures in the limitations page.

`util/core.py` retains every target word and implements affine
composition, all-production enumeration and exact numerator peeling.
`util/transients.py` computes the 133 affine forms, 111 constants and
52 Q forms from those words. The prose contraction argument, rather
than loop-count samples, proves that these bounds cover every k.
`util/grouped.py` and `util/anchors.py` recompute the other exact tests;
`util/limitations.py` checks the retained counterexample and residue
obstruction. Successful execution is author evidence, not independent
verification of the reductions or a solution of L526.

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/three_block/_index|The owning sketch states the remaining ordinary-source obligations]].
