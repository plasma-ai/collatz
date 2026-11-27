---
name: theory/models_computation/tao_power_rate/L1157_white_mark_kernel/evidence
title: "Exact dyadic white-point enclosures"
desc: "Independent word enumeration and recomputation of 34 retained sampled enclosures."
tags: []
sources: []
created: "2026-10-24T13:14:20Z"
updated: 2026-10-24T13:14:24Z
---

# Exact dyadic white-point enclosures

[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_index|..]]

[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/evidence/main.py|main.py]]: ...

***

The [sample asset](assets/weighted_samples.json) stores exact frequencies, cutoffs, dyadic numerator endpoints and denominators for 34 frequency-level pairs. It contains five powers and frequency one at each of levels 40,80,160,320,640, plus two relaxed-budget search frequencies at levels 80 and 160. The checker independently enumerates 20 small cases and recomputes all retained enclosures, with integer probability and residue arithmetic. Quick mode retains all 20 enumerations and six level-40 samples. Neither mode maximizes over all frequencies or certifies an asymptotic rate. Full runtime is under a minute.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1157_white_mark_kernel/evidence/main.py

All failures produce a nonzero exit, including under optimized Python. These are author checks, not independent review.
