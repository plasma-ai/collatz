---
name: theory/g0_cycles/L1051_repeated_motif_divisor_exclusion/evidence
desc: "Exact executable author evidence for L1051."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1051_repeated_motif_divisor_exclusion/evidence

[[theory/g0_cycles/L1051_repeated_motif_divisor_exclusion/_index|..]]

[[theory/g0_cycles/L1051_repeated_motif_divisor_exclusion/evidence/main.py|main.py]]: ...

***

Checks the explicit nonunit identities, their failed converse, the cutoff and monotonicity inequalities, and the complete h=1,2,3, p,q>=1, hp+q<340 necessary-test remainder. The proof handles q=0 and h>=4 without a search.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1051_repeated_motif_divisor_exclusion/evidence/main.py
```

The full deterministic run uses exact integers and fractions and needs only the repository Python environment. Expected runtime is seconds to a minute. Checks remain active under `python -O`. A failed obligation exits nonzero. No private inputs, cached outputs, or external programs are required. The infinite argument and the limits of the finite checks are on the owning claim.
