---
name: state
desc: Current mission state — docket progress, verdicts filed, what is next.
tags: []
sources: []
created: 2026-07-30T20:01:17Z
updated: 2026-07-30T21:42:06Z
---

# state

Five-lot verify docket, dependency-ordered, frozen at pin
`363fde285d4b853069cfe1c820ea5d7b50278498`.

- **Lot 1 `floor_forced_word_law`: CLOSED — `refuted-as-stated`.**
  REPORT.md section at `REPORT.md:99`, verdict at `REPORT.md:761`.
  Surviving core named (forced package, growth band, H2, quadratic
  growth, cylinder equivalence, finite floor).
- **Lot 2 `dual_completion_demand_law`: CLOSED — `refuted-as-stated`.**
  Section at `REPORT.md:775`, verdict at `REPORT.md:1424`. Falls on the
  forward tier-0 `band_to_digit_transfer` consumption, the failed
  batch-internal Lot 1 dependency, and false output coverage; elementary
  reductions/affine-square core survives.
- **Lot 3 `band_to_digit_transfer`: CLOSED — `refuted-as-stated`.**
  Section at `REPORT.md:1442`, verdict at `REPORT.md:2510`. Exact
  counterexamples refute CAP's every-\(K\) quantifier at
  `(gamma,h,K)=(1/4,1,1)` and the every-real-theta strictness claim at
  `theta=log_3(7 log_2(3)-10)`. The firing/greedy and fixed
  `theta=1/4` cores survive at tier 0. Because the whole Lot 3 page
  failed, its verdict does not cure Lot 2's strict forward-dependency
  defect, even though Lot 2's intended greedy-exclusion fragment survived.
- **Lot 4 `repetition_length_rigidity`: CLOSED —
  `refuted-as-stated`.** Section at `REPORT.md:2541`, verdict at
  `REPORT.md:3223`. The exact tail gaps satisfy
  \(5+6+7=18\), refuting the candidate inventory's stated
  consecutive-gap-sum nonrepetition implication. The finite divisibility
  law, sharp shifted residues, enemy kill, early-square lemma, explicit
  member geometry/density, and finite 100,275-letter affordability census
  survive at tier 0.
- **Lot 5 `escape_time_complexity_floor`: CLOSED —
  `refuted-as-stated`.** Section at `REPORT.md:3255`, verdict at
  `REPORT.md:4002`. CAP fails at
  \((\gamma,h,K)=(1/4,1,1)\), where
  \(\Phi(2)^4=64<256=(2^1+2)^4\); the period-11 post-FLOOR member
  independently refutes the memberwise exponential-complexity transport.
  The escape floor, growth grading, envelope inequality, pole correction,
  finite criterion, and bounded-depth budget survive at tier 0.

Shared infrastructure in place: keeper harnesses under `harness/`
(`exact_transfer_audit.py`, `reproducibility_audit.py`,
`band_digit_transfer_audit.py`, `repetition_rigidity_audit.py`, and
`escape_complexity_audit.py`), frozen extractions under
`tmp/audit/frozen/` and `tmp/frozen/<pin>/` (re-extract fresh per
iteration), live-ledger read recipe `git show main.collatz:math/lemmas.md`.
The five-lot docket is complete in dependency order. Every section in
`REPORT.md` contains (a)–(e), Independence, a runnable disjoint keeper, and
its full-word verdict. Final gates, commit, radio signoff, and node finish
remain.
