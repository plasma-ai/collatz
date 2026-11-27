---
name: theory/g1_tower/L3337_unweighted_term_jet_index/evidence
desc: |
  Exact Hermite indices and Taylor-column witnesses for the unweighted permutation-product lattice.
tags: []
sources: []
created: 2026-10-26T12:00:00Z
updated: 2026-10-26T12:07:41Z
---

# theory/g1_tower/L3337_unweighted_term_jet_index/evidence

[[theory/g1_tower/L3337_unweighted_term_jet_index/_index|..]]

[[theory/g1_tower/L3337_unweighted_term_jet_index/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g1_tower/L3337_unweighted_term_jet_index/evidence/main.py
```

This deterministic exact-arithmetic check uses python-flint and the shared
Checker. It recomputes every permutation product at n=3,...,6 for
three convex clock families and rho=1. It checks Hermite transforms,
the full lattice and witness dyadic indices, and every normalized
Taylor column of the explicit witnesses. The varying odd slopes and
unit tails test the argument beyond identical affine coefficients.
It normally takes less than a minute and requires no external input.
The integer rho is deliberate: the theorem is an index statement and
must not purport to exclude an integer bank.
