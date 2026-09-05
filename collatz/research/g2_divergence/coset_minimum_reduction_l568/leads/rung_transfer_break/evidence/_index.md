---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence
desc: |
  Machine evidence for the rung-transfer break, labelled by what each
  file actually checks: main.py asserts the refutations and both
  circularity identities (exit 0 = green); adversarial.py asserts only
  its four guarded-fragment R2 rows (membership, scalar, anchor-lift,
  and onset outputs are printed reports); window_census.py prints the
  census with no expected-value predicate. The asserting reproduction
  of the report-only data is the verify steward's independent legs.
tags: []
sources: []
created: 2026-07-30T04:42:27Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence/adversarial.py|adversarial.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence/main.py|main.py]]: ...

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
report-only quantities is the verify steward's independent legs,
recorded in the verification record on the lead page.
