---
name: theory/models_computation/annular_gluing/L5721_prefix_tail_completion/evidence
title: "Prefix-envelope and completion checks"
desc: "Deterministic exact evidence for L5721, with explicit finite coverage and no private inputs."
tags: []
sources: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T09:49:39Z
---

# Prefix-envelope and completion checks

[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_index|..]]

[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/evidence/main.py|main.py]]: ...

***

**Checked scope.** All 3128 short free-tail optimizations; three early and four late coherent rational completions; two next-letter certificate boundaries; twelve observed-prefix envelopes; 35 same-time progression checks; and native controls.

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5721_prefix_tail_completion/evidence/main.py
```

The wrapper selects the stated group in the shared
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|source-height evidence]].
That index declares every implementation and input dependency. The default
runs the complete group, using integers and Fraction only. All checks stay
active under `python -O`; expected memory is below 2 GiB and runtime at most
several minutes. Outputs are disposable and never a substitute for replay.

**Standing.** Author evidence only. Finite calibrations do not establish a
uniform supplier or independently verify the general mathematical proof.
