---
name: research/models_computation/ct_finite_orbits/evidence/verify/fixed_12
title: Examination of the twelve-generator reduction
desc: |
  Independent whole-conclusion examination of the FRACTRAN preprocessing,
  nine-branch interpreter, finite-budget graph and twelve individual CTs.
tags: []
sources: []
created: 2026-11-04T00:00:00Z
updated: 2026-11-04T01:47:15Z
---

# Examination of the twelve-generator reduction

[[research/models_computation/ct_finite_orbits/evidence/verify/_index|..]]

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/check.py|check.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/report|report]]: Independent whole-conclusion examination of the twelve-transposition
reduction, including its FRACTRAN interface, arbitrary integer orbits,
exact generator count, and retained adversarial finite checks.

***

The [report](report.md) examines the complete mathematical reduction, assuming
effective undecidability of prescribed-input FRACTRAN halting. Its verdict is
refutation-failed, with no tier assertion. The isolated reviewer read the
entire commissioned primary paper and frozen mathematical extraction; no
excluded exposure occurred. The examined sections agree with the canonical
[proof](../../../fixed_generators.md), from **Target and conventions** through
**Twelve individual generators**. Its trailing evidence and review discussion
was outside the examination.

The [standalone checker](check.py) uses embedded exact inputs and no author
implementation. Run from the repository root:

```sh
python3 wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/check.py
python3 -O wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/check.py
python3 wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/check.py --negative-probes
python3 -O wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/check.py --negative-probes
```

The probe commands require all ten deliberately faulty variants to fail.
The report gives their exact scope and witnesses. Finite passing checks
supplement the independent mathematical examination; they do not establish
the external FRACTRAN universality premise.
