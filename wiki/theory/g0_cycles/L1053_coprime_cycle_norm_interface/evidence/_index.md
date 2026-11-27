---
name: theory/g0_cycles/L1053_coprime_cycle_norm_interface/evidence
desc: "Exact executable author evidence for L1053."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1053_coprime_cycle_norm_interface/evidence

[[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_index|..]]

[[theory/g0_cycles/L1053_coprime_cycle_norm_interface/evidence/main.py|main.py]]: ...

***

Checks the balanced (41,65) unit collapse, exact quotient/orbit coefficient identities on three specified words, and normalized integer norms for the negative 3x+1 and positive 5x+1 control cycles. Bareiss elimination uses exact integers. The proof, not this finite check, establishes the general norm interface.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface/evidence/main.py
```

The full deterministic run uses exact integers and fractions and needs only the repository Python environment. Expected runtime is seconds to a minute. Checks remain active under `python -O`. A failed obligation exits nonzero. No private inputs, cached outputs, or external programs are required. The infinite argument and the limits of the finite checks are on the owning claim.
