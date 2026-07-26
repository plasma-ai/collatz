---
name: g2_divergence/c2/L432_level4_steered_witness/evidence/verify
desc: |
  Second-route check for L432 from the fresh-context adversarial
  round: a from-scratch verifier sharing zero code with the primary
  (explicit 81x81 source matrix with transpose apply, 3-color DFS
  acyclicity, own unfolding), both signs, plus decimal-bound
  tightness (the one-bit-weaker integer-power certificate fails),
  a 54-swap schedule-sensitivity sweep excluding vacuous checks,
  and a depth-14 modelhood prefix. Exit 0 = all legs pass.
tags: []
sources: []
created: 2026-07-24T03:18:43Z
updated: 2026-07-24T03:18:43Z
---

# g2_divergence/c2/L432_level4_steered_witness/evidence/verify

[[g2_divergence/c2/L432_level4_steered_witness/evidence/_index|..]]

[[g2_divergence/c2/L432_level4_steered_witness/evidence/verify/main.py|main.py]]:
From-scratch verifier sharing zero code with the primary: rigidity
and the certificate re-derived both signs through an explicit 81x81
transition matrix (entrywise S^T v <= lam v at lam = 44769/50000),
acyclicity by 3-color DFS with longest odd path exactly 4, exact
cap/anchor arithmetic, and the mirror identities. Adds the
decimal-bound tightness probe (the 8406-bit integer-power
certificate holds and the 8405 version fails), the 54-swap
schedule-sensitivity sweep, and unfolding to depth 14, beyond the
primary's 12.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the realization/level-4 band during L432's adversarial
verification round, delivered as a complete self-contained script
and committed here verbatim. It shares zero code with the primary
[[g2_divergence/c2/L432_level4_steered_witness/evidence/_index|evidence]]
harness: the operator is built as an explicit 81x81 source matrix
applied by transpose, acyclicity is checked by 3-color DFS on the
odd graph, and the unfolding is its own.

**What it closes.** Three probes beyond re-verification. Tightness:
the integer-power decimal-bound certificate is exactly tight -- the
8406-bit exponent holds and the 8405-bit version FAILS -- so no
slack is hiding arithmetic error. Sensitivity: 0 of 54 admissible
single-coordinate schedule swaps still certify lam with the pinned
v, so the entrywise Perron check is maximally sensitive and v is
genuinely tuned to sigma_4 (a vacuous-check scenario is excluded);
this leg also verifies non-tautologically the R1 size/class laws
and odd-children placement that the primary's prefix generator
holds by construction. Depth: the modelhood prefix is unfolded to
depth 14 (beyond the primary's 12) with all bounds holding and the
longest pure-odd run exactly 4.

**Running it.** `python3 main.py` (< 1 s; flags ignored -- quick
and full are identical; exit 0 = green).
