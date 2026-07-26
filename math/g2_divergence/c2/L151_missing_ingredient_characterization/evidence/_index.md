---
name: g2_divergence/c2/L151_missing_ingredient_characterization/evidence
desc: |
  Machine evidence for L151: the chain identity on assorted chains
  (both signs, closed and open), the both-signs pin computations,
  the {5,7} and 17-cycle relations re-derived from orbit machinery,
  an independent box-scoped cycle census, the closed-vs-open lattice
  dichotomy on an exhaustive fertile-start box, and the 3-power-tail
  counterexamples. Exact arithmetic; ~0.2 s quick, ~15 s full.
tags: []
sources: []
created: 2026-07-23T22:54:23Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/c2/L151_missing_ingredient_characterization/evidence

[[g2_divergence/c2/L151_missing_ingredient_characterization/_index|..]]

[[g2_divergence/c2/L151_missing_ingredient_characterization/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.2 s, full ~15 s): exact checks of the
chain identity on assorted chains (both signs, closed and open), the both-signs
pin computations, the {5, 7} and 17-cycle closed relations re-derived from own
orbit machinery, an independent box-scoped cycle census, the closed-vs-open
lattice dichotomy on an exhaustive fertile-start box, and the 3-power-tail
counterexamples.

***

All checks are exact (integers and Fractions; no floats) and
re-derive their objects from own orbit machinery rather than
hardcoding: cycle supports come from revisit detection, deposits
from termwise products, and the census scans every odd start in its
box. `--quick` shrinks the census box from 10^5 (period cap 10^4)
to 10^4 (cap 10^3); everything else is identical on both paths. The
hypothesis (statement part I) and MI-1 (part III) are not
machine-checkable and are not touched; the flank theorems carry
their own evidence estates.
