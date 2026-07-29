---
name: wall/wallb/d1/L295_flat_return_ledger/evidence
desc: |
  Machine evidence for L295: FR0 both directions at every windowed
  battery point (128 coasts, 1,517 converse witnesses, 20 boundary
  hits), the ledger identity and funded-density form at all 121
  segments (5 funded, 116 violating unfunded), the RL1 replay and
  display-constant tables, the run-entry lemma (exhaustive k <
  5000 + 71 chain exits), the corridor certificates with the
  synthetic M = 1 kill, and FR-c. 14 checks, exact integers; quick
  ~1 s, full ~1.2 s, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:57:24Z
updated: 2026-07-24T01:57:54Z
---

# wall/wallb/d1/L295_flat_return_ledger/evidence

[[wall/wallb/d1/L295_flat_return_ledger/_index|..]]

[[wall/wallb/d1/L295_flat_return_ledger/evidence/main.py|main.py]]: Exact
integer verification of the six FR legs on the re-derived census
battery: the FR0 future-quiet certificate both directions (128
coasts, 1,517 converse witnesses, 20 boundary hits), the OL2
ledger identity and funded-density form at all 121 segments (5
funded, all 116 unfunded violating as negative control), the RL1
replay and exact display-constant tables, the run-entry lemma
(exhaustive k < 5000 plus 71 in-vivo chain exits), the run-cap
density and corridor certificates with the synthetic M = 1 kill,
and the FR-c certificate. Quick ~1 s, full ~1.2 s.

[[wall/wallb/d1/L295_flat_return_ledger/evidence/verify/_index|verify/]]:
Independent second route for L295: the five realized (19, 30) funded
floor-segment witnesses replayed with T and D3 only — coast endpoints,
coast-free interior, exact 31-point parity word, funded strictly with odd
points >= 41, all five gains pinned. 5 checks, exit 0; quick = full, < 1 s.

***

main.py is self-contained on the shared tools harness; full mode
pins the committed author-battery figures exactly, --quick relaxes
counts to floors and truncates DEEPTOP. verify/ replays the
five realized (19, 30) witnesses of the claim page's addendum with
T + D3 only — an independent leg, no word machinery. Verifier
coverage of the same terrain (both corridor certificates
recomputed from scratch; a corruption control showing the residue
bound is load-bearing) is independent of this estate.
