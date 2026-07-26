---
name: g2_divergence/bx/L156_wsat_engine_witness/evidence
desc: |
  Machine evidence for L156: the surgered backward trees at the
  canonical fenced roots both gauges (compliance, violation,
  ratio-floor, and injectivity checks on the box), the fence
  verification by exact cycle detection, the periodic-root
  refutation of the unfenced form reproduced (lap slopes 8/9 and
  2048/2187), the drift recursion, and the breakage-zone placement
  integers.
tags: []
sources: []
created: 2026-07-23T21:55:00Z
updated: 2026-07-24T03:42:02Z
---

# g2_divergence/bx/L156_wsat_engine_witness/evidence

[[g2_divergence/bx/L156_wsat_engine_witness/_index|..]]

[[g2_divergence/bx/L156_wsat_engine_witness/evidence/main.py|main.py]]:
Exact verifier (exit 0 = green, < 0.5 s both modes): builds the surgered
backward trees at the canonical fenced roots (8 at +1, 4 at -1) to depth
14 (--quick 10) and checks, edge by edge, genuine labels, Lemma-S
saturation, 2-Lipschitz with the size floor, the (D1)/(D2) windows, the
(2/3)C1 violation and additive gap, the ratio floor with injectivity, and
the fence itself by exact cycle detection. Also reproduces the
periodic-root refutation of the unfenced form (lap slopes exactly 8/9 and
2048/2187, injectivity failing at root 10), the drift recursion, and the
breakage-zone placement integers. Integers and Fractions only.

[[g2_divergence/bx/L156_wsat_engine_witness/evidence/verify/_index|verify/]]:
Second-route check for L156 from the fresh-context adversarial round: a
periodic-root completeness sweep over all admissible labels <= 2e5 both gauges
(the walled unfenced door's witness lists are complete in range), the
general-quantifier region the primary skips (five (C1, S0) pairs including the
tight boundary, at five non-canonical non-periodic roots per gauge), independent
lap-map recomposition, and a depth-17 injectivity probe. Exit 0 = all attacks
survived.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0
= green; < 0.5 s both modes -- `--quick` builds the boxes to depth
10, full to depth 14) checks, per gauge at the canonical fenced
roots (8 at +1, 4 at -1) with instance (C1, S0) = (3, 10): labels
genuine (the forward map returns every tree child to its parent);
the Lemma-S branch saturated at every O-edge; 2-Lipschitz with
equality at E-edges and the size floor s >= 2C1; the (D1)/(D2)
window identities in s~ (E slack exactly 2C1, O saturated); the
violation s(O) - (2/3)s == (2/3)C1 and the additive gap
(2/3)C1 + eps/3 per O-edge; the ratio floor s/label >=
min(S0/u0, 2C1) with per-edge monotonicity at +1 and label
distinctness on the box; and THE FENCE (both roots non-periodic by
exact cycle detection). It then reproduces the refutation of the
unfenced form (the five eps = -1 roots {10, 34, 68, 82, 136} are
periodic with contracting lap slopes exactly 8/9 and 2048/2187;
u0 = 2 at +1 is periodic; the tree from 10 revisits label 10), and
closes with the drift recursion and the breakage-zone placement
integers for the exponent-mode door.
