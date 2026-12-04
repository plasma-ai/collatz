---
name: theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/evidence
desc: "Complete bounded-minimum cycle enumeration and guarded affine classes with one and two incoming blocks."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:08:58Z
---

# theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/evidence

[[theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/_index|..]]

[[theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/evidence/main.py|main.py]]: ...

***

The entry point completes all starts 1 through 318 for the integer map with odd branch (3z-115)/2. The proof explains why every relevant cycle has a minimum in that range. It then checks the twelve pairs and the complete one- and two-memory carry systems, including all 480 two-memory guards. The local affine routines are read from L6074 by a repository-relative path; no scratch data is required. Arbitrary incoming memory remains outside the checked domain.

From the repository root run:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/evidence/main.py
~~~

Full and quick modes coincide. Expected runtime is under one minute and
memory below 1 GiB. The repository environment supplies tools.Checker;
all other dependencies are in the standard library. Internal checks use
explicit guards and remain active with Python optimization. Disposable
JSON results go only to ignored output/. No cached success is an input.

Author checks only: no independent review or formal verification is asserted.
