---
name: theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2
desc: |
  Second refutation-charge whole-claim review of L325, of the statement as
  corrected on 2026-10-07: the reviewer's report (Opus 5.5; verdict
  refutation-failed, four wording findings) and the separate grader's grade
  (Opus 5.5; PASS, the tier-1 acceptance with s_0 of (e) read as fixed, tier
  2 declined), with the reviewer's legs and the grader's spot-check; it
  does not warrant the statement as repaired after it.
tags: []
sources: []
created: 2026-10-07T22:02:39Z
updated: 2026-11-11T02:56:00Z
---

# theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/_index|..]]

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/grade|grade]]: Grade of the L325 refutation-charge review of the repaired statement as of
2026-10-07 by a separately spawned fresh-context grader (Opus 5.5):
verbatim filing confirmed, contract and independence checked, the three
disclosed exposures ruled immaterial, (a), (b), (c) and (e) re-derived by
hand, author evidence and reviewer legs rerun, own spot-check added; grade
PASS, verdict refutation-failed confirmed, tier 1 asserted with filing
conditions, tier 2 declined.

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/grader_spotcheck.log|grader_spotcheck.log]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/grader_spotcheck.py|grader_spotcheck.py]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/report|report]]: On 2026-10-07 a fresh-context reviewer (Opus 5.5), not the author,
attacked the repaired whole statement of L325 under a refutation charge:
readings of (a), the mod-3 lemma's edge cases, every bracket and constant
of the five-way equivalence, and the quantifiers, strict bound and
contrapositive of (e), with independent T-clock code. No counterexample
or unproved load-bearing step was found; four wording findings are
filed. Verdict: refutation-failed.

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/review_checks.py|review_checks.py]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/review_checks_output.txt|review_checks_output.txt]]: ...

***

**Subject.** L325 as frozen on 2026-10-07, after the statement repair of
2026-10-07T21:10:00Z: the `statement:` field of
`wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`
with its Conventions and Scope paragraphs, `_proof.md` beside it, and
`evidence/main.py`; `evidence/_index.md` and `evidence/verify/` were outside
the subject. Premises consumed: none. Library sources: none. The reviewer read
the subject from the commissioner's frozen extraction (ignored scratch, not
retained). At the grade (2026-10-07T21:44Z) the statement field, the Scope
and Conventions paragraphs and the body of `_proof.md` in the tree were
identical to that extraction, so the subject was unchanged through the review
and the grade.

**Filing.** The reviewer wrote the report during the blind cycle and returned
it as text, since its harness did not let it write report files. The
commissioner filed that text verbatim as `report.md` on 2026-10-07T21:38Z,
before the grade. The grader compared the filed file with the commissioner's
kept copy of the returned text and found them byte-identical. The reviewer's
`review_checks.py` and `review_checks_output.txt` were in this folder before
the report's creation time (2026-10-07T21:27:04Z).

**Verdict and grade.** The reviewer (fresh-context session, Opus 5.5,
commissioned for a tier-1 refutation-charge whole-claim review, a fresh blind
cycle on a repaired statement) returned **refutation-failed**: clauses (a),
(b), (c) and (e) survive as stated, read with the base time s_0 of (e)
fixed. Four findings, all wording: the base time s_0 in (e) is fixed only
implicitly, and with s_0 free every orbit would have infinitely many 0-tame
times (Finding 1); the "exact" constants 3 and 18/5 are explicit and valid but
not sharp, the per-term ratio lying in (3, 1/ln(4/3)] with
1/ln(4/3) = 3.4761... (Finding 2); the strict "below" in (e) is true
(P_win < P_inf) but the proof does not say why (Finding 3); x indexes odd
points in (a)-(c) and T-clock values in (e), and every reading the review
checked is true (Finding 4). The grader (separately spawned fresh-context
session, Opus 5.5, distinct from the author and the reviewer) graded the
report **PASS**, confirmed the verdict and asserted
tier 1 for the statement as frozen on 2026-10-07, read with s_0 of (e) fixed,
for every s_0 and every W. It declined tier 2: the review is not a
whole-statement fidelity audit of `Collatz.L325.claim`, and no non-author
clean-checkout Lean gate was run. The reviewer observed, and the grader
confirmed, that the proof's (1) <=> (5) display keeps a strict "<" on the left,
"strict once the orbit is nonempty", which fails for a divergent full series;
the statement does not assert it and no step uses it, so it is a proof-text
overstatement, not a gap.

**Exposures.** The reviewer disclosed three, and the grade rules each
immaterial under the content test. (1) The proof's "Gloss at filing", which
recounts Finding 1 of the earlier review and its grader's confirmation:
immaterial, since its mathematics is written into the repaired statement, the
reviewer re-derived it from the statement, and the report's strongest attack
and findings concern other surfaces. (2) The Scope paragraph's tier remark on
L325(e): immaterial, since it carries no mathematics and the strength of the
charge did not follow it. (3) The file names under `evidence/verify/`, seen in
a directory listing: immaterial, since no file was opened and nothing in the
report depends on them. No message beyond the assignment reached the
reviewer. The grade asks that future extractions under this claim redact
standing remarks about the claim itself and glosses recounting earlier
reviews, and disclose the redaction.

**Dependency rows.** The statement and proof consume no ledger row, so the
dependency check holds vacuously. The mentioned claims L92, L63, L326 and L683
read, at the report and at the grade, proved at tiers 0, 1, 0 and 0; none is a
premise, so no later standing change can make this acceptance stale.

**Files.**

- `grade.md`: the grader's grade, PASS, tier 1 asserted with seven filing
  conditions, tier 2 declined.
- `report.md`: the reviewer's report, filed verbatim; verdict
  refutation-failed with four findings.
- `review_checks.py`: the reviewer's 17 checks in six legs (A to F), walking
  the T-clock directly, exact arithmetic and certified logarithm enclosures.
- `review_checks_output.txt`: the output of the reviewer's full run of
  `review_checks.py`, 17 of 17 passing.
- `grader_spotcheck.py`: the grader's spot-check on seeds neither earlier
  program used, with 80-digit decimal logarithms.
- `grader_spotcheck.log`: the output of `grader_spotcheck.py`, every leg
  passing.

From the repository root, with `W` this folder:

```sh
W=wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2
uv run --no-sync python $W/review_checks.py
uv run --no-sync python $W/grader_spotcheck.py
```

Add `--quick` to `review_checks.py` for reduced ranges. The grader reran both
in the repository `.venv` (Python 3.14.6): `review_checks.py` exit 0, 17 of 17,
about 8 s, output identical to `review_checks_output.txt`;
`grader_spotcheck.py` exit 0, every leg passing.

**What the record covers and does not.** The grade's PASS is the tier-1
acceptance of the whole statement as frozen on 2026-10-07, with (e) read with
s_0 fixed. Adding "fix a base time s_0" to the statement field would make a
new frozen subject that this record does not cover. Clause (e) stays
conditional on its floor hypothesis; the Scope paragraph's composition with
L683 lies outside the statement and outside this warrant. The statement as
repaired with that phrase is the subject of the record at
`../refutation_review_3/`. The record does not speak to the Lean declaration
`Collatz.L325.claim` or its fidelity. Reviewer and grader are identified by
role and model only.
