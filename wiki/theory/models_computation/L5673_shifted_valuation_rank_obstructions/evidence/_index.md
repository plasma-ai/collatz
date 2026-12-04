---
name: theory/models_computation/L5673_shifted_valuation_rank_obstructions/evidence
desc: "Exact reproducible checks for L5673."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-12-04T04:00:12Z
---

# theory/models_computation/L5673_shifted_valuation_rank_obstructions/evidence

[[theory/models_computation/L5673_shifted_valuation_rank_obstructions/_index|..]]

[[theory/models_computation/L5673_shifted_valuation_rank_obstructions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5673_shifted_valuation_rank_obstructions/evidence/main.py
```

The sole required input is `assets/balances.json`. Standard-library integer
products and `tools.Checker` verify the three identities, transition domains,
totals, positive conductors, height bounds, and different coordinate multisets.
All four native control cycles are checked at shifts `0,1,2`. Expected runtime
is below one second, including under optimized Python. The weights were found
by finite linear programming and rational recovery; neither a solver nor its
discovery outputs are required to check the mathematical certificates.

`assets/README.md` describes the files in `assets/`.
