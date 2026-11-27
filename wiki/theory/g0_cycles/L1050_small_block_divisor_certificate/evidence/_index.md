---
name: theory/g0_cycles/L1050_small_block_divisor_certificate/evidence
desc: "Exact executable author evidence for L1050."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1050_small_block_divisor_certificate/evidence

[[theory/g0_cycles/L1050_small_block_divisor_certificate/_index|..]]

[[theory/g0_cycles/L1050_small_block_divisor_certificate/evidence/main.py|main.py]]: ...

***

Checks the exact cutoff and monotonicity inequalities, all one-block cells with K<100 and two-block cells with K<320 after proved filters, the sole integral solutions, and the specified sign/multiplier control cycles.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1050_small_block_divisor_certificate/evidence/main.py
```

The full deterministic run uses exact integers and fractions and needs only the repository Python environment. Expected runtime is seconds to a minute. Checks remain active under `python -O`. A failed obligation exits nonzero. No private inputs, cached outputs, or external programs are required. The infinite argument and the limits of the finite checks are on the owning claim.
