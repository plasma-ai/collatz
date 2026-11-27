---
name: theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/evidence
desc: Executable exact finite checks supporting L3051, with coverage and limitations stated
  in the driver.
tags: []
sources: []
created: 2026-10-26T06:44:00Z
updated: 2026-10-26T06:44:00Z
---

# theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/evidence

[[theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/_index|..]]

[[theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/evidence/main.py|main.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/evidence/main.py
```

The driver uses the installed Python-FLINT, SymPy, and shared Checker
dependencies. It writes no required input at runtime. The `--quick` option
reports reduced coverage. These finite checks support the recorded argument;
they do not establish untested quantifiers or independent verification.
