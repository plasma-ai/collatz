---
name: g1_tower/L578_clearance_financing_cap/evidence
desc: |
  Exact-integer re-derivation of the financing cap from the
  definitions: the tau-form and exact (E, O)-form certificates, the
  even-step budget 32^E < 8·x_e^3, L521(e)'s own integer form on the
  same windows, the canonical-witness and score-drop legs, and the
  neighboring rows' finite content on the same machinery, with
  mutation controls.
tags: []
sources: []
created: 2026-07-29T14:30:41Z
updated: 2026-07-29T14:30:41Z
---

# g1_tower/L578_clearance_financing_cap/evidence

[[g1_tower/L578_clearance_financing_cap/_index|..]]

[[g1_tower/L578_clearance_financing_cap/evidence/main.py|main.py]]: ...

***

***

`main.py` re-derives orbit machinery, D3, anchors, pd, and the clearance
from the definitions, then checks this claim's legs in sections S2 (the
reduction frame and tau-form certificates on every seed in [1, 3000) plus
2^60 − 1, 2^101 − 1, 27, 703, 26623) and S7 (the exact (E, O)-form
certificate, the even-step budget, and the tail-floor form on 47,523
witness windows). The remaining sections re-check neighboring rows' finite
content on the same machinery, so the whole account is one coherent
computation; the printed section results state what fired and what did
not. Standard library only, exact integers and Fractions, deterministic,
about a minute. Exit 0 = green.
