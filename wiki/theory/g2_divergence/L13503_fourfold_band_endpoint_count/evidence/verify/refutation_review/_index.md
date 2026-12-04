---
name: theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13503 as frozen on
  2026-11-30: the reviewer's report (verdict refutation-failed; one
  false inequality whose conclusion holds, and two inaccurate remarks
  outside the claim) with its four programs, and the separate grader's
  grade (pass; tier 1 asserted as of 2026-11-30, as a theorem
  conditional on a published Subspace theorem; seven corrections word
  for word, none in the statement field and none required) with its
  program; both by fresh-context sessions named by role and model; the
  record L13503's tier 1 cites.
tags: []
sources: []
created: 2026-11-30T01:32:53Z
updated: 2026-12-04T02:15:00Z
---

# theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/_index|..]]

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/bins.py|bins.py]]: ...

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/constants.py|constants.py]]: ...

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/endpoints.py|endpoints.py]]: ...

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13503, by a separately
started fresh-context grader (Claude Opus 5.5): assignment and contract
checks, a re-derivation of the weakest steps, reruns of the frozen
evidence and of the reviewer's four programs, checks by a third route
of its own, rulings on five findings, and seven corrections word for
word, none of them in the statement field and none required. It names
three defects of the assignment and rules each immaterial. Grade pass;
accepted verdict refutation-failed; tier 1 asserted as of 2026-11-30,
as a theorem conditional on the published theorem, on the five
conditions it lists.

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/grader_checks.py|grader_checks.py]]: ...

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/orbit_b.py|orbit_b.py]]: ...

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13503 (the endpoint count in
fourfold bands), examined 2026-11-30 by a fresh-context reviewer
(Claude Opus 5.5), not the author. Attacks: every lemma re-derived, the
published Subspace theorem's use checked hypothesis by hypothesis
against the library's page, the constants recomputed in rational
interval arithmetic, endpoints counted backward and over every band
system up to X = 2^26, the step from equal bin sums to equal numerators
tested at sizes up to 2^153, and the rank argument of clause (b)
sampled with a control. Findings: one false inequality whose conclusion
holds, and two inaccurate remarks outside the claim. Verdict:
refutation-failed.

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Claude Opus
  5.5), verdict **refutation-failed**, with findings F1 to F5.
- `constants.py`, `endpoints.py`, `bins.py` and `orbit_b.py`: the
  reviewer's four programs, as in the report's fenced blocks.
- `grade.md`: the grade (separately started fresh-context session,
  Claude Opus 5.5), grade **pass**, accepted verdict
  **refutation-failed**, tier 1 asserted as of 2026-11-30 on its five
  conditions.
- `grader_checks.py`: the grader's own checks, by routes that neither
  the author nor the reviewer used.

**Subject.** L13503 as frozen on 2026-11-30 at 00:25:33Z: the
`statement:` field and the Statement section of
`wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index.md`,
and the files `_proof.md`, `evidence/_index.md` and `evidence/main.py`
of the same claim folder. One premise was given with it: the library's
page
`library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem.md`,
whole. The reviewer read an extraction of exactly these. It is kept,
with the reviewer's assignment, the grader's assignment and the two
contract texts they were given, in the claim's folder
`evidence/assets/refutation_review/`. The premise text is kept there
under `subject/premises/` with `.txt` added to its name, so that its
links, which are written for the library, are not read as links of this
folder; its text is unchanged. The two hand-off messages that opened
the reviewer's and the grader's sessions are not kept; the grade names
them `handoff_reviewer.md.txt` and `handoff_grader.md.txt`, and the
report names the first. The grade records what they carried: the
reviewer's held
only reading rules, the location of the frozen checkout, the run
commands and the rules for working on the machine, with no mathematics
and no verdict; the grader's held reading rules, run commands and the
fact on which section 2.3 of the grade rules.

**What the record establishes.** Clauses (a), (b) and (c) survived the
review, as theorems conditional on the published theorem: no
counterexample, no invalid inference on which the proof rests and no
unstated premise was found, by the reviewer or by the grader's own
re-derivation. The published theorem is applied hypothesis by
hypothesis as the library's page states it. The findings:

- F1: section 10 of the proof page wrote an inequality that is false,
  `8 L_j > 2 * 4 L_j`. The conclusion it served holds, because a value z
  of the band has `2 z < 8 L_j`.
- F2: the control at `X = 2^48`, and the evidence item on the four
  pieces at `X = 2^100`, pair every position of advance 1 with the
  next. The proof pairs positions only inside blocks of at least 8
  positions, so on those short pieces its own count of pairs is 0. In
  the proof's own terms the control's numbers are 420 against 216, where
  the page had 156 against 90. The control's conclusion stands. The
  grader corrects one sentence of the report on this point: the item at
  `2^100` passes with the proof's own count as well.
