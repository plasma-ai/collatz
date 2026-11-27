---
name: research/models_computation/ct_finite_orbits/evidence/verify/two_generators
title: Examination of the two-generator decision procedure
desc: |
  Independent review of the whole two-generator finite-orbit theorem, with
  separate complete-period routing, symbolic affine composition, direct graph
  searches, signed checks and explicit witnesses. The proof is self-contained.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T22:11:44Z
---

# Examination of the two-generator decision procedure

[[research/models_computation/ct_finite_orbits/evidence/verify/_index|..]]

[[research/models_computation/ct_finite_orbits/evidence/verify/two_generators/independent_checks.py|independent_checks.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/verify/two_generators/report|report]]: Fresh-context adversarial examination of the complete two-generator
decision theorem and implementation. The review found no substantive defect;
separate arithmetic and graph checks cover all pairs through modulus eight
and larger sampled inputs. No tier or acceptance grade is asserted.

***

[[research/models_computation/ct_finite_orbits/evidence/verify/two_generators/report|The
report]] records the complete mathematical examination and its limits. Run the
independent check from the repository root:

```sh
python wiki/research/models_computation/ct_finite_orbits/evidence/verify/two_generators/independent_checks.py
```

The script uses Python 3.10+ and its standard library and takes seconds. It reads
`evidence/two_generators.py` relative to its own location, reconstructs the
arithmetic maps by separate methods, and writes disposable results and the exact
sampled pairs under its sibling `output/` directory. All fixed inputs and the
random seed are in the script. `--subject` can select an explicit subject file;
`--output-dir` can change the disposable output location. Assertion-disabled
execution is rejected. Finite checks supplement the universal proof review.
