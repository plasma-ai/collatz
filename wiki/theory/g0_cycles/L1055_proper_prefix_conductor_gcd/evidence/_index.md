---
name: theory/g0_cycles/L1055_proper_prefix_conductor_gcd/evidence
desc: "Exact executable author evidence for L1055."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1055_proper_prefix_conductor_gcd/evidence

[[theory/g0_cycles/L1055_proper_prefix_conductor_gcd/_index|..]]

[[theory/g0_cycles/L1055_proper_prefix_conductor_gcd/evidence/main.py|main.py]]: ...

***

Checks the elementary modular relations at each proper prefix of three specified coprime words and the exact dependent exceptions A=4t,K=2t,a=2t,k=t for 1<=t<=24. These controls neither prove Levin's theorem nor supply its unspecified constant.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1055_proper_prefix_conductor_gcd/evidence/main.py
```

The full deterministic run uses exact integers and fractions and needs only the repository Python environment. Expected runtime is seconds to a minute. Checks remain active under `python -O`. A failed obligation exits nonzero. No private inputs, cached outputs, or external programs are required. The infinite argument and the limits of the finite checks are on the owning claim.
