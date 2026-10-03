---
name: theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review/grade
title: 'Grade: L259 (packing consumption cadence), refutation-charge whole-claim review'
desc: |
  Grade of the L259 refutation-charge whole-claim review as of
  2026-09-18T14:25:53Z by a separately spawned fresh-context session (Claude
  Fable 5.1): contract and independence checks with the content test,
  extraction fidelity against the frozen revision, the grader's own
  spot-check by a third route, reruns of the author evidence, the reviewer's
  code and the planted controls, and the standing of L63, L29 and L92; grade
  PASS, verdict refutation-failed warranted, tier 1 asserted with four
  conditions.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# Grade: L259 (packing consumption cadence), refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; given only this
assignment.

- Report graded: `report.md` in this folder (at grading time in the
  reviewer's scratch folder, beside its `work/`; reviewer: fresh-context
  session, Claude Fable 5.1; verdict refutation-failed).
- Subject: as of 2026-09-18T14:25:53Z, paths
  `collatz/theory/wall/drift/L259_packing_consumption_cadence/_index.md`
  (statement field, Conventions and Scope paragraphs), `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`; premises
  `collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md`
  (statement field),
  `collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md`
  (statement field),
  `collatz/theory/spine_potential/L92_renormalized_value_identity/_index.md`
  (statement field), and their `collatz/standing.md` rows.
- Law read: `wiki/verification.md` (Independence and the assignment;
  Report contract; Grading and claim standing) and `wiki/anatomy.md`
  section Tiers, as of 2026-09-18T14:25:53Z.

## Grade: PASS

## Tier asserted: 1

Under the tier law, this PASS on a refutation-charge whole-claim review
whose verdict is refutation-failed is the tier-1 acceptance of L259 as
of 2026-09-18T14:25:53Z. The card records the tier citing this grade
and asserts none of its own. No Lean declaration is involved; tier 2 is
not in question.

## (1) Contract check

Every required part is present and identifiable: subject block with the
reviewer's role, independence facts, the frozen revision (short and
full), the repository-relative paths, the read set and the not-read
list, the exact claim scope and convention, and the independent code
with rerun instructions and timings; an Independence section; (a)
restatement preserving quantifiers, scope and convention; (b) an
item-by-item verdict on all seven canonical failure modes, all twelve
named patterns, the Collatz-specific 2-adic item, and the two neighbouring
disciplines; (c) three weakest steps re-derived; (d) the strongest attack
and why it failed; (e) dependencies with the standing reading used;
eleven attacks run; eight numbered findings; the verdict written in full
as refutation-failed; Limitations; Independence facts. Nothing is missing.

## (2) Independence check

The report discloses a fresh context, no messages received or sent, no
delegation, no tree search beyond locating `Checker`, `evidence_parser`
and the Syracuse map inside `tools/`, and a read set of the eight
extraction files, `wiki/verification.md`, the Tiers section of
`wiki/anatomy.md`, and four files under `tools/` (the statement itself
delegates the Syracuse definition to the shared package, and the evidence
imports it). Content test: nothing in the report requires excluded
material. The card path is inferred from the proof page's `[[..]]` link;
the L63 path from its standing row; the card's Standing, Roadmap and
tier are absent from the report, which states it did not see them.
The reviewer's independent code adds the read-only worktree to
`sys.path` only for `tools.core.maps.syr_step`. No exposure to rule on.

The reviewer's stated limitation that it did not compare the extraction
bytes to the committed files is closed here: as of 2026-09-18T14:25:53Z,
`_proof.md`, `evidence/_index.md` and `evidence/main.py` are
byte-identical to the extraction (`diff` empty), and the statement field,
the Conventions and Scope paragraphs, and the L63, L29 and L92 statement
fields appear verbatim in `statement.md` and the three premise files. The
subject the reviewer assessed is the committed subject.

## (3) Mathematical spot-check (grader's own work)

Grader code: `grader_spot.py`, filed unchanged in this folder (run:
`PYTHONDONTWRITEBYTECODE=1 python3 grader_spot.py <path to committed main.py>`;
exit 0, 21 checks). Routes differ from both the author's
and the reviewer's:

- **Ledger (i), the load-bearing identity.** Derived from the classical
  closed form `2^{S_p} x_p = 3^p x_0 + sum_{j<p} 3^{p-1-j} 2^{S_j}`;
  dividing by `3^p` gives `y_p = x_0 + (1/3) sum_{j<p} 1/R_j`, i.e.
  `sum_{j<p} 1/R_j = 3 (y_p - x_0) = 3 x_0 (P_p - 1)`. Checked exactly
  at every prefix on rides of 27, 703, 31 and `2^180 * 5 - 1` generated
  by a plain `3x+1`/`v_2` loop (no `tools` import), together with the
  dwell-count ledger at `V = 0, 1` in the upper enclosure. Holds.
  `P_p` equals L63's product because `y_{j+1}/y_j = 1 + 1/(3 x_j)`
  (immediate from the step identity); L63(ii) with `k_p = p` gives the
  cap on a divergent orbit, whose values are distinct.
