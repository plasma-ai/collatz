---
name: theory/g1_tower/L14489_sharp_twin_anchor_cost/evidence
desc: |
  Check all ten optimal counts through depth drop six and
  verify consecutive anchors on actual reflected orbits.
tags: []
sources: []
created: 2026-12-23T04:53:14Z
updated: 2026-12-23T04:56:43Z
---

# theory/g1_tower/L14489_sharp_twin_anchor_cost/evidence

[[theory/g1_tower/L14489_sharp_twin_anchor_cost/_index|..]]

[[theory/g1_tower/L14489_sharp_twin_anchor_cost/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L14489_sharp_twin_anchor_cost/evidence/main.py
~~~

Both modes use the same integer checks, taking about
a second with the standard library and repository checker.
The optional `--quick` flag retains every example.

The program verifies each floor by integer powers and
computes the anchors through the first potential maximum.
The examples must reach five within the search limit.
Two laps suffice because every later occurrence has a
smaller score than its preceding copy, and the final
listed five dominates all subsequent scores.
The [proof](../_proof.md) provides the infinite families
independently of this sample.
