---
name: wall/drift/L134_depth_capacity_ledger/evidence
desc: |
  Machine evidence for L134: the span transport identity on dense
  span grids of long rides, the depth cap on a germ x value grid,
  the ledger at thousands of span-x-germ instances, both funding
  caps on pre-periodic spans with a repeated-value negative
  control that violates the cap, every (iv) certificate as an
  exact comparison (including base balance computed from the
  orbit), and the 5x+1 mirror identity.
tags: []
sources: []
created: 2026-07-23T20:34:09Z
updated: 2026-07-23T20:34:09Z
---

# wall/drift/L134_depth_capacity_ledger/evidence

[[wall/drift/L134_depth_capacity_ledger/_index|..]]

[[wall/drift/L134_depth_capacity_ledger/evidence/main.py|main.py]]:
Exact int/Fraction verifier (no floats, exit 0 = green, ~0.5 s full /
~0.2 s --quick): the span transport identity on dense grids of the
27-orbit (full mode adds 15099), the depth cap on a germ x value
grid, the ledger display at thousands of span-x-germ instances, both
funding caps on pre-periodic spans with a cycle-span negative control
and the sharp P_S = C(3) equality case, every (iv) certificate as an
exact comparison including the base-balance identity on the
trivial-cycle span, and the 5x+1 mirror identity on sampled spans.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit
0 = green; `--quick` ~0.2 s, full ~0.5 s) checks, in order: the
span identity (i) on a dense span grid (all prefixes plus a stride
grid) of the C-ride of 27, full mode adding 15099; the depth cap
2^{v_2(qn-r)} <= |qn-r| <= qn + |r| on a germ x value grid; the
ledger (ii) at every span-x-germ instance of the grid (11k+
instances, count asserted > 1000); both funding caps of (iii) on
pre-periodic spans only, with odd values verified distinct, and the
negative control — a cycle-containing span of the same orbit has
repeated odd values AND violates P_S <= C(k_S), so the distinctness
hypothesis is real; the (iv) certificates as exact comparisons
(3^8 < 2^13, 3*(10/9) < 4, the identity 3*(10/9)/4 = 5/6,
6^4 > 2*5^4, 5^16 > 2^35) with the base-balance factor computed
from the orbit of 1 itself; and the 5x+1 mirror identity on
sampled spans of the mirror ride of 7. The log shape of (iii)
rides L63's certificate chain, evidenced on the L63 page.
