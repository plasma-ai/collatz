---
name: models_computation/L50_cousin_rig_state_datum/evidence
desc: |
  Machine evidence for L50 (3): the multiplicative orders
  ord_{2^j}(3), ord_{2^j}(5) and the saturation caps
  ord_{2^j}(m) 2^j computed exactly for j = 1..24 -- agreement at
  every j except the exact j = 2 separation (8 vs 4).
tags: []
sources: []
created: 2026-07-24T12:16:04Z
updated: 2026-07-24T12:16:04Z
---

# models_computation/L50_cousin_rig_state_datum/evidence

[[models_computation/L50_cousin_rig_state_datum/_index|..]]

[[models_computation/L50_cousin_rig_state_datum/evidence/main.py|main.py]]: Exact
saturation-cap arithmetic: ord_{2^j}(3) and ord_{2^j}(5) with the
caps ord_{2^j}(m) 2^j for j = 1..24 -- agreement at every j except
the j = 2 separation, exactly 8 vs 4.

***

`main.py` (deterministic, exact integers, exit 0 = green,
instant) computes the orders by direct iteration and checks the
cap agreement C1 and the j = 2 values C2.
