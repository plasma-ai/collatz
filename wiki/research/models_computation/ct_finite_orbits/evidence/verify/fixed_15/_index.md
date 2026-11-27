---
name: research/models_computation/ct_finite_orbits/evidence/verify/fixed_15
title: Examination of the fifteen-generator reduction
desc: |
  Independent examination of the arithmetic source code, modified interpreter,
  one-connector finite-budget graph and fifteen individual generators.
tags: []
sources: []
created: 2026-11-04T00:00:00Z
updated: 2026-11-04T00:25:44Z
---

# Examination of the fifteen-generator reduction

[[research/models_computation/ct_finite_orbits/evidence/verify/_index|..]]

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_15/check.py|check.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_15/report|report]]: Adversarial examination of the complete finite-orbit reduction, including
its interpreter, source interfaces, connector, and sparse arithmetic encoding.

***

The [report](report.md) examines the complete mathematical reduction, assuming
ordinary two-counter universality and Korec's prime-existence assertion. It
found no refutation and asserts no tier. Its examined mathematics is retained
in the [subject snapshot](assets/fixed_generators.md). The canonical proof
uses a different interpreter and halting equivalence; this record covers the
snapshot. A relative link outside the examined sections was adjusted for the
snapshot location, and the report identifies that preserved subject. Its read
set was isolated, with no excluded exposure. The numerical source example discussed in the report is
not a premise of the reduction.

The [standalone checker](check.py) uses embedded exact inputs and no author
implementation. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_15/check.py
```

The same command under `python -O` retains every check. The report describes
five `--defect` choices, each required to return nonzero. The default run also
requires all five variants to be rejected. The checks attack the code,
reader, decoder, connector and sparse integer encoding; finite passing cases
do not establish the two imported existence and universality premises.
