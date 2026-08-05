---
name: g2_divergence/L568_coset_minimum_reduction/routes/nonlift_congruence_cover/evidence
desc: |
  One exact driver plus a separate certificate verifier for the
  congruence cover: the (27,17) full-period engine (four cosets of
  period 1,001,140, partition at multiplicity one, all 475 Zone-II
  heads licensed, quarter-period deletion mutation) and the (19,12)
  five-class witness battery with deletion control and split/merged
  sigma checks.
tags: []
sources: []
created: 2026-07-31T17:30:00Z
updated: 2026-07-31T17:21:34Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/nonlift_congruence_cover/evidence

[[g2_divergence/L568_coset_minimum_reduction/routes/nonlift_congruence_cover/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/nonlift_congruence_cover/evidence/main.py|main.py]]: Entry point: runs the exact cover driver and its separate
verifier from util/ into a temporary directory (no outputs are
committed) and exits 0 only if the recorded figures reproduce -- the
(27,17) full-period partition at multiplicity one over all four
cosets (coset keys 1, 7, 13, 73), the 475-head Zone-II license
census with its class-deletion mutation (110 heads and exactly one
quarter-period per coset missed), and the (19,12) five-class design
partitioning all 1705 offsets with all four witnesses licensed and
the class-4 deletion missing 73@779.  util/ carries the million-state
engine (engine.py), the orchestrating driver (driver.py), and the
14-check certificate verifier (verify.py with verify_cover.py).

***

The congruence-cover battery: one exact driver and one separate
certificate verifier, run together by main.py into a temporary
directory and exiting 0 only when the full-period partition, the
Zone-II license census with its deletion mutation, and the
five-class witness battery all reproduce. No outputs are committed;
the figures regenerate on demand.
