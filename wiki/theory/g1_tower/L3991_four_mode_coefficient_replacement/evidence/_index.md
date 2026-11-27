---
name: theory/g1_tower/L3991_four_mode_coefficient_replacement/evidence
desc: "Rebuild literal head recurrences, 245 singular replacement windows, exact inverse certificates and the dyadic Schur obstruction."
tags: []
sources: []
created: 2026-10-29T07:45:00Z
updated: 2026-10-29T08:00:06Z
---

# theory/g1_tower/L3991_four_mode_coefficient_replacement/evidence

[[theory/g1_tower/L3991_four_mode_coefficient_replacement/_index|..]]

[[theory/g1_tower/L3991_four_mode_coefficient_replacement/evidence/main.py|main.py]]: ...

***

The replay is author evidence, not independent verification. Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3991_four_mode_coefficient_replacement/evidence/main.py
```

The default is the full coverage described in the program's docstring; `--quick` runs its explicitly smaller ranges. The entry point rebuilds its mathematical inputs and writes only to ignored `output/`. Its failure checks survive `python -O`. Passing this finite replay does not remove any quantified hypothesis from the owning claim.
