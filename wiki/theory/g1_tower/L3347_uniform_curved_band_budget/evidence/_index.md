---
name: theory/g1_tower/L3347_uniform_curved_band_budget/evidence
desc: Exact uniform oscillation constants and compressed-source budgets at multiple phases of the curved clock.
tags: []
sources: []
created: 2026-10-27T01:46:04Z
updated: 2026-10-27T01:46:04Z
---

# theory/g1_tower/L3347_uniform_curved_band_budget/evidence

[[theory/g1_tower/L3347_uniform_curved_band_budget/_index|..]]

[[theory/g1_tower/L3347_uniform_curved_band_budget/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3347_uniform_curved_band_budget/evidence/main.py`
from the repository root. The driver verifies the positive cubic
decomposition and all rational budget constants, and computes source
extrema from whole blocks through depth 65536. It tests eight phases
per complete dyadic interval, with a smaller quick mode. These are
homogeneous budget checks, not nonzero-character minima. The source
is compressed exactly, and runtime is a few seconds.
