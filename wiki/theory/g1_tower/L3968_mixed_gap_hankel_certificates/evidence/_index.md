---
name: theory/g1_tower/L3968_mixed_gap_hankel_certificates/evidence
desc: Exact polynomial reconstruction, complete content and original-source valuation checks, with signed, multiplier-five and bounded-defect controls.
tags: []
sources: []
created: 2026-10-28T09:00:54Z
updated: 2026-10-28T09:00:54Z
---

# theory/g1_tower/L3968_mixed_gap_hankel_certificates/evidence

[[theory/g1_tower/L3968_mixed_gap_hankel_certificates/_index|..]]

[[theory/g1_tower/L3968_mixed_gap_hankel_certificates/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3968_mixed_gap_hankel_certificates/evidence/main.py`
from the repository root. The default run reconstructs degrees
2, 4, 6, 8 and 10 on the slope-six family; the quick run keeps 2 and 4.
Both modes check multiplier-five and actual cyclic controls, a complete
original prefix, and the bounded-defect failure. Arithmetic is rational
and integral, using python-flint and the retained source-residue helper
from L3967/L3966. No external files are needed. The run takes seconds.

Interpolation is checked at an extra point. All coefficients, the full gcd,
independently reconstructed ordinary-letter source, exact nonzero value,
fixed-prefix substitution and primitive coefficient norm are recomputed.
The analytical proof, rather than these finite orders, supplies the
all-order valuation, height estimate and irrationality conclusion.
