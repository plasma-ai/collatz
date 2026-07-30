---
name: state
desc: Current mission state — docket progress, verdicts filed, what is next.
tags: []
sources: []
created: 2026-07-30T20:01:17Z
updated: 2026-07-30T20:42:10Z
---

# state

Five-lot verify docket, dependency-ordered, frozen at pin
`363fde285d4b853069cfe1c820ea5d7b50278498`.

- **Lot 1 `floor_forced_word_law`: CLOSED — `refuted-as-stated`.**
  REPORT.md section at `REPORT.md:89`, verdict at `REPORT.md:751`.
  Surviving core named (forced package, growth band, H2, quadratic
  growth, cylinder equivalence, finite floor).
- **Lot 2 `dual_completion_demand_law`: CLOSED — `refuted-as-stated`.**
  Section at `REPORT.md:765`, verdict at `REPORT.md:1414`. Falls on the
  forward tier-0 `band_to_digit_transfer` consumption, the failed
  batch-internal Lot 1 dependency, and false output coverage; elementary
  reductions/affine-square core survives.
- **Lot 3 `band_to_digit_transfer`: CLOSED — `refuted-as-stated`.**
  Section at `REPORT.md:1432`, verdict at `REPORT.md:2500`. Exact
  counterexamples refute CAP's every-\(K\) quantifier at
  `(gamma,h,K)=(1/4,1,1)` and the every-real-theta strictness claim at
  `theta=log_3(7 log_2(3)-10)`. The firing/greedy and fixed
  `theta=1/4` cores survive at tier 0. Because the whole Lot 3 page
  failed, its verdict does not cure Lot 2's strict forward-dependency
  defect, even though Lot 2's intended greedy-exclusion fragment survived.
- **Lot 4 `repetition_length_rigidity`: OPEN.** Foci: rigidity clauses as
  scoped after the law-affordable-member adjudication.
- **Lot 5 `escape_time_complexity_floor`: OPEN.** Foci: the floor's
  complexity clauses.

Shared infrastructure in place: keeper harnesses under `harness/`
(`exact_transfer_audit.py`, `reproducibility_audit.py`,
`band_digit_transfer_audit.py` — reusable
scaffolding for lots 3–5 legs), frozen extractions under
`tmp/audit/frozen/` and `tmp/frozen/<pin>/` (re-extract fresh per
iteration), live-ledger read recipe `git show main.collatz:math/lemmas.md`.
Report skeleton and Independence section established in `REPORT.md`;
lots 3–5 sections append in docket order, each with its own (a)–(e),
Independence, and full-word verdict.
