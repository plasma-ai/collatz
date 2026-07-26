---
name: spine_potential/L38_schema_v2_reduction/evidence
desc: |
  Machine evidence for L38: a standalone exact-arithmetic checker
  for finite schema-v2 instantiations, acceptance and rejection
  witnesses, cross-validation of symbolic windows against real
  orbits, and mutation falsifiability legs.
tags: []
sources: []
created: 2026-07-23T12:29:42Z
updated: 2026-07-25T00:56:51Z
---

# spine_potential/L38_schema_v2_reduction/evidence

[[spine_potential/L38_schema_v2_reduction/_index|..]]

[[spine_potential/L38_schema_v2_reduction/evidence/main.py|main.py]]: Standalone
checker for finite schema-v2 instantiations (partition, legibility, firing,
exact margins with inclusive thresholds) plus acceptance/rejection witnesses,
real-orbit cross-validation, and mutation legs. Exact arithmetic; `--quick`
~0.05 s, full ~0.3 s; exit 0 iff green.

***

One harness, `main.py`, covers all legs: it re-authors the
finite-instantiation checker standalone and proves itself falsifiable
by mutation. Both modes are green; runtimes are documented in the
module docstring.
