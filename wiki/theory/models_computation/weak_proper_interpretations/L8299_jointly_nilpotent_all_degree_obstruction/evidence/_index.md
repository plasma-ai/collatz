---
name: theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/evidence
desc: "Exact author evidence with retained inputs; finite checks do not independently certify the written proof."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/evidence/main.py|main.py]]: ...

***

This evidence is author-recorded. Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/evidence/main.py
```

The entry point uses exact integer or rational arithmetic and the shared Checker.
Its detailed coverage and limitations are stated below. It reads only retained
inputs and writes no success artifacts. A failed obligation exits nonzero,
including under Python optimization.

The input `assets/native_witnesses.json` contains nine exact failing native
edges and their negative segment sums: elementary sign readouts of degrees
one through six, an inversion readout, a weighted suffix readout and a mixed
quadratic readout. These finite witnesses were obtained by evaluating actual
segments in the balanced -19/11 residue family. The driver recomputes every
value and segment sum, the rational digit-period return, parity and offset
identities at lengths 20,40,80,200, and interval-moment bounds for 1<=H<300.
The all-degree conclusion depends on the written endpoint and arithmetic
lemmas, not on those finite checks. Runtime is a few seconds or less.
