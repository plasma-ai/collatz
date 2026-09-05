---
name: theory/spine_potential/L38_schema_v2_reduction/evidence
desc: |
  Machine evidence for L38: a standalone exact-arithmetic checker
  for finite schema-v2 instantiations, acceptance and rejection
  witnesses, cross-validation of symbolic windows against real
  orbits, and mutation falsifiability legs.
tags: []
sources: []
created: 2026-07-23T12:29:42Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L38_schema_v2_reduction/evidence

[[theory/spine_potential/L38_schema_v2_reduction/_index|..]]

[[theory/spine_potential/L38_schema_v2_reduction/evidence/main.py|main.py]]: ...

***

One harness, `main.py`, covers all legs: it re-authors the
finite-instantiation checker standalone and proves itself falsifiable
by mutation. Both modes are green; runtimes are documented in the
module docstring.