- F3: the remark on the map `5x + 1` in section 12 claimed its count at
  any clock of order `log X`. It is false at short clocks; the reviewer
  proves this and counts. The remark is marked as outside the claim.
- F4, an observation: the step from equal bin sums to equal numerators
  fails at every size that was computed, up to `X = 2^153`. The proof
  claims that step only above a threshold that is not effective, and
  the reviewer estimates from the proof's own constants that the
  argument takes hold only for `log2 X` above about `7.8 * 10^7`. A
  failure at a finite size shows only that the threshold is larger.
- F5, a disclosure: the textbook facts the proof uses without citation.

The reviewer counted the endpoints of clean paths backward from every
endpoint and over every band system below X for `X = 2^14` to `2^26`;
the largest count is 1286, at `2^26`, against `X^0.499` of about 8046.
These finite counts test nothing at large X, and the report says so.

The grade gives seven corrections, word for word: one for F1, which it
recommends, five for F2 and one for F3, which it calls optional. None
is in the statement field and the grade depends on none. All seven are
made, and the claim page lists them under "Where the text differs from
the reviewed text".

**What the tier is conditional on.** The grade states five conditions.

- The claim is a theorem conditional on the finite-place rational
  Subspace theorem exactly as the library's page states it. The library
  holds that theorem at read status claims checked: its statement was
  compared with the page image of its source, and its proof was not
  verified, by the library or by this review.
- The extraction is the frozen text of the four subject paths. It was
  built from the text of those paths at the freeze time, and it is kept
  in this record.
- The proof consumes no claim of the corpus.
- This page and the claim page state the exposure described under
  "Three assignment defects" below, with its ruling.
- The other requirements of the tier law are met.

The tier does not cover any text of the claim page outside the reviewed
extraction.

**Independence.** The reviewer and the grader each ran in a fresh
context and were given only their own assignment. The author requested
the review and built the extraction and both assignments. Each session
was shown, unasked, general working instructions for agents that carry
no mathematics and nothing about this claim, and each disclosed it.
While the reviewer was working, the grader's assignment and the
contract text for the grader stood in the reviewer's folder for under a
minute and were then moved out until the reviewer had finished. The
reviewer had been told to read only its assignment, its contract and
the subject, and its report lists exactly those. The grader was told of
this and rules that no exposure is shown and that any would be
immaterial.

**Three assignment defects the grade names,** each ruled immaterial.

- The library's page was given to the reviewer whole. Beside the
  theorem's statement and read status it carries paragraphs on the
  claims that use the theorem: one on three other claims, and one on
  how this claim's proof applies it. The grade rules that this text was
  excluded material that reached the reviewer, and that the exposure is
  immaterial: the paragraph on this claim restates section 7 of the
  proof page, the other bears on nothing the report uses, and the
  report sets both aside.
- The evidence program imports its check helper from the repository's
  tools, and the helper was not in the extraction. So nobody in the
  review read how a failed check becomes a failing exit status. No step
  of the proof and no part of the verdict rests on that status, and
  every number the verdict uses was reproduced by the reviewer's code
  and by the grader's.
- The assignment names the subject by its paths and the time of the
  freeze, and pins no revision. The reviewer read the supplied
  extraction, and the frozen evidence, rerun by both, prints the check
  names and pinned values of the extracted program.

**Filing edits.** The report and the grade are filed as written, with
these mechanical edits:

- each has a page header added before its text: front matter, its own
  title line, and a separator;
- the grade came back with its one-line summary above its title; here
  the title comes first and the summary line stands directly under it;
- an empty line is inserted before a list where the page format needs
  one, in two places of the report and one place of the grade;
- two true lines of the report are retyped so that the repository's
  check of printed arithmetic does not misread them. In the check label
  that begins `3 * 10^-4 * 7/10`, the exponent is written `10^(-4)`, in
  the report's copy of `constants.py`, in its copy of that program's
  output and in the filed program. In the line of part (c) on the size
  of M, which subtracts `19/20` from `(7/10)α`, the minus sign was the
  typographic one and is now the keyboard's.

No word and no number changes. Neither text contained a machine-local
path. The programs are copied from the fenced blocks of the report and
of the grade as filed, so `constants.py` carries the retyped label.

The kept extraction is unchanged apart from the name of the premise
text. One page is added to its folder, `subject/_index.md`, which was
not part of the text the reviewer read: the kept proof page and
evidence page link to the claim card by the relative paths they had in
the claim's folder, and that page is where those links arrive.

**Rerun.** From the repository root, each program of this folder runs
as `uv run --no-sync python <its path>` and exits 0 when its checks
hold. None takes a required argument; `endpoints.py` and `bins.py` also
accept `--quick`. The longest, `endpoints.py`, takes under half a
minute. They need the repository environment, numpy included.
