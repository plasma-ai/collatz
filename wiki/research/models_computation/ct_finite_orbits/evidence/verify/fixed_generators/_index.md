---
name: research/models_computation/ct_finite_orbits/evidence/verify/fixed_generators
title: Examination of the fixed-generator reduction
desc: |
  Independent adversarial review of the 960-generator reduction, under the
  explicit U32 universality premise, with an independently implemented graph
  compiler and exact finite checks of the retained instruction table.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T22:01:37Z
---

# Examination of the fixed-generator reduction

[[research/models_computation/ct_finite_orbits/evidence/verify/_index|..]]

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_generators/check_encoding.py|check_encoding.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_generators/report|report]]: A fresh-context examination of the complete fixed-generator reduction under
Korec's published universality premise, covering the restart wrapper, clock,
graph encoding, exceptional codes, bound and exact padding. No refutation
was found; no tier or acceptance grade is asserted.

***

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_generators/report|The
report]] records the exact mathematical scope and its external premise. Run
the independent finite check from the repository root:

```sh
python wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_generators/check_encoding.py
```

The script needs only Python 3 and writes disposable results under its sibling
`output/` directory. Its instruction table and exact inputs are part of the
script, so the run needs no downloaded PDF or private files. The finite checks
supplement the proof review and do not establish universality.

The execution guard rejects `python -O`; the independent mathematical checks
are preserved.

The report concerns the 960-generator construction reproduced in the
[preserved subject](assets/fixed_generators.md). The canonical
`fixed_generators.md` contains a different construction; this report does not
examine that text. The independent checker remains self-contained and tests
the construction stated in the preserved subject.
