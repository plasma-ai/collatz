---
name: theory/models_computation/L18_regular_over_approximation/evidence
desc: |
  Machine evidence for L18: three-way membership triangulation on an
  exhaustive corpus, encoding containment, table-vs-stepper equality
  with a coverage guard and closure on every bounded R-word, exact
  predicted descent counts for (delta), full-run containment from
  encodings, and mutation falsifiability (broken productions, a
  corrupted table row, a truncated language).
tags: []
sources: []
created: 2026-07-23T16:41:00Z
updated: 2026-12-09T06:13:26Z
---

# theory/models_computation/L18_regular_over_approximation/evidence

[[theory/models_computation/L18_regular_over_approximation/_index|..]]

[[theory/models_computation/L18_regular_over_approximation/evidence/main.py|main.py]]: ...

***

Deterministic exact checks of L18: three-way membership triangulation on an exhaustive corpus (length <= 12 full, <= 8 quick), encoding containment, table-vs-stepper equality and closure on bounded R-words, predicted descent counts, and mutation controls. From the repository root, run `uv run --no-sync python wiki/theory/models_computation/L18_regular_over_approximation/evidence/main.py` (or `--quick`); exit 0 = green.
