---
name: theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/evidence
desc: "Exact executable author evidence for L1052."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/evidence

[[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_index|..]]

[[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/evidence/main.py|main.py]]: ...

***

Checks the five elementary-regime and three near-critical witnesses listed in the proof, up to K=65600 and A=108240: exact rational quotient, reduced denominator, primitive word, gcd size, every cyclic value, minimum and spread bounds, and maximum run of ones. These finite checks diagnose the explicit construction; the proof establishes its unbounded conclusions.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/evidence/main.py
```

The full deterministic run uses exact integers and fractions and needs only the repository Python environment. Expected runtime is seconds to a minute. Checks remain active under `python -O`. A failed obligation exits nonzero. No private inputs, cached outputs, or external programs are required. The infinite argument and the limits of the finite checks are on the owning claim.
