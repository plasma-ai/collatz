---
name: wall/value_floors/L311_cone_nesting_death/evidence
desc: |
  Machine evidence for L311: strict-tightening count equals the
  anchor index at every realized coast anchor, the quantum reads
  depth off the coast stratum (teeth), and the 2^j family
  realizes exactly j - 1 coasts up to j = 200 with the boundary
  values D3(2) = 1, D3(1) = 3 pinned. Quick ~0.5 s, full ~1 s;
  exit 0 = green.
tags: []
sources: []
created: 2026-07-23T23:19:05Z
updated: 2026-07-23T23:19:05Z
---

# wall/value_floors/L311_cone_nesting_death/evidence

[[wall/value_floors/L311_cone_nesting_death/_index|..]]

[[wall/value_floors/L311_cone_nesting_death/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green, ~1 s full / ~0.5 s --quick):
the strict-tightening count equals the anchor index at every realized
coast anchor of the orbit battery (universality), the quantum
2g - 3 dv differs from 2g at realized non-coast pd pairs (teeth), and
the T-orbit of 2^j carries exactly j - 1 coasts up to j = 200 with
the boundary values D3(2) = 1, D3(1) = 3 pinned (the no-wall family).

***

The universality leg realizes the collapse's consequence (count
equals index) on live coast anchors; the teeth leg confirms the
quantum reads depth off the coast stratum, so the collapse is a
coast fact rather than an artifact of the counter; the family leg
pins the no-wall construction exactly, including the two boundary
values that stop the coast count at j - 1.
