---
name: theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13504 as frozen on
  2026-11-30: the reviewer's report (verdict refutation-failed; the
  finite certificate recomputed on every cell by an independent route,
  and five points of wording outside the statement) with its two
  programs, and the separate grader's grade (pass; tier 1 asserted as of
  2026-11-30, as a theorem conditional on a published Subspace theorem;
  five corrections word for word, none in the statement field and none
  required) with its three programs; both by fresh-context sessions
  named by role and model; the record L13504's tier 1 cites.
tags: []
sources: []
created: 2026-11-30T04:03:31Z
updated: 2026-12-04T02:15:00Z
---

# theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review

[[theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/_index|..]]

[[theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/certificate_forward.py|certificate_forward.py]]: ...

[[theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/compare_frozen.py|compare_frozen.py]]: ...

[[theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/extract_blocks.py|extract_blocks.py]]: ...

[[theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/finite_model.py|finite_model.py]]: ...

[[theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13504, by a separately
started fresh-context grader (Claude Opus 5.5): assignment and contract
checks, a re-derivation of the weakest steps, reruns of the frozen
evidence and of the reviewer's two programs, a third exact route to the
certificate that agrees with the filed program cell by cell, rulings on
eleven findings, and five corrections word for word, none of them in
the statement field and none required. It corrects two points of the
report's reasoning and names three defects of the assignment, each
ruled immaterial. Grade pass; accepted verdict refutation-failed; tier
1 asserted as of 2026-11-30, as a theorem conditional on the published
theorem, on the six conditions it lists.

[[theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/grader_certificate.py|grader_certificate.py]]: ...

[[theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13504 (the endpoint count in
bands of width five and eight), examined 2026-11-30 by a fresh-context
reviewer (Claude Opus 5.5), not the author. Attacks: every section
re-derived, the published Subspace theorem's use checked hypothesis by
hypothesis against the library's statement, the finite certificate
recomputed on every cell by a forward recursion with residues, the
lemmas on labels and records run on true paths, endpoints counted
exhaustively up to Y = 2^21, and the step from equal bin sums to equal
numerators tested at Y = 3^27. Findings: the certificate holds, and
five points of wording outside the statement. Verdict:
refutation-failed.

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Claude Opus
  5.5), verdict **refutation-failed**, with findings F1 to F11.
- `certificate_forward.py` and `finite_model.py`: the reviewer's two
  programs, as in the report's fenced blocks.
- `grade.md`: the grade (separately started fresh-context session,
  Claude Opus 5.5), grade **pass**, accepted verdict
  **refutation-failed**, tier 1 asserted as of 2026-11-30 on its six
  conditions.
- `grader_certificate.py`, `compare_frozen.py` and `extract_blocks.py`:
  the grader's three programs, as in the grade's fenced blocks.

**Subject.** L13504 as frozen on 2026-11-30 at 02:41:32Z: the
`statement:` field and the Statement section of
`wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/_index.md`,
and the files `_proof.md`, `evidence/_index.md` and `evidence/main.py`
of the same claim folder. Two more texts were given with it. One is the
statement of the published theorem, with its conventions, scope and
read status, cut from the library's page
`library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem.md`;
the rest of that page, which lists the claims that use the theorem, was
left out. The other is `tools/core/harness.py`, the helper that the
evidence program imports. The reviewer read an extraction of exactly
these. It is kept, with the reviewer's assignment, the grader's
assignment and the two contract texts they were given, in the claim's
folder `evidence/assets/refutation_review/`. The premise text is kept
there under `subject/premises/` with `.txt` added to its name. The
hand-off message to the reviewer, which the report and the grade name
`handoff_reviewer.md.txt`, and the message that handed the grader its
assignment are not kept. The grade records what they carried: the
reviewer's held only paths, the revision of the frozen checkout, the
command, a scratch folder and operating rules; the grader's fixed the
read set, the frozen checkout and its revision, the commands, the
scratch folder and the operating rules, with no mathematical content.

**What the record establishes.** Clauses (a), (b) and (c) survived the
review, as theorems conditional on the published theorem: no
counterexample, no invalid inference on which the proof rests and no
unstated premise was found, by the reviewer or by the grader's own
re-derivation. The published theorem is applied hypothesis by
hypothesis as the library states it.

The proof rests on one finite computation, the certificate of its
section 4. Three exact programs with different structures now agree on
it. The claim's own program runs a backward recursion over pairs of
labels. The reviewer's runs a forward recursion over four ordered
labels, in residues modulo several primes joined by the Chinese
remainder theorem. The grader's meets in the middle in exact integers
and derives the records by walking once around the circle of phases.
The grader's program and the claim's agree on all 363 cells, value by
value; the reviewer's agrees with both on every quantity it prints.

The findings:

- F1 and F2: the certificate holds on every cell, and what the programs
  count is the congruence modulo `3^120` that the proof needs, not the
  equality of integers.
- F3 and F4: the lemmas on labels, advances and records hold on every
  true path and window that was run, bad edges and negative advances
  included.
- F5: the step from equal bin sums to equal numerators fails at
  `Y = 3^27`, a size the proof does not cover. The grade corrects the
  report's account of why: the report's witness satisfies the size
  bound of Lemma 6.1, and what fails there is the threshold of that
  lemma. A failure at a finite size shows only that the threshold is
  larger.
- F6: exhaustive counts of endpoints for `Y` from `2^8` to `2^21` show
  no excess. They test nothing at large Y, and the report says so.
- F7: the two-site example of carries in section 4 of the proof page
  has a record that occurs only at width 8. The reviewer gives an
  example at width 5.
- F8: the least gap between cuts depends on the width as well as on the
  length. Harmless, since the width is fixed.
- F9: two checks of the evidence program cannot fail as written, one
  samples two points of each cell, and item 6 of the evidence page runs
  only on starts that lie in a band. None bears on the verdict.
- F10: the remarks of section 12 about L13503 and about seeds that are
  not integers could not be checked within the text given. They are
  marked on the page as outside the claim.
- F11: slack and wording, among them a constant to rescale in the
  remark on other widths.

The grade gives five corrections, word for word: one each for F7, F8
and F9 and two for F11. It calls all of them optional. None is in the
statement field and the grade depends on none. All five are made, and
the claim page lists them under "Where the text differs from the
reviewed text".

**What the tier is conditional on.** The grade states six conditions.

- The claim is a theorem conditional on the finite-place rational
  Subspace theorem exactly as the library states it. The library holds
  that theorem at read status claims checked: its statement was
  compared with the page image of its source, and its proof was not
  verified, by the library or by this review. The claim page must say
  so, and must say that no threshold is effective.
- The tier covers the four subject paths as frozen. A change to the
  `statement:` field would make a new subject. The five corrections
  keep the acceptance because each is made exactly as given and is
  disclosed on the claim page.
- The proof consumes no claim of the corpus.
- The report, the grade and the five programs are filed here, and their
  rerun commands work as given.
- The claim page carries the verdict in full, cites the grade, and
  names the reviewer and the grader by role and model.
- The other requirements of the tier law are met.

The tier does not cover any text of the claim page outside the reviewed
extraction.

**Independence.** The reviewer and the grader each ran in a fresh
context and were given only their own assignment. The author requested
the review and built the extraction and both assignments. Each session
was shown, unasked, general working instructions for agents that carry
no mathematics and nothing about this claim, and each disclosed it. The
grader's assignment, the contract text for the grader and the report
were put in the folder only after the reviewer had finished.

**Three assignment defects the grade names,** each ruled immaterial.

- The Statement section of the claim page ends with the words "both
  named under Standing", which point to text that was not in the
  extraction. No standing text was given, and the statement field
  itself names the theorem and the computation.
- The assignment's last sentence speaks of "a statement that holds only
  for large Y". Read strictly, that presumes the statement true; it
  means a statement asserted only for large Y. The report shows no
  deference to it.
- The contract text links three pages that were not supplied. The rule
  for assignments requires only the contract page itself.

The grade also rules that giving the helper file was not a defect.

**Filing edits.** The report and the grade are filed as written, with
these mechanical edits:

- each has a page header added before its text: front matter, its own
  title line, and a separator;
- the grade came back with one line above its title; here the title
  comes first and that line stands directly under it;
- the revision identifier of the frozen checkout, which the reviewer
  and the grader were given and quoted, is replaced by the date and
  time of the freeze, in two places of the report and two of the grade;
- the grade printed two SHA-256 digests of computed values, each in
  three places: in its text, shortened, and in the outputs of
  `grader_certificate.py` and of `compare_frozen.py`. This repository
  keeps no such digest, and each is replaced by the words "(digest
  removed at filing)". The grade's statement that the two programs
  print the same digest for each width stands in its text, and was
  confirmed when the record was filed: run as below, the two programs
  print equal digests for width 5 and for width 8;
- an empty line is inserted before a list where the page format needs
  one, in five places of the report and five of the grade, none of them
  inside a program.

No other word and no number changes. Neither text contained a
machine-local path. The programs are copied from the fenced blocks of
the report and of the grade.

The kept extraction is unchanged apart from the name of the premise
text. One page is added to its folder, `subject/_index.md`, which was
not part of the text the reviewer read: the kept proof page and
evidence page link to the claim card by the relative paths they had in
the claim's folder, and that page is where those links arrive.

**Rerun.** From the repository root, with the repository environment
(numpy included), each program runs by the command that the report or
the grade gives for it:

- `certificate_forward.py` with `small`, with `cert 5` or with `cert 8`;
- `finite_model.py` with no argument;
- `grader_certificate.py` with `small`, `cert 5`, `cert 8` or `witness`;
- `compare_frozen.py` with the paths of the claim's `evidence/main.py`
  and of `tools/core/harness.py`;
- `extract_blocks.py` with the path of `report.md` and the path of this
  folder.

The longest, `certificate_forward.py cert 5`, takes about two minutes.