- **Band exclusion (iii) at M* = 2, the claim's main new content.**
  `q_0 = 78007953752` via a Decimal fifth root with exact integer fix-up
  and exact maximality; depths `u_0, u_1, u_2 = 30, 33, 35` by direct
  scan. The two-stretch lower mass
  `5 q_0 / 2^{30} + (5 q_1 - 1) / 2^{33}` written out by hand; against
  the budget `3 ((1649/1000) q_2^{1/6} - 1)` the sixth-power comparison
  fires at `M = 2` (ratio^6 = 1.649) and not at `M = 1` (0.352); it still
  fires with both stretch endpoints dropped, and the direction is
  certified (`2719201/10^6 > e`, so exceeding the `1649/1000` budget
  exceeds the true budget). Two-ahead at `M = 2` does not fire.
- **Path-cap kills (ii).** With exact `Fraction`s (no fixed point) and
  `m_j = min{n : n^6 >= j^5}`, the first `p` where the lower sum exceeds
  the budget is `p* = 73` for `A = 9/10, j_0 = 1`, and `2` and `225` for
  `A = 1000/4947` at `j_0 = 1, 100`. The 6x identity and
  `2000/1649 < 2 e^{-1/2}` hold.
- **Author evidence rerun** from the committed bytes: `--quick` exits 0
  with `ALL CHECKS PASS (20 checks)`; full mode exits 0 with
  `ALL CHECKS PASS (25 checks)`. **Reviewer's `independent.py`** exits 0
  with `FAILURES: none`. **Planted controls** spot-checked: `p* 73 -> 74`,
  two-ahead replaced by one-ahead, aggregate `< 226`, and `M* -> 3` each
  fail on the intended check; `<= 226` and the extended two-ahead sweep
  pass, as the report says.
- **Findings 4 and 7** confirmed from the committed `main.py` text: the
  two-ahead scan runs `range(1, len(depths) - ahead)` and so stops at
  `M = 59`; the aggregate `75 + 56 + 41 + 31 + 23 < 245` certifies only
  `g(6) < 3.45`. The per-term brackets are strict and sum to exactly 226,
  so the statement's `326/100 > g(6)` is true, and the margin the
  argument needs (`6^{5/6} > 445/100 > g(6)`) is certified either way.

The verdict is warranted by what I checked. The eight findings are
fidelity and wording defects (omitted `p >= 1`; method-relative `p*`;
the `A = 9/10` cover reaching only the unrounded dwell level; the
off-by-one scan label; (iv)'s factor being an asymptotic normal form;
`g(10) > 2` uncertified in the frozen evidence; the weak aggregate
certificate; the exhibit's reliance on `j = 0`). None falsifies a clause
of the frozen statement; each is correctly marked not load-bearing.

## (e) Dependency standing at grading

- **L63** (declared, load-bearing: clause (ii) with `k_p = p`): status
  proved, tier 1, no `standing: stale`, as of 2026-09-18T14:25:53Z and
  in the live ledger as of 2026-09-18T19:46:23Z; its retained record
  is `evidence/verify/refutation_review/`. Satisfies (e).
- **L29** (undeclared proof-cited row, disclosed by the reviewer as an
  assignment defect). Resolution: the direction used ("divergent implies
  pairwise distinct values") is the hypothesis L63(ii) itself names, so
  L259 consumes nothing beyond L63(ii); in any case L29 stands proved,
  tier 1, no stale mark, as of 2026-09-18T14:25:53Z and live. (e) is
  satisfied under either reading. The defect is immaterial to the
  verdict.
- **L92** (undeclared proof-cited row, tier 0): cited as terrain for the
  telescoping identity, which the proof re-derives in one line and which
  I re-derived from the closed form. Not consumed; not an (e) citation.
- **L134**: informative only; not consumed.

## Conditions on filing

1. Retain the reviewer's `work/independent.py` and the planted controls
   under `evidence/verify/` with the report, per the durable-evidence
   rule; a scratch-only implementation does not satisfy recomputation.
   Retaining `grader_spot.py` alongside is recommended.
2. The acceptance is read at its filing: L63 must still stand at tier 1
   with no `standing: stale` mark when the record is filed (true as of
   2026-09-18T19:46:23Z).
3. The card records the reviewer and this grader by role and model only,
   cites this grade and the frozen revision, and asserts no tier of its
   own. The card's present Standing paragraph describes an earlier
   unrecorded review; reconcile it so that the tier cites this retained
   record, and reconcile the Roadmap item in the same change.
4. The grade applies to the bytes of 2026-09-18T14:25:53Z. If the
   integrator repairs Findings 1, 4 or 7 (add `p >= 1`; extend the
   two-ahead scan to `M = 60`; replace `< 245` by `<= 226`), the standing
   line must say the current text is not the reviewed text, or the
   repairs must be filed as a new assessment. Adding L29 to `depends_on`
   is an editorial disclosure the integrator may make; it does not change
   the verdict.
