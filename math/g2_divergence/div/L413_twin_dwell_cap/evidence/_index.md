---
name: g2_divergence/div/L413_twin_dwell_cap/evidence
desc: |
  Machine evidence for L413: exact fold-window geometry and the s/4
  sign identity, the cut chain walked in integer form through law
  depth with a full-preimage-set cross-check, the j-uniform
  Diophantine table covering every block to j = 4499 import-free,
  the L328 closure certificates, the first-hit receipts, the
  exhaustive twin census with cycle detection and the {5, 7}
  inventory, and a falsifier control. Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T17:21:22Z
updated: 2026-07-24T17:21:22Z
---

# g2_divergence/div/L413_twin_dwell_cap/evidence

[[g2_divergence/div/L413_twin_dwell_cap/_index|..]]

[[g2_divergence/div/L413_twin_dwell_cap/evidence/main.py|main.py]]:
Eight-leg exact verifier (int/Fraction in every verdict path, exit
0 = green, ~6 s full / ~0.5 s --quick): the fold-window geometry and
s/4 sign identity for j = 2..64, the L* closed form to j = 5000, the
gamma- backward chain walked in exact integer form through law depth
(j to 2000, with a full-preimage cross-check), the j-uniform
Diophantine table refuting window hits import-free to j = 4499, the
L328 closure certificates at the j = 95 crossover, the first-hit
receipts, the exhaustive twin block census with cycle detection
(cycle points exactly {5, 7} at j = 2), and a widened-window
falsifier control.

***

Run `python3 main.py --quick` (~0.5 s) or `python3 main.py` (full,
~6 s; extends the chain walk from j = 300 to j = 2000 and the twin
census from j = 12 to j = 14) from this folder.
