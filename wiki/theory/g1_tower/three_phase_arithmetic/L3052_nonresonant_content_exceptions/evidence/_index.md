---
name: theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/evidence
desc: Executable exact finite checks supporting L3052, with coverage and limitations stated
  in the driver.
tags: []
sources: []
created: 2026-10-26T06:44:00Z
updated: 2026-10-26T06:44:00Z
---

# theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/evidence

[[theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/_index|..]]

[[theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/evidence/main.py|main.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/evidence/main.py
```

The driver uses the installed Python-FLINT, SymPy, and shared Checker
dependencies. It writes no required input at runtime. The `--quick` option
reports reduced coverage. These finite checks support the recorded argument;
they do not establish untested quantifiers or independent verification.
