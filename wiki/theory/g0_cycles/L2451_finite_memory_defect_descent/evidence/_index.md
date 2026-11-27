---
name: theory/g0_cycles/L2451_finite_memory_defect_descent/evidence
desc: "Exact state identities, complete cyclic saving certificates, literal windows and comparison-map controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:43:58Z
---

# theory/g0_cycles/L2451_finite_memory_defect_descent/evidence

[[theory/g0_cycles/L2451_finite_memory_defect_descent/_index|..]]

[[theory/g0_cycles/L2451_finite_memory_defect_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2451_finite_memory_defect_descent/evidence/main.py
```

The exact replay checks every table row and every boundary-aware saving
inequality, the stated finite synchronization, rational cycle identities,
literal ordinary windows and the four comparison cycles. Its shared
implementation is the research evidence helper
`wiki/research/g0_cycles/integral_return_folding/evidence/util/finite_folds.py`.
The unbounded composition and ordinary transfer are proved in prose.
Default and quick modes have the same scope; allow a few seconds.
