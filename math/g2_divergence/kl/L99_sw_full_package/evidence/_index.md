---
name: g2_divergence/kl/L99_sw_full_package/evidence
desc: |
  Machine evidence for L99: exact-integer verification of the order
  isomorphism g, track invariance of all preimages, the E/O backward
  maps with the BX3 iff, the BX2 transport laws at k <= 5, the two
  raw-residue label failures, the engine-root facts and BFS ancestry
  floors for roots 20 and 4, the S_W' h-track laws with Ax-P, and
  the S_W(3) instance end to end.
tags: []
sources: []
created: 2026-07-23T20:55:10Z
updated: 2026-07-24T02:07:41Z
---

# g2_divergence/kl/L99_sw_full_package/evidence

[[g2_divergence/kl/L99_sw_full_package/_index|..]]

[[g2_divergence/kl/L99_sw_full_package/evidence/main.py|main.py]]:
Exact-integer re-verification of every finite leg: g as the order isomorphism
onto G with |4 g(n) - 5n| <= 4, BX1/BX3 by exhaustive forward scan with BX2
transport at levels k <= 5, the raw-residue refutation, the engine roots 20 and
4 with the BFS ancestry floor in cleared-denominator form, the S_W' h-track
laws, and S_W(3) end to end. Well under a second quick (bounds 10^3), about a
second full (raw bounds 10^5).

[[g2_divergence/kl/L99_sw_full_package/evidence/verify/_index|verify/]]:
Second-route check for L99, preserved from the fresh-context adversarial
verification round: a full-floor sweep of statement (ii) at EVERY integer x in
[s~, 10^6] for both roots (the primary evidence checks one endpoint per root), a
fresh implementation of the untested S_W(5)/S_W(7) variants of statement (iii)
(partition, parity, order iso, BX1/BX3 forward-scan iffs, BX2 transport k <= 4),
deep-level BX2 at k = 9, and a gauge probe at eps = 5. Exit 0 = all attacks
survived.

***

Run `python main.py` (about a second; exhaustive raw-value scans to
10^5, label transport to 10^4) or `python main.py --quick` (bounds
10^3, well under a second). Exit 0 means every check passed. All
arithmetic is exact integer arithmetic; the checks re-verify each
finite leg of the claim independently of the proof text: sections 1-4
the package compliance of S_W, section 5 the engine roots and floors,
section 6 the parity-preserving variant, section 7 the m = 3 variant.

***
