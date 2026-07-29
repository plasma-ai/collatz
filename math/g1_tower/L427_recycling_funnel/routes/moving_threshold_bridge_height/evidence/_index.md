---
name: g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/evidence
desc: |
  Exact-integer evidence for the W-uniform endpoint bridge law and the
  budget legs of its moving-threshold composition, with the
  countermodel harness whose honest surviving role the route's §3
  states.
tags: []
sources: []
status: open
created: 2026-07-29T20:00:00Z
updated: 2026-07-29T20:17:48Z
---

# g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/evidence

[[g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/_index|..]]

[[g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/evidence/main.py|main.py]]: ...

[[g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/evidence/results.json|results.json]]: ...

***

`main.py` uses standard-library exact integers only in every mathematical
decision.  It enumerates the required saturation skeletons
\(2^N-1,2^N-3,2^N-5\) for \(2\le N\le200\), mutation controls, real
finite orbit windows, abstract budget countermodels, both record-margin
schedules, the \(g\equiv1\) exact-realizer schedule, and two H2 schedules.

From this directory:

```sh
python3 main.py
```

The driver reads the sibling import row's evidence `results.json` for
one presence-and-green check; `--import-results` overrides the default
in-repo path.

`--output` changes the output destination; by default the driver writes
`results.json` beside itself.
