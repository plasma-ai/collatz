---
name: theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2
desc: |
  Second tier-1 refutation-charge whole-claim review of L585 (2a-2d), on the
  subject frozen on 2026-10-07: the report (verdict refutation-failed, five
  findings, none refuting the statement), the reviewer's three independent
  legs with their runner and output, and the grade (PASS, tier 1 asserted,
  source-card exposure ruled immaterial).
tags: []
sources: []
created: 2026-10-07T21:12:43Z
updated: 2026-10-07T22:10:31Z
---

# theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/_index|..]]

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/grade|grade]]: Grade by a separately spawned fresh-context grader (Claude Opus 5.5) of
the 2026-10-07 L585 refutation-charge review: assignment, contract and
independence checks, verbatim filing confirmed, source-card exposure
ruled immaterial, the tail-card convention resolved as definitional,
evidence and reviewer legs rerun, 2a-2d re-derived. Grade PASS; tier 1
asserted for the statement as frozen on 2026-10-07, with filing
conditions.

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/leg_antichains.py|leg_antichains.py]]: ...

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/leg_resolvent.py|leg_resolvent.py]]: ...

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/leg_sign.py|leg_sign.py]]: ...

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/output.txt|output.txt]]: ...

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/report|report]]: 2026-10-07. Fresh-context tier-1 refutation-charge reviewer (Claude Opus
5.5), not the author. Attacked the RV floor (UCT, Potter, integer weights),
the 2b fence with an oscillating-delta family, the resolvent algebra and
Theorem R (edge cases, dual certificates, random search), and reran all
evidence. Verdict: refutation-failed. Five findings, none refuting the
statement: an unnamed tail-card convention, two proof gaps, two minor.

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/run.py|run.py]]: ...

***

This folder is the record of the second refutation-charge whole-claim review
of L585, clauses 2a to 2d.

- `report.md`: the reviewer's report (reviewer: fresh-context session, Claude
  Opus 5.5); verdict **refutation-failed** on 2a-2d, with five findings, none
  refuting the statement.
- `grade.md`: the grade (grader: separately spawned fresh-context session,
  Claude Opus 5.5); PASS, tier 1 asserted for the statement field as frozen
  on 2026-10-07, under the readings of its section 5 and the filing
  conditions of its section 7.
- `leg_antichains.py`: the reviewer's clause-2d leg; the levels witness
  (maximum 316/243 over all 2^18 subsets), the 46-node proxy antichain of
  mass 5344744/4782969 with a dual supermeasure, the caterpillar's dual
  certificate at gamma = 15/8, and a random Theorem R search.
- `leg_sign.py`: the reviewer's clause-2a and 2b leg; interval evaluation of
  F'(1), of the witness coefficient K at two explicit phases (both signs),
  and of the eps = 1/4 variant's positive lower bound, plus a float
  simulation that proves nothing.
- `leg_resolvent.py`: the reviewer's clause-2c leg; the preimage formula,
  mass conservation, the truncated resolvent identity and norm in exact
  arithmetic, and a rejected mutation.
- `run.py`: the runner; it runs the three legs, writes `output.txt` beside
  itself, and exits 0 only if every leg passes.
- `output.txt`: the output of the reviewer's run of `run.py` on 2026-10-07.

Rerun the legs from the repository root:

```sh
.venv/bin/python wiki/theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/run.py
```

**Filing.**  The reviewer wrote the report during the blind cycle and
returned it as text, since the harness did not let it write report files;
the commissioner filed it verbatim as `report.md` on 2026-10-07 at 21:28
UTC, before the grade.  The grader compared the filed file with the returned
text and found them byte-identical, and ruled that this filing meets the
contract.  The reviewer wrote the three legs, `run.py` and `output.txt` into
this folder during the review; the grader's rerun of `run.py` reproduced
`output.txt` exactly.

**Frozen subject.**  The `statement:` field of
`wiki/theory/g2_divergence/L585_regular_variation_capacity_package/_index.md`
with its in-statement map convention; `_proof.md` in the same folder, as
updated at 2026-10-07T21:00:07Z; the evidence program `evidence/main.py`
and `evidence/util/` (`feasibility_check.py`, `resolvent_assertion.py`,
`rv_check.py`, `sharpness_check.py`); and the library source
`library/bingham_goldie_teugels_regular_variation/_index.md` with its pages
`theorem_1_2_1.md`, `theorem_1_5_6.md` and the held preview PDF; frozen on
2026-10-07.  No premise rows are consumed.

**Exposure and ruling.**  The commissioned library pages carried text
outside the extraction cut: L585's tier and stale mark, sentences recounting
L585's earlier verification report and L586's component report, and the
integer-indexed extension caution as a reason for the stale mark.  The
evidence docstrings carry author item labels ("tier 0, author-recorded",
"N8(b)", "the repaired N9").  The reviewer disclosed both.  The grade
(section 2) rules the source-card exposure immaterial under the content test,
and the docstring labels immaterial and inside the subject.

Formatting after the grade: in `report.md` two line breaks were moved so that no wrapped line begins with a plus sign the wiki would read as a list marker; no character of its text was added or removed.
