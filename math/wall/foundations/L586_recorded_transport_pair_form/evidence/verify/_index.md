---
name: wall/foundations/L586_recorded_transport_pair_form/evidence/verify
desc: |
  Preserved structurally disjoint integer-orbit verifier leg for the five
  component claims used by the repaired pair-form assembly.
tags: []
sources: []
created: 2026-07-29T00:00:00Z
updated: 2026-07-29T23:30:00Z
---

# wall/foundations/L586_recorded_transport_pair_form/evidence/verify

[[wall/foundations/L586_recorded_transport_pair_form/evidence/_index|..]]

[[wall/foundations/L586_recorded_transport_pair_form/evidence/verify/grading_contract_check.py|grading_contract_check.py]]: ...

[[wall/foundations/L586_recorded_transport_pair_form/evidence/verify/grading_record|grading_record]]: The commissioning chain's report-contract grading record for the
fresh-context pass covering the five cyclic component claims:
per-claim contract verdicts, the mechanical checker's rerun command
against the committed report, and the verdict inventory.

[[wall/foundations/L586_recorded_transport_pair_form/evidence/verify/lot1_integer_orbits.py|lot1_integer_orbits.py]]: ...

[[wall/foundations/L586_recorded_transport_pair_form/evidence/verify/main.py|main.py]]: ...

***

`lot1_integer_orbits.py` is the frozen verifier-authored leg — preserved
bytes, not this claim's authorship.  `main.py` provides claim-local
execution plumbing and does not modify its checks.
`grading_record.md` is the commissioning manager's report-contract grade of
the source verification report (a grade of report shape, not a tier move),
with its mechanical checker adopted beside it as
`grading_contract_check.py` (run with an explicit `--report` path; its
HERE-rooted default is not valid from this location).
