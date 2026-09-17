---
name: theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify
desc: |
  Independent second verification route for L260: a blind
  statement-only reproduction of every pinned numeric — the 8190-word
  census with both realizer sets and own-rotation closure, the tight
  defect-floor witnesses by 2-adic and letterwise legs, the
  1447-block window exhibit, the q in {5, 9} censuses, the sigma
  block, parity consistency to depth 26 — on two independent word
  evaluators. Shares no code with main.py; same law (deterministic,
  exact arithmetic, exit 0).
tags: []
sources: []
created: 2026-07-24T05:05:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify

[[theory/wall/wallb/d1/L260_schedule_rigidity/evidence/_index|..]]

[[theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify/main.py|main.py]]: ...

[[theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify/statement_fidelity_bfff36c3/_index|statement_fidelity_bfff36c3/]]: Independent whole-statement fidelity audit of `Collatz.L260.claim` at
subject revision bfff36c3: the reviewer's report (verdict
refuted-as-stated for the whole-statement rendering; every rendered
conjunct holds at equal or greater strength) and the separate
grader's grade (PASS on the review, tier 2 declined, no tier
asserted), both by fresh-context sessions identified by role and
model; the partial-kernel-warrant standing it prescribes.

***

`main.py` is the independent verification's blind reproduction leg,
adopted runnable under the anatomy's second-route provision. It was
reimplemented from the filed statement alone — not from
`../main.py` — with its own composite evaluators (letter recursion,
closed form, per-letter rational application) cross-checked against
each other, and it reproduces every pinned numeric of the statement
exactly. Run it exactly like a main evidence leg: `--quick`
(~0.1 s) or full (~0.15 s); exit 0 = green. It is a frozen
verification record: the per-commit battery runs the claim's
primary `main.py` only, and this leg re-runs at the ceremonies
that touch this claim.

`statement_fidelity_bfff36c3/` is the record of the independent
whole-statement fidelity audit of `Collatz.L260.claim`: verdict
refuted-as-stated for the whole-statement rendering, grade PASS with no
tier asserted, and the partial-kernel-warrant standing the card carries.
