---
name: theory/models_computation/annular_gluing/L5720_exact_source_cells/evidence
title: "Exact source-cell calibration"
desc: "Deterministic exact evidence for L5720, with explicit finite coverage and no private inputs."
tags: []
sources: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T09:49:39Z
---

# Exact source-cell calibration

[[theory/models_computation/annular_gluing/L5720_exact_source_cells/_index|..]]

[[theory/models_computation/annular_gluing/L5720_exact_source_cells/evidence/main.py|main.py]]: ...

***

**Checked scope.** Every one-block lift against a full inverse; the L5013 annulus and localized interval; both occupied G3 sources; four native cycle minima; and ten independently evaluated Fraction grid points.

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5720_exact_source_cells/evidence/main.py
```

The wrapper selects the stated group in the shared
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|source-height evidence]].
That index declares every implementation and input dependency. The default
runs the complete group, using integers and Fraction only. All checks stay
active under `python -O`; expected memory is below 2 GiB and runtime at most
several minutes. Outputs are disposable and never a substitute for replay.

**Standing.** Author evidence only. Finite calibrations do not establish a
uniform supplier or independently verify the general mathematical proof.
