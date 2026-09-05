---
name: theory/wall/wallb/excursion/L288_m1g_reduction_legs/evidence
desc: |
  Machine evidence for L288: the port identity on the completed
  window (r <= 5, E <= 40, e <= 24; 6,303 + 6,413 chains) with the
  mispaired-sign control (468 witnesses), independent BFS baselines
  both signs (r <= 8), the 36-tower RX2 battery with sharpness and
  maximality controls, and the RX3 self-loop legs (k <= 8) with the
  mod-9 exclusivity control. Exact integers; ~0.1 s in --quick and
  full (identical); exit 0 = green.
tags: []
sources: []
created: 2026-07-24T00:21:26Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/excursion/L288_m1g_reduction_legs/evidence

[[theory/wall/wallb/excursion/L288_m1g_reduction_legs/_index|..]]

[[theory/wall/wallb/excursion/L288_m1g_reduction_legs/evidence/main.py|main.py]]: ...

***

The suite re-runs every finite leg of the statement in exact
integer arithmetic: the completed RX1 window with its
mispaired-sign control, the independent BFS baselines, the RX2
tower battery with sharpness and maximality controls, and the
RX3 self-loop and exclusivity legs. Runtime ~0.1 s in both
--quick and full mode (identical); exit 0 = green.
