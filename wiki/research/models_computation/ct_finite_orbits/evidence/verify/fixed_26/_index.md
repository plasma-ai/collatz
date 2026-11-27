---
name: research/models_computation/ct_finite_orbits/evidence/verify/fixed_26
title: Examination of the 26-generator reduction
desc: |
  Independent review of the complete 26-generator reduction under Korec's
  U19 universality premise. An independent symbolic checker derives all
  seventeen computation branches and verifies the arithmetic bases.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T23:16:41Z
---

# Examination of the 26-generator reduction

[[research/models_computation/ct_finite_orbits/evidence/verify/_index|..]]

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/check.py|check.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/report|report]]: Adversarial examination of the complete reduction from a prescribed U19
computation to finiteness of every integer orbit, with exact independent
checks of the source macros and the displayed residue bases.

***

[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/report|The
report]] examines the complete mathematical reduction, including arbitrary
initial configurations, partial arithmetic encodings, all integer codes and
exact generator counts. Its external premise is Korec's published U19
universality theorem. No tier is asserted.

The examined mathematical sections are preserved in
[the subject snapshot](assets/fixed_generators.md). The canonical proof has
a different statement, construction and arithmetic bases; this report applies
to the preserved twenty-six-generator argument, not the current reduction.

Run the independent finite leg from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/check.py
```

The checker requires Python 3.10+ and its standard library, takes less than a
second, and carries all required inputs. Explicit exceptions preserve its
checks under `python -O`. The report gives two deliberate corruption probes
that must fail even in optimized execution. Its mathematical scope is the
exact symbolic source paths and the displayed arithmetic bases; the global
orbit argument is examined in the report.

The report's metadata name and page separator were normalized for the wiki,
and its subject citation names the preserved snapshot. Its mathematical
findings and the independent check are preserved.
