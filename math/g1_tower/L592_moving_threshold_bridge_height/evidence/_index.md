---
name: g1_tower/L592_moving_threshold_bridge_height/evidence
desc: |
  Machine evidence for the moving-threshold bridge-height law, in two
  runnable legs under one aggregating entry point: the W-uniform
  endpoint bridge law with its budget legs, countermodels, and
  schedules (endpoint_law/), and the cross-window height recursion
  with the certified threshold collisions in both currencies
  (height_recursion_law/). The imported linear-forms bound (L591) is
  consumed as published and never sampled.
tags: []
sources: []
created: 2026-07-30T02:40:00Z
updated: 2026-07-30T02:57:02Z
---

# g1_tower/L592_moving_threshold_bridge_height/evidence

[[g1_tower/L592_moving_threshold_bridge_height/_index|..]]

[[g1_tower/L592_moving_threshold_bridge_height/evidence/endpoint_law/_index|endpoint_law/]]: Exact-integer evidence for the W-uniform endpoint bridge law and the
budget legs of its moving-threshold composition, with the
countermodel harness whose honest surviving role the claim's §3
states.

[[g1_tower/L592_moving_threshold_bridge_height/evidence/height_recursion_law/_index|height_recursion_law/]]: Exact-integer evidence for the cross-window height recursion
(H-REC)/(H-DROP), the derived caps (2.5)/(2.6), the certified
threshold collisions in both currencies, and five planted mutation
controls, over the full battery including the saturation skeletons.

[[g1_tower/L592_moving_threshold_bridge_height/evidence/main.py|main.py]]: The aggregating entry point: runs the endpoint_law and
height_recursion_law legs and fails if either fails.

***

Two legs, one contract each: deterministic, exact integers or
`fractions.Fraction` in every mathematical decision, exit 0 = green. The
top-level `main.py` runs both and fails if either fails. The endpoint leg
additionally reads L591's evidence `results.json` for one
presence-and-green check (`--import-results` on the leg overrides the
default in-repo path) — re-run L591's evidence first for a fully fresh
chain. The imported lower bound itself is not numerically tested: its real
constant is astronomical on every finite battery; the legs check the
specialization algebra, the exact bridge/floor/cap legs, and certified
threshold collisions, with planted mutations that must fire.
