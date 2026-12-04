---
name: theory/g0_cycles/L2174_averaging_integrality_obstruction/evidence
desc: >-
  Exact rational checks of the corrected averaging witness and all six candidate short words.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# theory/g0_cycles/L2174_averaging_integrality_obstruction/evidence

[[theory/g0_cycles/L2174_averaging_integrality_obstruction/_index|..]]

[[theory/g0_cycles/L2174_averaging_integrality_obstruction/evidence/main.py|main.py]]: ...

***

The entry point main.py and its local arithmetic helper solve the period-three weight equations for the six length-three exponent words with total five and check all displayed nonnegative weights and balanced corrections. Runtime is below one second. No cached outputs or external inputs are read, and all checks remain active under Python optimization. The period restriction has a separate written proof.

`util/README.md` describes the files in `util/`.
