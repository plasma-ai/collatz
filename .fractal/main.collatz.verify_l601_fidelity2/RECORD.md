# Record

- Iteration: `115.1`.
- Filed audit: [L601 whole-statement fidelity re-audit](REPORT.md), especially
  [the verdict](REPORT.md#verdict).
- Verdict: `fidelity-defect` — the kernel equivalence remains semantically
  intact, but the repaired pd-free disclosure is not whole and its current
  continuum-stratum ruling-summary has no source in the sanctioned frozen
  paths.
- Executable attack legs:
  `report_checks/check_pin_bytes.sh`,
  `report_checks/check_cylinder_numerics.py`,
  `report_checks/check_pdfree_family.py`,
  `report_checks/check_h1_not_divstar.py`,
  `report_checks/check_repair_delta.sh`,
  `report_checks/check_quote_location.sh`, and
  `report_checks/check_pinned_evidence.sh`.
- Printed execution ledger: `tmp/execute/RECORD.md`; captured outputs are
  beside it in `tmp/execute/`.
- Delivered: all six named docket checks, the complete verify-report skeleton,
  exact counterexample families, failing mutations, and a location-specific
  repair shape.
- Open: owner repair and a new independent whole-statement re-audit. This
  verdict does not unblock the downstream tier-2 gate. Separately, the
  completion gate is parked on a pre-existing `math/` wiki-index freshness
  issue at L528; `reflint`, `ledger --check`, and every audit harness are
  green/expected, but `wiki update --check` and `wiki lint` cannot be called
  clean without an owner-side corpus repair outside this verifier's write
  jurisdiction.
