---
name: theory/g0_cycles/L2450_poq_window_literal_descent/evidence
desc: "Exact row identities, finite cyclic parsing, ordinary inserted vertices and the four signed or multiplier-five controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:16:34Z
---

# theory/g0_cycles/L2450_poq_window_literal_descent/evidence

[[theory/g0_cycles/L2450_poq_window_literal_descent/_index|..]]

[[theory/g0_cycles/L2450_poq_window_literal_descent/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2450_poq_window_literal_descent/evidence/main.py
```

The full and quick modes check the same three rational affine identities,
all admitted cyclic block words through eight blocks, three actual ordinary
source/target windows, and the comparison cycles through 5 and 17 for
3x-1 and through 13 and 17 for 5x+1. Arithmetic is exact; runtime is a
few seconds. The shared repository Python environment is the only
dependency. No data asset is required.

The finite parsing check is not coverage of all cycles. The unbounded
partition, conductor transfer and primitive-rank comparison are the
mathematical argument in the [proof](../_proof.md).
