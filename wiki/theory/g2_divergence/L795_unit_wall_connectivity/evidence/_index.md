---
name: theory/g2_divergence/L795_unit_wall_connectivity/evidence
desc: |
  Exhaustive small periodic field words check zero-row persistence, the
  connected unit graph, finite zero-square components and their frames.
  The global arbitrary-sequence statement rests on its written proof.
tags: []
sources: []
created: 2026-10-21T00:13:43Z
updated: 2026-10-21T00:13:43Z
---

# theory/g2_divergence/L795_unit_wall_connectivity/evidence

[[theory/g2_divergence/L795_unit_wall_connectivity/_index|..]]

[[theory/g2_divergence/L795_unit_wall_connectivity/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g2_divergence/L795_unit_wall_connectivity/evidence/main.py`
from the repository root. Both modes exhaust words over F_2 of periods
1 through 6, F_3 of periods 1 through 4, and F_5 of periods 1 through
3. These are 401 specified words, without requiring that their supplied
period be primitive. Direct exact determinants, reduced in the field,
are computed through row P+1. Graph traversal and zero-component tests
are independent of the algebraic proof. The L790 determinant helper,
standard library and `tools` are the only dependencies. No files are
written. Expected runtime is a few seconds. The evidence establishes
no path-length bound and confers no independent tier.
