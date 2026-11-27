---
name: theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/evidence
desc: "An exact carry envelope and the complete seed interval certify first-dip agreement through 5754."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T06:07:30Z
---

# theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/evidence

[[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_index|..]]

[[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/evidence/main.py`.

The full entry point recomputes the envelope through 5754, checks every start from 2 through 2^20, enumerates all first-dip words through length 20, and checks the residue-order counterexample and control cycles. It uses Python integers and the shared tools harness, with no external inputs or output files, and normally takes seconds. The finite-to-seed proof explains why this certificate applies to arbitrary positive starts whose first coefficient dip occurs by 5754. Quick mode retains the full certificate.

Successful execution supplies author evidence and awards no independent tier.
