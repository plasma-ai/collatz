---
name: theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13496 as frozen on
  2026-11-29: the reviewer's report (verdict refutation-failed; its
  defects all on wording and on the evidence's account of its coverage)
  with its four programs, and the separate grader's grade (pass; tier 1
  asserted as of 2026-11-29 on its conditions, with the hypothesis
  (H68) assumed and not certified; two required and two optional
  corrections, word for word) with its programs; both by fresh-context
  sessions named by role and model; the record L13496's tier 1 cites.
tags: []
sources: []
created: 2026-11-29T11:15:02Z
updated: 2026-11-29T11:15:02Z
---

# theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/_index|..]]

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/check_corrections.py|check_corrections.py]]: ...

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/compare_copies.py|compare_copies.py]]: ...

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13496, by a separately
started fresh-context grader (Claude Opus 5.5): assignment and contract
checks, a re-derivation of the three weakest steps, reruns of the
frozen evidence and the reviewer's programs, a third computation of the
certificate, rulings on the findings with two required and two optional
corrections word for word. Grade pass; accepted verdict
refutation-failed; tier 1 asserted as of 2026-11-29 on the conditions
it lists, among them that the hypothesis (H68) is assumed and not
certified.

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/grade_check.py|grade_check.py]]: ...

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13496 (collective cycle
margin), examined 2026-11-29 by a fresh-context reviewer (Claude Opus
5.5), not the author. Attacks: the counting recursion, the certificate
recomputed by another construction, every transcendental comparison in
exact rational intervals, the lemmas tested against the map, and a
counterexample search in the maps (3x+q)/2. Findings on wording and on
the evidence's account of its coverage, none in the statement field or
the proof's steps. Verdict: refutation-failed.

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/review_certificate.py|review_certificate.py]]: ...

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/review_lemmas.py|review_lemmas.py]]: ...

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/review_qmodel.py|review_qmodel.py]]: ...

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/review_transcendental.py|review_transcendental.py]]: ...

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/run_timed.py|run_timed.py]]: ...

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/startup.py|startup.py]]: ...

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Claude Opus
  5.5), verdict **refutation-failed**, with findings F1 to F14.
- `review_certificate.py`, `review_lemmas.py`,
  `review_transcendental.py` and `review_qmodel.py`: the reviewer's four
  programs, as in the report's fenced blocks. Each uses the standard
  library only and runs on its own.
- `grade.md`: the grade (separately started fresh-context session,
  Claude Opus 5.5), grade **pass**, accepted verdict
  **refutation-failed**, tier 1 asserted as of 2026-11-29 on its six
  conditions.
- `grade_check.py`: the grader's own computation of the certificate, by
  a third route, with its exact check of one remark.
- `check_corrections.py`, `compare_copies.py`, `run_timed.py` and
  `startup.py`: the grader's helpers. They check that each correction
  applies to the reviewed text, compare copies of the reviewer's
  programs with the report's fenced blocks, run a program without
  writing a compiled cache, and measure start-up time.

**Subject.** L13496 as frozen on 2026-11-29 at 10:23:34Z: the
`statement:` field and the Statement section of
`wiki/theory/g0_cycles/L13496_collective_cycle_margin/_index.md`, and
the files `_proof.md`, `evidence/_index.md` and `evidence/main.py` of
the same claim folder. The reviewer read an extraction of exactly
these, which is kept, with the reviewer's assignment, the grader's
assignment and the two contract texts they were given, in the claim's
folder `evidence/assets/refutation_review/`.

**What the record establishes.** The statement and its proof survived
the review: no counterexample, no invalid inference, no unstated
hypothesis and no consumed premise was found, by the reviewer or by the
grader's own re-derivation. The certificate behind the `1/4` was
recomputed by two further routes, the reviewer's and the grader's, and
all agree to 20 decimals. The defects found concern text outside the
`statement:` field:

- F2: one display of section 5 of the proof page had a strict
  inequality that fails for the empty set of cycles.
- F9: section 10 of the proof page said that the evidence checks the
  remarks of section 9; the remark on convergents is not checked.
- F10 and F11: some control legs of the evidence cannot fail, and the
  quick run's stated time was a little short.
- G1, the grader's own: a remark of section 9 said that below a
  threshold the flat clause adds nothing to claim (b), which holds only
  under (H68).

The grade gives two required corrections (C1 and C2) and two optional
ones (C3 and C4), each word for word. All four are made; the claim page
lists them under "Where the text differs from the reviewed text". The
grade also amends two of the report's checklist verdicts and says why
neither voids the report.

**What the tier does not cover.** (H68), that the orbit of every
positive integer below `2^68` contains 1, is a hypothesis of two
sentences of the statement. The review and the grade treat it as
assumed, not certified: those two sentences are warranted only as
implications from it. The statement's words that the published
verification supplies (H68) are an attribution. Neither session read
the source, and the record does not certify the attribution. The
reviewer flagged the clause, and the grade rules on it.

**Independence.** The reviewer and the grader each ran in a fresh
context and were given only their own assignment. The author requested
the review and built the extraction and both assignments. Each session
was shown, unasked, a general instruction file for agents that carries
no mathematics and nothing about this claim. The reviewer disclosed it,
and the grader found nothing in it to rule on.

**Two assignment defects the grade names.**

- The assignment said that the checkout the sessions could run in stood
  at the frozen text. While the review ran, later work on other folders
  of the repository was merged into that checkout. The claim's folder
  and the helper package its program imports were unchanged, and the
  grader was told so. The grader ruled the defect immaterial: the
  extracted evidence program prints what the checkout's prints, and
  every number the verdict rests on was reproduced by programs that use
  exact arithmetic and the standard library only.
- The assignment put the computation behind (H68) outside the subject
  and did not say how to treat the statement's attribution of (H68) to
  it. The grade rules on the attribution, as above.

**Filing edits.** The report and the grade are filed as written, with
these mechanical edits:

- each has a page header added before its text: front matter, its own
  title line, and a separator;
- in the report, the eleven machine-local paths of its command lines are
  replaced by `<the frozen checkout>` and
  `<the reviewer's scratch folder>`;
- in the report, the file name of the general instruction file is
  removed from the one sentence that gave it;
- an empty line is inserted before a list in eleven places of the grade
  and one of the report, where the page format needs one. No word
  changes.

The programs are copied unchanged from the fenced blocks of the report
and of the grade.

The kept extraction is unchanged. One page is added to its folder,
`subject/_index.md`, which was not part of the text the reviewer read:
the kept proof page and evidence page link to the claim card by the
relative paths they had in the claim's folder, and that page is where
those links arrive.

**Rerun.** From the repository root, each of the reviewer's programs and
`grade_check.py` runs as `uv run --no-sync python <its path>`, takes a
few seconds at most, and exits 0 when its checks hold.
`check_corrections.py` takes the kept `subject` folder as its argument,
and `compare_copies.py` takes the path of `report.md` and this folder.
