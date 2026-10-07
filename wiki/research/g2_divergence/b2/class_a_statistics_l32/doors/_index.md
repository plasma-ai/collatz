---
name: research/g2_divergence/b2/class_a_statistics_l32/doors
desc: |
  Doors of L32: the walled C2-slack allocation attack (spend Ax3's
  full N^(1/2) budget on heavy words -- dies against the proof's
  counting at fixed depth and at its depth k* ~ 0.35 log2 N) and the
  dormant sharper-constants program (rate toward D(11/20 || 1/2), dip
  exponent toward ~0.896 under Ax3's depth cap, short of log 3 / log 4).
tags: []
sources: []
created: 2026-07-23T20:10:07Z
updated: 2026-10-07T22:30:44Z
---

# research/g2_divergence/b2/class_a_statistics_l32/doors

[[research/g2_divergence/b2/class_a_statistics_l32/_index|..]]

[[research/g2_divergence/b2/class_a_statistics_l32/doors/c2_slack_allocation/_index|c2_slack_allocation/]]: Walled door: refute the theorem by designing a class-A member that
allocates Ax3's full C2 N^(1/2) slack to every heavy itinerary
word, inflating the heavy mass past the claimed density. Walled by
the proof's own counting: at fixed depth the slack totals o(N),
and part (ii) counts at depth k* = ceil((7/20) log2 N), inside
Ax3's k <= (1/2) log2 N range, where at most 2 N^(7/20) words
carry slack, so the slack mass is O(N^0.85) -- no member of A can
beat the bound.

[[research/g2_divergence/b2/class_a_statistics_l32/doors/sharper_constants/_index|sharper_constants/]]: Dormant door: sharpen the shipped constants -- push the stopping
rate exp(-k/200) toward the true binomial rate D(11/20 || 1/2) ~
0.0050084, take gamma closer to 1/2 to lower the dip exponent
theta = 0.97 (toward ~0.896 under Ax3's depth cap, short of the
Korec exponent log 3 / log 4 ~ 0.7924), and quantify the axiom
constants' entry into the thresholds. Nothing blocks it; no
consumer needs it -- the claim's content is axiomatic sufficiency,
not constants.

***

One walled door and one dormant door. The allocation door hosts the
strongest recorded attack on the theorem (spend the equidistribution
slack adversarially); its failure analysis is the proof's own counting
and calibrates why the N^(1/2) budget admits sparse witnesses but not
bulk fakes. The constants door is a refinement program awaiting a
rate-sensitive consumer.
