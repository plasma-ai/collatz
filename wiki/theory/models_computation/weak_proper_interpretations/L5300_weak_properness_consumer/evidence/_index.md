---
name: theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/evidence
desc: "Exact finite mixed-base simulation and cyclic soundness controls."
tags: []
sources: []
created: 2026-10-26T16:48:23Z
updated: 2026-10-26T16:48:23Z
---

# theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/evidence

[[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/evidence/main.py
```

The default and `--quick` both check 5997 literal binary-to-binary steps,
starts 2 through 2000 for each of 3x+1, 3x-1, and 5x+1. They also check
the carry identities, the two specified bounded control cycles, detection of
a wrong odd dynamic digit, and the value 51 for the two carry words f0ftt
and 0fftt. Arithmetic is exact integer arithmetic; the dependency is the
shared `tools` harness. Runtime is a few seconds. These finite checks do
not prove any orbit divergent or replace the universal written consumer.
Outputs are disposable under `output/`.
