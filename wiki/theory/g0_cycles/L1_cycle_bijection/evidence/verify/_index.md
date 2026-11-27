---
name: theory/g0_cycles/L1_cycle_bijection/evidence/verify
desc: |
  Independent verification records for L1, one per review cycle:
  refutation_review/ holds the review of the statement as of 2026-09-18
  (verdict refutation-failed; grade PASS with tier 1 asserted for that
  statement, whose closing sentence differs from the card's), and
  refutation_review_2/ the fresh blind review of the repaired statement as
  frozen at 2026-11-11T00:19:14Z (verdict refutation-failed; D1-D8, none
  load-bearing; an earlier VOID grade; the PASS grade that L1's tier 1 cites).
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-11-11T03:04:35Z
---

# theory/g0_cycles/L1_cycle_bijection/evidence/verify

[[theory/g0_cycles/L1_cycle_bijection/evidence/_index|..]]

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/_index|refutation_review/]]: Independent refutation-charge whole-claim review of L1 as of 2026-09-18
from a frozen extraction: the reviewer's report (verdict
refutation-failed; four findings, none a counterexample or a defect in a
load-bearing step) with a set-level independent leg and six planted
controls, and the separate grader's grade (PASS; tier 1 asserted for that
statement, whose closing sentence differs from the card's; no tier 2);
both by fresh-context sessions named by role and model.

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review_2/_index|refutation_review_2/]]: Independent refutation-charge whole-claim review of L1's repaired statement
as frozen at 2026-11-11T00:19:14Z, preserved under evidence/assets/: the
reviewer's report (verdict refutation-failed; defects D1-D8, none
load-bearing) with its census and audit legs; an earlier VOID grade made
before the report was filed; and the separate grader's PASS grade, the
tier-1 acceptance L1's tier 1 cites, with its checks; all by fresh-context
sessions named by role and model.

***

Two records are retained here, one per review cycle, each the record of a
graded fresh-context refutation-charge review of the whole statement, proof
and author evidence as they stood at its subject date. `refutation_review/` is
the record of the first cycle, the statement as of 2026-09-18: the reviewer's
report (verdict refutation-failed; four findings, none a counterexample or a
defect in a load-bearing step) with its set-level leg and six planted
controls, and the separate grader's grade (PASS with tier 1 asserted), with
the outputs captured at filing. That statement's closing consequence sentence
said that any lower bound on the number of odd elements of a nontrivial cycle
transfers verbatim; the card's statement states the transfer for every
constant B instead, as that review's Finding 1 recommends, and under
`docs/verification.md` "Grading and claim standing" it is a new frozen subject
that the first record does not warrant at any tier. `refutation_review_2/` is
the record of the second cycle, the fresh blind review of the statement,
proof and evidence as frozen at 2026-11-11T00:19:14Z, preserved under
`evidence/assets/frozen_subject/` since that text was never on the default
branch: the reviewer's report (fresh-context session, Claude Opus 5.5; verdict
refutation-failed; defects D1-D8, none load-bearing) with its census leg over
13 maps 3x + k and its audit of the author evidence, and their outputs; an
earlier grade of the same folder, VOID because it was made before the report
was filed, which warrants nothing; and the PASS grade (fresh-context session,
Claude Opus 5.5), the tier-1 acceptance of the frozen subject, read with the
statement's parenthetical as the grade rules it (the correspondence does not
carry across a threshold referring to anything other than the odd elements,
such as length), with the grader's checks and their outputs. Each filing page
names the subject by date and paths, quotes the verdict and the grade,
identifies the reviewer and the grader by role and model, records the
dependency rows as read, gives the rerun line of each leg, states how each
of the grade's conditions is met, and lists the filing edits; the second also
states the exposures disclosed and the grade's rulings on them, and the two
corrections made at filing. The card records tier 1 citing the second
record's grade and report and asserts none of its own; its `statement:` field
is the reviewed text, and its Standing lists where the current text differs
from the reviewed text: Remarks 1 and 2 of `_proof.md`, corrected for D1 and
D3 exactly as the grade words them. Tier 2 is open: no whole-statement
fidelity audit of `Collatz.L1.claim` is retained here, and neither record says
anything about Lean fidelity.
