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
updated: 2026-12-09T06:58:27Z
---

# research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/evidence/calibration.py|calibration.py]]: ...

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

`census_orders.py`, `calibration.py` and `probe_tower.py` import
`sympy`, from the repository's `evidence` dependency group. From this
evidence directory (the census takes
its period ceiling and output path as positional arguments; the tower
probe accepts m = 7 or 8 and reads its certificate bank from
`assets/`):

```sh
mkdir -p output
uv run --no-sync python census_orders.py 22 output/s1_out.json
uv run --no-sync python calibration.py
uv run --no-sync python probe_tower.py --m 7 \
  --output output/tower_m7.json
uv run --no-sync python probe_tower.py --m 8 \
  --output output/tower_m8.json
```

Each run takes about a second; `calibration.py` prints the calibration
figures the route page quotes, and the transcript it prints is held as
an exact input of the order-coupling lead at
`../../leads/order_coupling_law/evidence/assets/calibration_out.txt`.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
