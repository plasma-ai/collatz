---
name: g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/height_recursion_law/evidence
desc: |
  Exact-integer evidence for the cross-window height recursion
  (H-REC)/(H-DROP), the derived caps (2.5)/(2.6), the certified
  threshold collisions in both currencies, and five planted mutation
  controls, over the full battery including the saturation skeletons.
tags: []
sources: []
status: open
created: 2026-07-29T21:00:00Z
updated: 2026-07-29T20:17:48Z
---

# g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/height_recursion_law/evidence

[[g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/height_recursion_law/_index|..]]

[[g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/height_recursion_law/evidence/main.py|main.py]]: ...

[[g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/height_recursion_law/evidence/results.json|results.json]]: ...

***

`main.py` uses standard-library exact integers and `fractions.Fraction`
only in every mathematical decision.  It checks (H-REC), (H-DROP),
(2.5), (2.6), the standing per-window budgets, and the bridge identity
on every consecutive-pd window pair and every \(J\le4\) stretch of the
battery — odd seeds below 2000, the long orbits, the Mersenne seeds,
and the saturation skeletons \(2^N-1,2^N-3,2^N-5\) for
\(2\le N\le200\) — certifies the \(K_M\), \(H_0^M\), and \(K_1\)
threshold collisions by rational \(\log_2\) brackets, and requires all
five planted mutations to fire.  From this directory:

```sh
python3 main.py
```

The driver writes `results.json` beside itself.
