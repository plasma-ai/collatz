---
name: g2_divergence/c2/L432_level4_steered_witness/evidence
desc: |
  Machine evidence for L432: fresh re-verification of the two
  pinned steered witnesses -- rigidity scans with the mod-243
  integer-realization check, the entrywise left Perron law at
  lam = 44769/50000, cap and anchor arithmetic, odd-graph
  acyclicity (longest pure-odd run 4), the exact mirror relations
  -- plus a depth-12 modelhood prefix of the eps = -1 unfolding.
  ~0.05 s quick, ~0.1 s full.
tags: []
sources: []
created: 2026-07-23T22:37:10Z
updated: 2026-07-24T03:39:31Z
---

# g2_divergence/c2/L432_level4_steered_witness/evidence

[[g2_divergence/c2/L432_level4_steered_witness/_index|..]]

[[g2_divergence/c2/L432_level4_steered_witness/evidence/main.py|main.py]]:
From-scratch re-verification of the two pinned steered certificates: mod-81
lift rigidity and integer realization, the entrywise left Perron law at
lam = 44769/50000, odd-edge acyclicity, the cap arithmetic at root size
5161302, the sign mirror relation, and the depth-12 modelhood prefix.

[[g2_divergence/c2/L432_level4_steered_witness/evidence/verify/_index|verify/]]:
Second-route check for L432 from the fresh-context adversarial round: a
from-scratch verifier sharing zero code with the primary (explicit 81x81 source
matrix with transpose apply, 3-color DFS acyclicity, own unfolding), both signs,
plus decimal-bound tightness (the one-bit-weaker integer-power certificate
fails), a 54-swap schedule-sensitivity sweep excluding vacuous checks, and a
depth-14 modelhood prefix. Exit 0 = all legs pass.

***

`main.py` re-verifies the two pinned witnesses in `assets/` from
scratch; `--quick` covers the eps = -1 witness, the full run adds
eps = +1, the mirror relation, and the depth-12 modelhood prefix.
Exit 0 = green.
