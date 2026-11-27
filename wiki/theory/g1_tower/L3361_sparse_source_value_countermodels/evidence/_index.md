---
name: theory/g1_tower/L3361_sparse_source_value_countermodels/evidence
desc: "Exact carries and both rational evaluations in the two sparse countermodels."
tags: []
sources: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T15:56:59Z
---

# theory/g1_tower/L3361_sparse_source_value_countermodels/evidence

[[theory/g1_tower/L3361_sparse_source_value_countermodels/_index|..]]

[[theory/g1_tower/L3361_sparse_source_value_countermodels/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3361_sparse_source_value_countermodels/evidence/main.py`.
In less than a second, exact Fraction and integer arithmetic construct
24 square-position blocks of the one-value example and 16 two-deposit
blocks of the two-value example, for a=3 and 5. Every complete-prefix
carry, growing individual coefficient valuation, positive split and power-of-two endpoint sum
is checked. The first failures of the actual word condition are retained.
No inputs outside the ordinary clone or cached outputs are read; no
quick reduction is offered. Infinite convergence, rationality exclusion
and the density-one statement use the written recursions and proof.
