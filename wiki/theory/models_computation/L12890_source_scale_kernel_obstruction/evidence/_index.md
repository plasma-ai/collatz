---
name: theory/models_computation/L12890_source_scale_kernel_obstruction/evidence
title: "L12890 evidence"
desc: "Exact rerunnable author checks for L12890, with the finite scope separated from its mathematical reduction."
tags: []
sources: []
created: 2026-10-29T22:43:44Z
updated: 2026-10-29T22:43:44Z
---

# L12890 evidence

[[theory/models_computation/L12890_source_scale_kernel_obstruction/_index|..]]

[[theory/models_computation/L12890_source_scale_kernel_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L12890_source_scale_kernel_obstruction/evidence/main.py
```

The driver uses the repository Checker and exact integer/Fraction arithmetic. All checks survive Python optimization. Required inputs are reconstructed from the displayed definitions and the explicit fixtures in the driver; no private file or cached success is read. The proof supplies all infinite quantifiers and ordinary recovery. These author checks do not award independent verification or establish unrestricted source coverage.

The driver verifies the two retained progression triples for each of
the ten profiles, proves their independence by a nonzero determinant,
reconstructs the seven-phase graph diameter, and checks all 175 native
patterns in the derived domain. It also enumerates all 7182 binary
three-letter context load vectors and every realizing pattern needed
for the optimal exact height envelope on the first profile. Finally it
reconstructs the mixed and nearby residual span dimensions and native
digit bounds; these final checks do not establish absence in those
larger spaces. No floating optimization or cached discovery data is
used. A full run usually takes a few seconds.
