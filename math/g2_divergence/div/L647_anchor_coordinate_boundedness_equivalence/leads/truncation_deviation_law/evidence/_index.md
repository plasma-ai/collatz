---
name: g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/truncation_deviation_law/evidence
desc: |
  The exhaustive min-Phi census on the bounded-run family
  (d_i, g_i) = (2+eps_i, 1): every nonempty prefix through depth 24
  (33,554,430 codes, exact integer arithmetic, the lift recurrence
  audited at every node by an independent carry satisfying
  3^D n_min + c = 2^N y), reproducing every adopted exact minimum
  (log2 min Phi: 47.42 at j = 20 to 57.94 at j = 24, an increase of
  10.519029523080 bits), zero codes with Phi <= 1024 at any j = 5..24,
  and the sign-flipped twin's exact bounded analogue 5(8/9)^j.
tags: []
sources: []
created: 2026-08-01T06:00:00Z
updated: 2026-08-01T06:00:00Z
---

# g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/truncation_deviation_law/evidence

[[g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/truncation_deviation_law/_index|..]]

[[g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/truncation_deviation_law/evidence/main.py|main.py]]: Entry point: freshly enumerates the full bounded-run census
through depth 24 in exact integer arithmetic (util/min_phi_census.py),
compares every recorded minimum against the adopted deep census
(assets/deep_results24.json), checks the no-small-Phi and twin-control
predicates, and exits 0 only if everything reproduces.  Courtesy
transcripts and the replay table are driver-written on each run and
are not committed.

***
