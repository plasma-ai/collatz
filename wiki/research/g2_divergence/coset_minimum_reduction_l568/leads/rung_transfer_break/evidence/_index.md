---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence
desc: |
  Machine evidence for the rung-transfer break, labeled by what each
  file actually checks: main.py asserts the refutations and both
  circularity identities (exit 0 = green); adversarial.py asserts only
  its four guarded-fragment R2 rows (membership, scalar, anchor-lift,
  and onset outputs are printed reports); window_census.py prints the
  census with no expected-value predicate. The asserting reproduction
  of the report-only data is the independent verifier's legs.
tags: []
sources: []
created: 2026-07-30T04:42:27Z
updated: 2026-10-08T00:02:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence/adversarial.py|adversarial.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence/main.py|main.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence/verify/_index|verify/]]: The retained subject-4 record of the batch fresh-context verification of
this lead as of 2026-07-30T08:55:26Z: subject-level verdict
refuted-as-stated with the per-result survivals, both dependency readings
and the strongest attack, reproduced verbatim from the report of
2026-07-30T15:04:16Z. The two independent verifier legs it names are not
retained here.

[[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence/window_census.py|window_census.py]]: ...

***

## What each file actually checks

- `main.py` — asserting: the LIFT/COLL/CHAIN refutations, (VAC), and
  both circularity identities, exact integers throughout; any failure
  exits nonzero.
- `adversarial.py` — mixed: only the four guarded-fragment R2 rows (the
  `μ` bounds at the sweepable pairs) feed its `FAILURES` gate and exit
  code. The membership censuses, the 14-cell scalar substitution, the
  anchor-perfect lifts, and the onset offsets are printed reports —
  mutating those values does not change the exit code.
- `window_census.py` — report only: prints the exhaustive membership
  census and always reaches its DONE line; it carries no expected-value
  predicate.

The assertion-bearing, structurally disjoint reproduction of the
report-only quantities is the independent verifier's legs,
recorded in the verification record on the lead page.
