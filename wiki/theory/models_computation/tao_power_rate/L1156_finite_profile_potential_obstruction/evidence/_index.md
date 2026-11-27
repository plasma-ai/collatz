---
name: theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/evidence
title: "Exact profile aliases at separate frequencies"
desc: "Finite exact transition and profile checks, with deliberately different intermediate frequencies."
tags: []
sources: []
created: "2026-10-24T13:14:20Z"
updated: 2026-10-24T13:14:24Z
---

# Exact profile aliases at separate frequencies

[[theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/_index|..]]

[[theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/evidence/main.py|main.py]]: ...

***

Full mode tests K=0,2,8,16, both with the base profile and with five binary digits and three ternary digits retained. Quick mode uses K=0,16. Every transition is checked separately, and the checker verifies that the intermediate frequencies differ. Their total depth is not an actual one-frequency chain depth. The asymptotic potential obstruction is proved in the accompanying text. Runtime is a few seconds.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/evidence/main.py

All failures produce a nonzero exit, including under optimized Python. These are author checks, not independent review.
