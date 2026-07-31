---
name: state
desc: |
  Current verification state for the six-lot frozen G2P docket: filed
  verdicts, exact findings, and the next unopened lot.
created: 2026-07-31T13:33:46Z
updated: 2026-07-31T13:33:46Z
---

# state

The frozen source is commit
`9b36b5b9bea603d9a4b19902368e6f029dd66905`. The verifier remains isolated:
no merge, no subscriptions, and no inbox body read.

Lots 1 and 2 are filed in `report.md`.

- Lot 1's T1 cancellation/coset algebra and corrected reverse bridge survived
  exact rederivation and 10,108 enumerated reachable-form checks. Its strict
  audit nevertheless fails: the actual bridge consumes an out-of-batch tier-0
  parity-transfer lead, while the plan-named order-import page contains no
  numbered bridge section.
- Lot 2's pattern/class table through period 32 and full period-15 row survived
  a disjoint algorithm. Its period-32 product fails as a committed proof: the
  heavy exact decisions for periods 16--32 are not executed or certified by
  any frozen committed gate. Its batch dependency on lot 1 also fails.

The strongest preserved instruments are
`harness/lot1/independent_coset_bridge.py` and
`harness/lot2/independent_period15_boundary.py`; both have explicit negative
controls and exact rerun commands in their READMEs.

The next open docket item is lot 3, the T7 phase-cover lemma, structural
ceiling, prime-S corollary, and Kummer P1 splitting claim. Lots 4--6 remain
unopened and their report sections contain only pending markers.
