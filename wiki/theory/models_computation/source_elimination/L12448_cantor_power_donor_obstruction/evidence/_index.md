---
name: theory/models_computation/source_elimination/L12448_cantor_power_donor_obstruction/evidence
title: "Exact evidence for L12448"
desc: "Checks exact inverse intervals, 31 periodic words, rational separators and transported native fixture prefixes; the infinite Cantor and ordinary-scope arguments are in the proof."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:24:45Z
---

# Exact evidence for L12448

[[theory/models_computation/source_elimination/L12448_cantor_power_donor_obstruction/_index|..]]

[[theory/models_computation/source_elimination/L12448_cantor_power_donor_obstruction/evidence/main.py|main.py]]: ...

***

Checks exact inverse intervals, 31 periodic words, rational separators and transported native fixture prefixes; the infinite Cantor and ordinary-scope arguments are in the proof.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12448_cantor_power_donor_obstruction/evidence/main.py
```

Arithmetic is exact integer or rational arithmetic. Required inputs resolve
relative to these files. Default execution runs the complete stated check;
expected runtime under ten seconds. Failed obligations raise even under Python -O.
The code writes no files. The infinite reductions are in the proof page,
not inferred from finite success. No independent review is claimed.
