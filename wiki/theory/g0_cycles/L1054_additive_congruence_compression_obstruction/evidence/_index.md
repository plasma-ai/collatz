---
name: theory/g0_cycles/L1054_additive_congruence_compression_obstruction/evidence
desc: "Exact executable author evidence for L1054."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1054_additive_congruence_compression_obstruction/evidence

[[theory/g0_cycles/L1054_additive_congruence_compression_obstruction/_index|..]]

[[theory/g0_cycles/L1054_additive_congruence_compression_obstruction/evidence/main.py|main.py]]: ...

***

Enumerates all bit assignments at prime K=5,7,11,13,17, checking exact family cardinalities, primitive positive words, pairwise distinct numerators, 0<rho<K Delta, and at most K words per residue. The proof establishes the general counting obstruction.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1054_additive_congruence_compression_obstruction/evidence/main.py
```

The full deterministic run uses exact integers and fractions and needs only the repository Python environment. Expected runtime is seconds to a minute. Checks remain active under `python -O`. A failed obligation exits nonzero. No private inputs, cached outputs, or external programs are required. The infinite argument and the limits of the finite checks are on the owning claim.
