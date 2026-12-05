---
name: theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report
desc: |
  A second reader's focused report of 2026-12-05 on three results of
  the closing text of working notes of October 2026, filed whole, with
  its program for the third result. The criterion for step B on words
  of 1s and 2s stands after one repair, the count taken on nonzero
  classes; its consequence stands; a threshold for words with small
  excess stands on L328 and adds no exclusion to L2170. The page says
  what was read, what the report does not cover and what the filing
  changed. No tier is asserted.
tags: []
sources: []
created: 2026-12-05T09:31:23Z
updated: 2026-12-05T09:35:23Z
---

# theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report

[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/_index|..]]

[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report/report|report]]: Focused report of a second reader, examined 2026-12-05, on three
results of the closing text of working notes of October 2026: the
criterion for step B on words of 1s and 2s (stands after one repair,
the count taken on nonzero classes), its consequence for a class on
which step B holds (stands), and a threshold for words whose windows
have excess at most 21/20 (stands on L328, and adds no exclusion to
L2170). Line by line, with three programs of the reader's own. The
report asserts no tier.

[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report/strip_checks.py|strip_checks.py]]: ...

***

**Files.**

- `report.md`: the second reader's report, whole. Its first line is
  the verdict, one word for each of three results:
  `REPAIRED STANDS STANDS`. The line after it names the reader by
  role and model and gives the date of the examination, 2026-12-05
  (UTC).
- `strip_checks.py`: the reader's program for the third result, a
  byte copy of the block that the report prints. It counts the words
  of 1s and 2s whose windows have excess at most 21/20 in absolute
  value, by two methods, checks the constants and the threshold of
  that result with exact integers, and tests an example word. It is
  not evidence for the claim of this folder.
- The reader's two other programs, `classes.c` and `word_checks.py`,
  are the evidence of the claim. They are kept under the claim's
  `evidence/util/`, as byte copies of the blocks that the report
  prints, and
  [the evidence page](../../_index.md) says how they run.

**Subject.** The reader read two texts, neither of which was ever on
the default branch. Both are kept under the claim's
`evidence/assets/focused_report/`.

- `judge_proofs.txt`: the closing text of working notes of October
  2026, up to its line 516. The notes end with a closing text, which
  re-derives the results of the notes' proposals and settles the
  disputes over them. The bare line numbers of the report are lines
  of this file.
- `statement.txt`: the statement of the problem that the notes were
  given, in the part that the reader received. The numbers that the
  report writes with an S are lines of this file.

The same folder keeps the closing text's check for the first result,
the programs `j03_onetwo.py` and `jlib.py` with the outputs
`j03_onetwo_1_14.txt` and `j03_onetwo_15_20.txt`, which the reader
compared with the text. The reader was also given a log of the runs,
two more programs of the closing text with their outputs, and its
assignment. The repository does not hold these. Finding 15 of the
report lists the pages of the corpus that the reader used.

**What the report finds.** It reads three results line by line and
gives each a word.

- **The criterion (repaired).** Findings 1 to 6. The lemma on the
  states, the list of the witnesses, the criterion for step B, the
  lengths 1 and 2 and the corollary for states at least 3 stand. The
  count of the closing text's line 201 is wrong when read over all
  classes, since the zero class has J = 0; over the nonzero classes
  it is right. A parenthesis at line 60 omits a forcing with no
  negative entry. These are clauses (a) to (d) of
  [the claim](../../../_index.md).
- **The consequence (stands).** Finding 7 gives the statement that
  the proof supports. It is clause (e) of the claim. The last
  sentence of that item of the closing text, at lines 246 and 247, is
  outside the verdict.
- **A threshold for words with small excess (stands).** Findings 8 to
  14. The count F(120) = 5280 and the threshold 2 * 5280^14 hold on
  L328 with its qualification; for integral words L2170 already gives
  a smaller bound, so the result adds no exclusion; the cutoff of the
  closing text differs from the one on the corpus's pages. No claim
  is filed for this result.

[A further reader's report](../focused_report_2/_index.md), the
second record, reads the repair of the count and finds that it
stands.

**What the record does not cover.** It asserts no tier. It is not a
review of the claim card: the card and its proof page were written
after it, from the closing text and from the report. Finding 15
states its limits: the scan of all classes stops at the listed
words; the reader did not examine the closing text's general search
for witnesses, its statements on bounded oscillation, or the
published proof behind L328; and the report decides neither L526 nor
whether the exclusions on file cover the words that remain.

**Independence.** The reader is a session of the model that the
report names, another family than the author of the claim card. It
was given the two texts above, the closing text's programs and
outputs, the log of the runs and an assignment. It was not given the
rest of the closing text, which rules on the other texts of the
notes, or those other texts. It was asked to read the three results
line by line, to test the first by a scan of all classes that does
not use the closing text's search, and to recount the figure behind
the third by a method of its own.

**Filing edits.** The report and the two texts are copies, with these
edits and no other. The words that the texts use for the notes and
for their parts stay as written.

- `report.md` has a page header added before its text: front matter,
  a title line and a separator.
- In the line of `report.md` that names the reader, the path of the
  closing text in the reader's own folder is replaced by the path of
  the kept copy in this repository.
- In findings 9 and 15 of `report.md`, the path of the assignment in
  the reader's own folder is replaced by the words "the assignment,
  which the repository does not hold", in finding 9 with its section
  number.
- In `judge_proofs.txt`, line 3, the path of a folder of the notes is
  replaced by the words "a folder of working notes, not held".
- In `statement.txt`, line 6, a placeholder for a checkout is
  replaced by the words "the root of the repository"; in lines 15
  and 16 the same placeholder is removed before a path of this
  repository; in lines 13 and 14 the path of a folder of the notes is
  replaced by the words "a folder of working notes, not held". Line
  176 lists four files of the first of these folders, which are not
  held.

No line of the two texts was added, removed or moved: they have 516
and 177 lines, as the reader read them. The programs in the report's
blocks are unchanged.

**Rerun.** From the repository root:

    python3 -I -B \
        wiki/theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report/strip_checks.py

It needs Python 3.9 or later and its standard library, takes a few
seconds, and exits 0 when its checks hold. Its checks are bare
assertions, so it must not be run with `-O`. Its last lines are

    growth bits 1902 1769
    cuts, 3 / 4 / other 2 299 5

The evidence command does not start it.
