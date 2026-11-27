---
name: theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/evidence
title: "Complete replay of the late period witness"
desc: "Deterministic exact evidence for L5722, with explicit finite coverage and no private inputs."
tags: []
sources: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T09:49:39Z
---

# Complete replay of the late period witness

[[theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/_index|..]]

[[theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/evidence/main.py|main.py]]: ...

***

**Checked scope.** All 778 literal valuations; every supporting horizon and strict rank comparison; the actual common 332-letter prefix; all 303031 primitive period forms at the rational source and both neighboring integers; the formal real cell; exact first wrong residue; and four native cycle controls.

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/evidence/main.py
```

The wrapper selects the stated group in the shared
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|source-height evidence]].
That index declares every implementation and input dependency. The default
runs the complete group, using integers and Fraction only. All checks stay
active under `python -O`; expected memory is below 2 GiB and runtime at most
several minutes. Outputs are disposable and never a substitute for replay.

**Standing.** Author evidence only. Finite calibrations do not establish a
uniform supplier or independently verify the general mathematical proof.
