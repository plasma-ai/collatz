---
name: theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review
desc: |
  Refutation-charge review of L610 as frozen on 2026-10-07: the reviewer's
  report (refutation-failed, read as conditional on L591 (A.4) and (C.2);
  five non-refuting findings) with its interval leg, and the grade (PASS,
  tier 1 asserted with conditions) with the grader's own leg; reviewer and
  grader are fresh-context sessions of Claude Opus 5.5.
tags: []
sources: []
created: 2026-10-07T23:25:17Z
updated: 2026-10-07T23:42:35Z
---

# theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/_index|..]]

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/grade|grade]]: Grade of the L610 refutation-charge review of the statement frozen on
2026-10-07, by a fresh-context grader distinct from author and reviewer
(Claude Opus 5.5): assignment, contract and independence checks, the
verbatim filing confirmed, exposures ruled immaterial, reruns of the
author evidence and the reviewer's leg, an own numeric and hop leg,
re-derivations, the tier-0 L591 edge ruled an explicit antecedent; grade
PASS, tier 1 asserted with conditions.

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/grader_checks.out|grader_checks.out]]: ...

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/grader_checks.py|grader_checks.py]]: ...

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/independent_leg.py|independent_leg.py]]: ...

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/independent_leg_output.txt|independent_leg_output.txt]]: ...

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/report|report]]: On 2026-10-07 a fresh-context reviewer (Claude Opus 5.5) ran a tier-1
refutation-charge review of L610. It re-derived every display, re-ran the
three evidence programs, and built an independent interval-arithmetic leg:
hop identities by simulation, the Psi_0 side conditions, the 9.4e13
coefficient against the envelope crossover on 201 conductors, and the
kappa = 1 bounds. The verdict is refutation-failed, conditional on L591
(A.4) and (C.2), with five non-refuting findings.

***

**Files.**

- `report.md`: the reviewer's report, verdict refutation-failed, with
  findings F1 to F5.
- `independent_leg.py`: the reviewer's leg, outward-rounded interval
  arithmetic with exact decisions; 48 checks, 8 of them mutation controls.
- `independent_leg_output.txt`: the leg's full printed output of
  2026-10-07, ending `48/48 checks behave as stated`, `RESULT PASS`.
- `grade.md`: the grade, PASS, tier 1 asserted under the conditions of its
  section 9.
- `grader_checks.py`: the grader's leg, a 60-digit numeric cross-check
  (Part N) and an orbit-walk hop leg (Part H); 23 checks, 2 of them
  mutation controls.
- `grader_checks.out`: that leg's printed output of 2026-10-07, ending
  `23/23 checks behave as stated`, `RESULT PASS`.

**Subject.** L610 as frozen on 2026-10-07: the `statement:` field of
`wiki/theory/g1_tower/L610_two_run_hop_ceiling/_index.md` (the card has no
Conventions or Scope paragraphs) and the evidence programs
`evidence/main.py`, `evidence/resolve_recheck.py` and
`evidence/two_run_sweep.py` under that folder, with the statement fields
and `wiki/standing.md` rows of L29, L328, L379 and L591. The grade records
the card, the three programs, `wiki/standing.md` and the L591 card as last
modified at 2026-10-07T22:58:16Z, and no subject file changed after the
extraction was written at 22:58:34Z. The report names that extraction as
`tmp/review_L610/subject.md`, an ignored temporary file that is not
retained; the grader found its statement and premise texts equal to the
named repository files as they stood on 2026-10-07. The assignment also
named `_proof.md`, which does not exist: every proof of L610 sits in its
statement field, which the extraction carried whole. The grade rules this
defect of form immaterial.

**Filing.** The reviewer, a fresh-context session of Claude Opus 5.5,
wrote the report during the blind cycle and returned it as text, since it
could not write the file itself. The commissioner filed that
text verbatim as `report.md` on 2026-10-07T23:24Z, before the grade. The
grader, a separate fresh-context session of Claude Opus 5.5 distinct from
the author and the reviewer, found the filed file byte-identical to the
returned text and ruled that a report written during the blind cycle and
filed verbatim meets the contract. The reviewer wrote its leg and the
leg's output into this folder before the filing.

**Exposures and ruling.** The report discloses two exposures. First, the
docstring of `resolve_recheck.py`, which lies inside the subject, says that
its certificates "close the gaps the earlier checks found" and cites a
`RESOLUTION.md` that is not in the tree; `main.py` similarly speaks of "the
plan" and its 7.5e13 line. Second, one directory listing showed the names
`verify/_index.md` and `verify/main.py`, unopened, and reading
`wiki/standing.md` showed its header and the unrelated rows L1 and L2. The
grader's content test found nothing in the report that could only have
come from these texts, and ruled both exposures immaterial.

**Grade.** PASS, tier 1 asserted for the statement as frozen on
2026-10-07. Outright: (0.1)-(0.3), (1.2), (2.3) and the C-to-T lemma
(a)-(c). As implications from L591 (A.4) and (C.2) as that row's statement
field reads on 2026-10-07, with (C.3) classical: (1.1), the section 2 Lemma
and (2.2), (3.1), (3.2), section 3(c), (4.1)-(4.2), (5.2)-(5.3) and the
22845 cap. Also the finite sub-claim of 3(c) at the tested conductors, as
the reviewer's check C6 certifies it. L591 read proved, tier 0, and the
grade rules it an explicit antecedent of the statement, so the tier does
not certify those clauses. The acceptance does not cover the positioning
sentences of finding F5 as claims about other rows. The exact
certification of the 3(c) sub-claim and of the fixpoint side conditions on
the correct side rests on the reviewer's leg, not on the author programs
(F2, F3).

**Reruns.** From the repository root, each with exit 0:

```sh
python3 wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/independent_leg.py
python3 wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/grader_checks.py
```

The first takes about four minutes (the grader timed 3 min 47 s) and
`--quick` uses a sparser conductor grid; its docstring says "about two
minutes". The second takes about one minute. Neither writes to the tree.

**Open findings.** The grade's section 9 item 5 lists repairs that do not
affect the tier and are not made at this filing: naming the section 2
Lemma, the 22845 cap and (1.2) in section 6's lists and renaming the
smoothness bound `P` (F1, a statement edit that would create a new frozen
subject); deciding the side conditions of `main.py` and
`resolve_recheck.py` on the lower bracket (F2); replacing the two checks
of `main.py` that cannot fail and deciding the refinement checks exactly
(F3); tightening the `sqrt 3` bracket, separating the default output paths
of the three programs, and removing or filing the cited `RESOLUTION.md`
(F4); and correcting the leg's docstring run time to about four minutes.

Formatting after the grade: `report.md` and `grade.md` each have a blank line inserted before two lists, so that the wiki reads them as lists; no word of either text changed.
