---
name: theory/g1_tower/L3992_integral_four_mode_inverse/evidence
desc: "Reconstruct both exact Smith counterexamples to universal weighted inverse integrality."
tags: []
sources: []
created: 2026-10-29T07:45:00Z
updated: 2026-10-29T08:00:06Z
---

# theory/g1_tower/L3992_integral_four_mode_inverse/evidence

[[theory/g1_tower/L3992_integral_four_mode_inverse/_index|..]]

[[theory/g1_tower/L3992_integral_four_mode_inverse/evidence/main.py|main.py]]: ...

***

The replay is author evidence, not independent verification. Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3992_integral_four_mode_inverse/evidence/main.py
```

The default is the full coverage described in the program's docstring; `--quick` runs its explicitly smaller ranges. The entry point rebuilds its mathematical inputs and writes only to ignored `output/`. Its failure checks survive `python -O`. Passing this finite replay does not remove any quantified hypothesis from the owning claim.

`assets/witnesses.json` holds the exact parameters and ordered Smith valuations. The checker reconstructs the matrices and compares every valuation; the asset is a witness to verify, not a success receipt.
