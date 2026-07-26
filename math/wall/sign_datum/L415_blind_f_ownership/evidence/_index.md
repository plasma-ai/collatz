---
name: wall/sign_datum/L415_blind_f_ownership/evidence
desc: |
  Machine evidence for L415 (iii): the standard-model valuation
  law v2(3^N + 1) = 2 (N odd) / 1 (N even) verified by direct
  exact-integer valuation over N = 1..4000 (--full: 40000), plus
  the two mod-8 congruences that prove it.
tags: []
sources: []
created: 2026-07-24T12:16:04Z
updated: 2026-07-24T12:16:04Z
---

# wall/sign_datum/L415_blind_f_ownership/evidence

[[wall/sign_datum/L415_blind_f_ownership/_index|..]]

[[wall/sign_datum/L415_blind_f_ownership/evidence/main.py|main.py]]: Exhaustive
exact-integer check of the valuation law v2(3^N + 1) = 2 (N odd) / 1 (N even)
and its mod-8 mechanism over N = 1..4000 (`--full`: 40000).

***

`main.py` (deterministic, exact integers, exit 0 = green,
seconds) checks C1/C2 (the valuation law at odd/even N) and C3
(the mod-8 mechanism) over the exhaustive range; the law bounds
v2(3^N + 1) by 2 in the standard model, which is what makes
clause (i)'s cofinal-valuation models non-elementary.
