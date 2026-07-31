---
name: g2_divergence/L568_coset_minimum_reduction/leads/order_coupling_law/evidence
desc: |
  One orchestrating driver over util/ legs: the law-compliance
  check on every local-prime row exposed by the committed factor-aware
  calibration transcript (read in place), the four relation witnesses,
  the p=37 out-of-sample block, the exact 22-block/8-conductor spine
  battery carrying the support-table corrections, and the independent
  100-block product certificate for ord_D(2) > 10^7 at (1054,665).
tags: []
sources: []
created: 2026-07-31T13:10:00Z
updated: 2026-07-31T13:10:00Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/order_coupling_law/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/order_coupling_law/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/order_coupling_law/evidence/main.py|main.py]]: Entry point: runs the five util/ legs into a temporary
directory (no outputs committed) and exits 0 only if every leg passes
with the recorded figures — 20 exposed class rows law-compliant, 22
spine prime-power blocks and 8 whole conductors (including the
corrected ord_13(3)=3 row), 4 relation witnesses satisfying both
divisibilities, the p=37 block at (1054,665), and 100 block products
all coprime to the 1035-bit cofactor (ord_D(2) > 10^7).

***

The util/ legs, each standalone: `check_committed_class_objects.py`
law-checks the local-prime rows printed by the committed calibration
transcript of the factor-aware route (read in place from that route's
evidence folder — never regenerated); `probe_relation_witnesses.py`
verifies the four committed off-line relation witnesses against both
the exact relation and the rectangle divisibilities;
`probe_37.py` certifies the out-of-sample factor 37 orders at
(1054,665); `probe04.py` is the exact spine battery (22 prime-power
blocks, 8 conductors) whose transcript carries the two support-table
corrections; `verify_product.py` is the independent 100-block product
certificate covering every candidate order 1 <= d <= 10^7.
