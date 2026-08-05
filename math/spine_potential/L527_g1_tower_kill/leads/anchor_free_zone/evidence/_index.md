---
name: spine_potential/L527_g1_tower_kill/leads/anchor_free_zone/evidence
desc: |
  One checker leg: the two ceiling forms verified on 600,000 orbit
  checks and the LOCK at 149,941 odd points; the subsumption test's
  windows for three ladder regions at four seed scales plus window 4818
  at M = 2^2000 - 1 under a hard inventory-cap assertion; closed-form
  certificates with exact rational brackets; both filed censuses re-run
  red-capable; and the tightness probe. Every result asserted against
  the exact vector; firing controls each exit nonzero; exit 0 =
  all-green.
tags: []
sources: []
created: 2026-07-31T09:02:33Z
updated: 2026-07-31T09:02:33Z
---

# spine_potential/L527_g1_tower_kill/leads/anchor_free_zone/evidence

[[spine_potential/L527_g1_tower_kill/leads/anchor_free_zone/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/anchor_free_zone/evidence/main.py|main.py]]: The single checker leg: re-verifies both ceiling forms (the odd
clock and L308 TL3(a)'s elapsed clock) on 600,000 orbit checks and the
LOCK at 149,941 odd points, counting the 134,021 anchors
(maximal-odd-run starts) beside them; computes the subsumption test's
exact windows for the three ladder regions at four seed scales under
the hard inventory-cap assertion, and the depth-demand window 4818 at
M = 2^2000 - 1 under a raised cap; certifies the closed-form strip
window with exact rational brackets (2^15849 < 3^10000,
2^158497 > 3^100000); re-runs both filed finite-seed censuses (73 and
123 late strip hits, zero conductor hits) as red-capable assertions;
and probes attainability (equality at the first anchor of the orbit
of 1; zero late conductor-floor hits). Exact integers and Fractions
in every decision; every displayed result is asserted against the
exact vector EXPECTED; named firing controls (--control NAME), one
per family, each exit nonzero; writes free_zone_test.json to the
output directory and prints the JSON with "status": "PASS". Exit 0 =
green.

***

The single leg re-derives the free zone from its two tier-1 inputs and
exercises the subsumption test end to end in exact integer arithmetic:
every displayed count, window, bracket, census figure, and attainability
result is asserted against the checker's expected vector, so a drift in
any of them turns the run red. Named firing controls, one per result
family, must each exit nonzero for the evidence to count as green.
