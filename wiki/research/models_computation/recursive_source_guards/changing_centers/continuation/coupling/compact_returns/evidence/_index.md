---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/compact_returns/evidence
desc: "Exact replay inputs for positive-center transport, growing returns, and a forced exit followed by payment."
tags: []
sources: []
created: "2026-10-29T17:30:00Z"
updated: 2026-12-04T04:00:12Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/compact_returns/evidence

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/compact_returns/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/compact_returns/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/compact_returns/evidence/main.py
```

Runtime is about two seconds. Dependencies are Python's standard library
and the repository tools package, with exact integers and Fraction.
The default checks every retained input. Checks remain active under -O.

The input file records six original canonical-price checks, seven
single compact returns, two twelve-return originals, five128-bit
resonance lifts, and three finite grammar lifts. The checker replays the rational111-letter positive
center entrance, the actual native residues, both endpoint rank laws,
all possible formal power offsets through the stated horizons, the
333 forced exit and the403 payment numerator, an exact positive-cycle
zero-form counterexample, and the four positive control cycles.

Required witnesses are in assets/inputs.json. No discovery search,
cached output or hash comparison is used. A finite residue
determines only the displayed prefix of its fixed positive original.
The checker does not prove infinite survival, exclude every affordable
head, audit Yu's theorem, or certify the general argument independently.
The claim proofs supply the universal algebra and logical scope.

`assets/README.md` describes the files in `assets/`.
