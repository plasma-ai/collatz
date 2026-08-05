---
name: g2_divergence/L585_regular_variation_capacity_package/evidence/verify
desc: |
  Preserved structurally disjoint verifier leg for clauses 2a--2d, plus
  claim-local execution plumbing and pinned dependencies.
tags: []
sources: []
created: 2026-07-29T00:00:00Z
updated: 2026-08-05T01:37:13Z
---

# g2_divergence/L585_regular_variation_capacity_package/evidence/verify

[[g2_divergence/L585_regular_variation_capacity_package/evidence/_index|..]]

[[g2_divergence/L585_regular_variation_capacity_package/evidence/verify/assets/_index|assets/]]: Pinned third-party dependency versions for the preserved verifier
leg (requirements.txt).

[[g2_divergence/L585_regular_variation_capacity_package/evidence/verify/grading_contract_check.py|grading_contract_check.py]]: ...

[[g2_divergence/L585_regular_variation_capacity_package/evidence/verify/grading_record|grading_record]]: The commissioning chain's report-contract grading record for the
fresh-context pass covering clauses 2a--2d: per-claim contract
verdicts, the mechanical checker's rerun command against the
committed report, and the verdict inventory.

[[g2_divergence/L585_regular_variation_capacity_package/evidence/verify/lot2_independent.py|lot2_independent.py]]: ...

[[g2_divergence/L585_regular_variation_capacity_package/evidence/verify/main.py|main.py]]: ...

[[g2_divergence/L585_regular_variation_capacity_package/evidence/verify/report|report]]: Contract-complete verify-steward report on the two lots frozen at 000f274e3b86af8167b2a0700c6a80094d9da96b.

***

`lot2_independent.py` is the frozen verifier-authored leg.  Run the
mechanically specialized shared driver `main.py`.  Third-party pins are in
`assets/requirements.txt`.

`grading_record.md` is the commissioning chain's report-contract grading
record for the pass that covered clauses 2a--2d.
`grading_contract_check.py` is its mechanical checker; its rerun command is
inside the record.
