---
name: wall/wallb/d1/L295_flat_return_ledger/evidence/verify
desc: |
  Independent second route for L295: the five realized (19, 30)
  funded floor-segment witnesses replayed with T and D3 only —
  coast endpoints, coast-free interior, exact 31-point parity
  word, funded strictly with odd points >= 41, all five gains
  pinned. 5 checks, exit 0; quick = full, < 1 s.
tags: []
sources: []
created: 2026-07-24T01:57:24Z
updated: 2026-07-24T01:57:54Z
---

# wall/wallb/d1/L295_flat_return_ledger/evidence/verify

[[wall/wallb/d1/L295_flat_return_ledger/evidence/_index|..]]

[[wall/wallb/d1/L295_flat_return_ledger/evidence/verify/main.py|main.py]]:
replays the five realized (19, 30) funded floor-segment witnesses
with the evaluator alone — T steps plus the certified D3, independent
of `../main.py`'s word and segment machinery — checking coast
endpoints, a coast-free interior, the exact 31-point parity word,
strict funding with every odd point >= 41, and all five gains pinned.
Quick and full are identical (< 1 s; a fixed finite replay).

***

The replay is deliberately independent of main.py's word and
segment machinery: the evaluator is T plus the certified D3, and
the predicate is checked pointwise on the raw orbit.
