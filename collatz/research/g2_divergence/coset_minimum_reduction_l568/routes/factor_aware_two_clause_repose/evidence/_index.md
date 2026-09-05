---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/evidence
desc: |
  Evidence legs for the two-clause re-pose: the exact census generator
  (census_orders.py), the FA-L1/FA-L2 calibration script and output,
  and the even-(11,17) tower probe with its Pocklington certificate
  tree and dependency-free verifier (fast leg: verify_certificates.py
  tower_certificates.json).
tags: []
sources: []
created: 2026-07-31T06:35:17Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/evidence/calibration.py|calibration.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/evidence/calibration_out.txt|calibration_out.txt]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/evidence/census_orders.py|census_orders.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/evidence/probe_tower.py|probe_tower.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/evidence/tower_certificates.json|tower_certificates.json]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/evidence/verify_certificates.py|verify_certificates.py]]: ...

***

The two-clause re-pose legs: the exact census generator, the
FA-L1/FA-L2 calibration script with its recorded output, and the
even-(11,17) tower probe whose Pocklington certificate tree is
checked by a dependency-free verifier — the fast leg reruns
verify_certificates.py against tower_certificates.json without
regenerating the tower.
