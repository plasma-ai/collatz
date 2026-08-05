---
name: g2_divergence/L568_coset_minimum_reduction/leads/import_triviality_frontier/evidence
desc: |
  One two-leg exact driver plus a separate verifier for the frontier
  map: the character-cell boundary engine at the recorded mixed cells
  (primitive conductors 7153 and 1015513, corrected depth gaps
  1.130890 and 1.537437 bits, the 80/88 aggregate versus 88/88
  structural deletion pair) and the (27,17) full-period demand census
  (475 heads, 330 argmin exponents, one ladder-union hit).
tags: []
sources: []
created: 2026-07-31T17:30:00Z
updated: 2026-07-31T17:21:34Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/import_triviality_frontier/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/import_triviality_frontier/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/import_triviality_frontier/evidence/main.py|main.py]]: Entry point: runs the two-leg driver and its separate
verifier from util/ into a temporary directory (no outputs are
committed) and exits 0 only if the recorded figures reproduce.  Leg 1
(util/boundary.py via driver.py): expands the local-subgroup
membership indicator into its quadratic character cells at the
recorded mixed cells, recomputes the displayed p_max and corrected
primitive-conductor boundaries, and runs the deletion mutation in
both conventions (88/88 structural pointwise, 80/88 aggregate with
the four zero-sum cells at v = 6 and v = 13 named).  Leg 2
(util/deepen.py): the exact (27,17) full-period demand census over
all 475 Zone-II heads with per-head landing/lift certificates.
util/verify.py dispatches the 57-check character verifier
(verify_boundary.py) and the 475-certificate landing verifier
(verify_deepen.py), then checks 16 combined invariants.

***

The frontier-map battery: a two-leg exact driver — the
character-cell boundary engine at the recorded mixed cells and the
(27,17) full-period demand census — run beside a separate verifier
by main.py into a temporary directory, exiting 0 only when every
recorded figure reproduces. No outputs are committed; the figures
regenerate on demand.
