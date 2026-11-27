---
name: theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample/evidence
title: "Exact shadow-return checks"
desc: "Integer modular checks of 228 small-core shadow returns and their central completions."
tags: []
sources: []
created: "2026-10-25T02:00:00Z"
updated: 2026-10-25T02:14:24Z
---

# Exact shadow-return checks

[[theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample/_index|..]]

[[theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample/evidence/main.py
```

The default checks every even n=64..512 and n=800,1600,4000. `--quick`
checks every even n=64..128. Expected runtime is under ten seconds, with
small memory use. Arithmetic is exact; all failures remain failures under
`python -O`. There are no input assets or cached success files.

The program checks ordinary core bounds, modular colors, both directions
of maximality, the complete displayed shadow segment, central completion
and the long-prefix embedding inequality. The infinite construction and
probability bound are proved in the owning proof; this finite evidence
does not establish an asymptotic mixing bound.
