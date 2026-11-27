---
name: theory/models_computation/annular_gluing/L5723_coarse_horizon_coverage/evidence
title: "Coarse supplier counterexample and finite comparison"
desc: "Deterministic exact evidence for L5723, with explicit finite coverage and no private inputs."
tags: []
sources: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T09:49:39Z
---

# Coarse supplier counterexample and finite comparison

[[theory/models_computation/annular_gluing/L5723_coarse_horizon_coverage/_index|..]]

[[theory/models_computation/annular_gluing/L5723_coarse_horizon_coverage/evidence/main.py|main.py]]: ...

***

**Checked scope.** The complete allowed coarse-guard range at 1723519 and its actual rank drop; all 511 odd starts from 3 through 1023 plus twelve named starts; exact conditional decrease bounds; and guard failures on native cycles for both parameter choices.

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5723_coarse_horizon_coverage/evidence/main.py
```

The wrapper selects the stated group in the shared
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|source-height evidence]].
That index declares every implementation and input dependency. The default
runs the complete group, using integers and Fraction only. All checks stay
active under `python -O`; expected memory is below 2 GiB and runtime at most
several minutes. Outputs are disposable and never a substitute for replay.

**Standing.** Author evidence only. Finite calibrations do not establish a
uniform supplier or independently verify the general mathematical proof.
