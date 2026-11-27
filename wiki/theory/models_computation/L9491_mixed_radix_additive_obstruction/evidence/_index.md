---
name: theory/models_computation/L9491_mixed_radix_additive_obstruction/evidence
title: "Exact finite calibration of the mean obstruction"
desc: "Integer families, AP-window counts and periodic-centre blocks calibrate the analytic proof; native cycles are negative controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:09:53Z
---

# Exact finite calibration of the mean obstruction

[[theory/models_computation/L9491_mixed_radix_additive_obstruction/_index|..]]

[[theory/models_computation/L9491_mixed_radix_additive_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/models_computation/L9491_mixed_radix_additive_obstruction/evidence/main.py
```

The run takes a few seconds and uses exact integers and rational numbers. Quick mode has the same coverage. It rebuilds 784 cylinder transfers, 1560 AP-window tests, 128 cyclic block-count tests, 240 odd chains, 150 backward centre blocks and 200 halving blocks. Four native cousin cycles have odd margin totals 2, 7, 3 and 3; scalar differences telescope on each.

Every check stays active with Python optimization enabled. These tests calibrate finite formulas, not the asymptotic theorem or an independent review. The [analytic proof](../_proof.md) supplies the limiting argument.
