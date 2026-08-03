---
name: g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/verify
desc: |
  The independent blind-steward refutation harness for the
  supply-persistence docket (this card whole, and clauses 1-4 of
  zero_read_depth_persistence), preserved runnable: four exit-bound legs
  recompute the lowest-endpoint pinch and its sharp witnesses with the
  (233,147) extension, the 1968-head tape family and depth rows, the
  100/92/83 two-quantifier split with both terminating witnesses, and
  the parity-cylinder/nonlocal-selection inference with live ledger
  rows.  Exact integer arithmetic throughout; exit 0 = all four legs
  pass.
tags: []
sources: []
created: 2026-08-01T09:16:57Z
updated: 2026-08-01T09:34:15Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/verify

[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/verify/common.py|common.py]]: shared exact engine: conductors, sheets, reads, orbits, certified factorizations.

[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/verify/d1_endpoint.py|d1_endpoint.py]]: the lowest-endpoint pinch, its (84,53) sharpness, and the (233,147) re-witness.

[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/verify/d2_depth.py|d2_depth.py]]: the 1968-head tape family, eligibility cells, depth rows, and joint tables.

[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/verify/d3_visits.py|d3_visits.py]]: the 100/92/83 two-quantifier split and both terminating witnesses walked end-to-end.

[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/verify/d4_nonlocal.py|d4_nonlocal.py]]: parity-cylinder counts, residue scope, the zero-word case, and live ledger rows.

[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/verify/last_results.json|last_results.json]]: courtesy snapshot of one run_all.py run; zero evidentiary weight until re-run.

[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/verify/run_all.py|run_all.py]]: the single exit-bound entry point; PASS/FAIL per leg, exit 0 only when all four pass.

***

The verifier's own exact-arithmetic attack harness, written blind from the
docket statements by an isolated fresh-context steward charged to refute
them, preserved runnable.  Every decision uses Python integers, exact
modular arithmetic, or an integer comparison; factorizations are certified
by prime tests and multiply-back; no float decides a sign, sheet, read,
count, orbit, or verdict.

Legs (run by `run_all.py`, which prints PASS/FAIL per leg, regenerates a
`last_results.json` snapshot beside itself, and exits zero only when all
four pass):

- `d1_endpoint.py` — the lowest-endpoint pinch \((2^{v+1}-1)D<2^A\), its
  sharpness at \((84,53)\), and the \((233,147)\) re-witness.
- `d2_depth.py` — the 1968-head tape family: eligibility over all 12,288
  cells, the gap-scan/DP agreement, the depth rows
  \((100,92,75,1973)\), \((37,33,79,1969)\), \((4,4,80,1968)\),
  \((2,2,80,1968)\), the depth-6 survivors \(\{3072,3584\}\), and 296
  joint nonzero rows, with factorizations certified.
- `d3_visits.py` — the 100/92/83 two-quantifier split over the 2048-thread
  family, the nine-head delta, and both terminating witnesses
  (\(1090048\), \(1572864\)) walked end-to-end.
- `d4_nonlocal.py` — the parity-cylinder bijection counts, the
  2-power-residue scope reading, the zero-word case, and the live ledger
  rows (L260, L261, L568, L582) at their stated standings.  Carries one
  mechanical self-containment repair at adoption (the ledger is read from
  the repository working tree instead of a campaign branch ref); the
  checks themselves are byte-identical to the origin legs.

Run (exact versions matter — `run_all.py` asserts them):

```sh
python3 -m venv /tmp/supply-verify-venv
/tmp/supply-verify-venv/bin/python -m pip install 'sympy==1.14.0' 'mpmath==1.3.0'
/tmp/supply-verify-venv/bin/python run_all.py
```

Runtime is minutes (the 2048-thread orbit walks dominate).
