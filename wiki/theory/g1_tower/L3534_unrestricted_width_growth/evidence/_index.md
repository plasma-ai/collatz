---
name: theory/g1_tower/L3534_unrestricted_width_growth/evidence
desc: "Deterministic exact construction and nondegeneracy certificates for signed and positive packets at fixed banks."
tags: []
sources: []
created: 2026-10-26T22:15:00Z
updated: 2026-10-26T22:23:00Z
---

# theory/g1_tower/L3534_unrestricted_width_growth/evidence

[[theory/g1_tower/L3534_unrestricted_width_growth/_index|..]]

[[theory/g1_tower/L3534_unrestricted_width_growth/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L3534_unrestricted_width_growth/evidence/main.py
```

The standard-library construction and repository evidence harness check
both coefficient sets, all three banks M=1,7,12345, and all six widths
w=4,8,16,32,64,128: 36 packets in total. Each odd-residue table is
checked for complete coverage. Every packet has its exact valuation,
envelope, coefficient product, strictly increasing correction clocks,
and prefix-valuation certificate checked. All nonempty subsets are
also enumerated for w<=8. Every check survives Python optimization.
The run takes a few seconds; it needs no external input or cached output.

These are finite tests of the construction. The all-width asymptotic
and the implication of the prefix certificate are proved on the
[owning proof page](../_proof.md).
