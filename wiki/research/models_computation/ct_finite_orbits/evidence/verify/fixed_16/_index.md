---
name: research/models_computation/ct_finite_orbits/evidence/verify/fixed_16
title: Examination of the 16-generator reduction
desc: |
  Independent examination of the source contraction, finite-budget graph,
  sparse integer encoding and exact sixteen-generator count, with symbolic
  checks and a separate read-set materiality ruling.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T23:55:21Z
---

# Examination of the 16-generator reduction

[[research/models_computation/ct_finite_orbits/evidence/verify/_index|..]]

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/check.py|check.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/materiality|materiality]]: Final procedural ruling finding the adjacent tooling text accidentally
exposed during the sixteen-generator review immaterial after examination
of the completed report and retained checker.

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/report|report]]: Adversarial examination of the complete reduction from prescribed-input
register-machine halting to finite orbits of sixteen individual canonical
class transpositions, with exact symbolic and arithmetic checks.

***

The [report](report.md) examines the complete mathematical reduction, taking
Korec's U19 universality theorem as an explicit external premise. It asserts
no tier. Its examined sections are preserved in the
[subject snapshot](assets/fixed_generators.md). The canonical statement, source
coding and graph construction differ; this record covers the snapshot.
The [independent checker](check.py) reconstructs the source paths and
parameterized contraction, verifies the arithmetic bases and sparse compiler,
and tests the budget interfaces on all 64 partial maps on three objects.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/check.py
```

The same command under `python -O` preserves every check. The report lists
four deliberate defects, each of which must return nonzero. All mathematical
inputs are embedded; the repository Python environment supplies only the
shared reporting helpers. No author implementation or cached result is read.

The review disclosed accidental exposure to adjacent tooling prose and a
continued-fraction recipe. A separate fresh-context grader found that exposure
immaterial after examining the completed report and checker; the
[materiality ruling](materiality.md) records the full scope. The report's metadata
name was normalized for the wiki, and the report and materiality record
identify the preserved subject. Their findings and the checker are preserved. One relative link outside the
examined mathematical sections was adjusted for the snapshot's location.
