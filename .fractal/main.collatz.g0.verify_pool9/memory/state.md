---
name: state
title: verify_pool9 — terminal node state
desc: Frozen five-lot verification filing and isolation record.
tags: []
sources: []
created: 2026-07-31T15:25:27Z
updated: 2026-07-31T15:25:27Z
---

# verify_pool9 — terminal node state

## Standing isolation record

- Commissioning parent: `main.collatz.g0`.
- Frozen artifact: `fcd08fb40b8834aa267eda51b37269f495dc6fba`.
- Invariant frozen merge-base: `1e851280c914a128a068a7a82fccfd129f5d9e4b`.
- Every lot was read from a cold `git archive` extraction. No upstream branch
  was merged and no live working-tree lot byte was consumed.
- The only sanctioned live dependency read was
  `git show main.collatz.g0:math/lemmas.md`.
- The subscription table stayed empty. The sealed inbox had zero messages, so
  no message body was opened.
- Verdicts move no tiers; commissioner grading and root countersignature remain
  outside this node's authority.

## Delivered docket

1. **degree_two_carry_forms — refuted-as-stated.** Theorem D fails over
   composite modulus `N=175`; the exact seven-element nonfree kernel witness
   is in `report/report.md`. Harness:
   `harness/lot1_degree_two_carry_forms/rerun.sh`.
2. **relative_phase_wall — refutation-failed.** The dual equality, hit-set
   identity, scarcity chain, W1--W6, canonical partition, and `(7,5)` exemplar
   survived independent attack. Harness:
   `harness/lot2_relative_phase_wall/rerun.sh`.
3. **certificate_admission_price — refuted-as-stated.** The mathematical
   counting and state-interval core survived, but the advertised `twin`
   author control does not mutate its mathematical payload. Harness:
   `harness/lot3_certificate_admission_price/rerun.sh`.
4. **small_order_strata_sieve — refuted-as-stated.** The gcd identity, exact
   scan, order scope, and prime anchor survived; the frozen checker omits its
   corner result from the exit predicate. Harness:
   `harness/lot4_small_order_strata_sieve/rerun.sh`.
5. **m=3 corner pin — refuted-as-stated.** The actual exactly-three-profile
   corner inequality survived. Its identification with L370 word-rung 3 does
   not: exact corner and toy witnesses expose the omitted domain. The cold
   walk command and the claimed preserved m=92 certification also fail their
   evidence contracts. Harness: `harness/lot5_m3_corner_pin/rerun.sh`.

## Document map

- Complete parts-(a)--(e) report and pooled verdict table:
  `report/report.md`.
- Concise filed-lot record: `RECORD.md`.
- Frozen extraction entry point: `harness/extract.sh`.
- Independent AUDIT rulings for the earlier lots: `memory/audits.md`.

The docket is complete: all five verdict sections, five runnable harness legs,
and their planted negative-control receipts are preserved. No verification lot
is open.
