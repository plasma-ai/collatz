---
name: theory/g0_cycles/L1056_small_raw_cycle_norm/evidence
desc: "Exact executable author evidence for L1056."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1056_small_raw_cycle_norm/evidence

[[theory/g0_cycles/L1056_small_raw_cycle_norm/_index|..]]

[[theory/g0_cycles/L1056_small_raw_cycle_norm/evidence/main.py|main.py]]: ...

***

Recomputes the complete (61,97) word, conductor, numerator, gcd, exact odd norm before and after a unit transform, rational cyclic bounds, level decoration, 21-term support, and sample integer monomial correction controls. The proof extends the support and multiplicativity conclusions to arbitrary coefficients; the samples alone do not establish those universal statements.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1056_small_raw_cycle_norm/evidence/main.py
```

The full deterministic run uses exact integers and fractions and needs only the repository Python environment. Expected runtime is seconds to a minute. Checks remain active under `python -O`. A failed obligation exits nonzero. No private inputs, cached outputs, or external programs are required. The infinite argument and the limits of the finite checks are on the owning claim.
