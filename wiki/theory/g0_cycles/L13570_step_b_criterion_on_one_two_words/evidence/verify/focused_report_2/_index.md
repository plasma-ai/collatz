---
name: theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report_2
desc: |
  A further reader's focused report of 2026-12-05 on five statements
  prepared for filing, filed whole, with its program. Its section 5
  concerns this claim: the criterion for step B on words of 1s and 2s
  stands as the second reader repaired it, and the count on nonzero
  classes is the only change that was needed. Sections 1 to 4 concern
  results filed elsewhere. The page says which lines concern the
  claim, what the report does not cover and what the filing changed.
  No tier is asserted.
tags: []
sources: []
created: 2026-12-05T09:49:47Z
updated: 2026-12-05T09:49:47Z
---

# theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report_2

[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/_index|..]]

[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report_2/refcheck.py|refcheck.py]]: ...

[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report_2/report|report]]: Focused report of a further reader, examined 2026-12-05, on five
statements that a first reading had prepared for filing. Its section
5 concerns this claim: the criterion for step B on words of 1s and
2s stands as repaired, with the count on nonzero classes; the proof
is derived again line by line and tested on every class of every
admissible word up to length 7 and of five longer words. Sections 1
to 4 concern results filed elsewhere. With one program. The report
asserts no tier.

***

**Files.**

- `report.md`: the further reader's report, whole. Its first line is
  the verdict, one word for each of five statements. The line after
  it names the reader by role and model and gives the date of the
  examination, 2026-12-05 (UTC).
- `refcheck.py`: the reader's program, a byte copy of the block that
  the report prints. It checks the five statements in turn. The part
  for this claim is its function `class_scan` with the last lines of
  its main block. The program is kept as printed and is not divided:
  the claim's evidence runs that part alone through the driver
  `class_scans.py` under the claim's `evidence/util/`, which loads the
  program without running its main block.

**What concerns this claim.** Section 5 of the report, "Step B class
count", with its opening lines and its paragraph "Scope and limits".
In the report as it was returned these are lines 151 to 172, lines 3
to 5 and line 174; the filed page has them 22 lines further down,
after its header. Sections 1 to 4 are on four statements about other
results, which are filed elsewhere. The report's line references R1,
P and PS belong to those statements, and this folder holds none of
their texts. The paragraph "Conventions for findings 1–4" does not
apply to section 5.

**Subject, for section 5.** With its assignment, which the repository
does not hold, the reader was given three texts for this claim. The
report calls them R2, G and GS, under file names of its own. All
three are kept in the claim's folder.

- R2 is the second reader's report,
  [the report of the first record](../focused_report/report.md). The
  line numbers of R2 are lines of that report as it was returned; the
  filed page has them 22 lines further down, after its header.
- G is the closing text of working notes of October 2026, up to its
  line 516, kept as `judge_proofs.txt` under the claim's
  `evidence/assets/focused_report/`.
- GS is the statement of the problem that the notes were given, kept
  as `statement.txt` in the same folder.

Section 5 also names two pages of the corpus, section B of
`whole_conductor_proof_map.md` and
`routes/additive_rotation_support/dual_rounding.md`, both under
`wiki/research/spine_potential/no_nontrivial_t_cycles_l526/`.

**What the report finds on this claim.** One word, "stands", for the
statement as the second reader repaired it.

- **The statement.** Every state is at least 1. At length 3 or more
  the witnesses are the vectors of the claim, each exactly once; the
  nonzero classes with J(t) < 1 number `|I|`, and the classes with
  J(t) < 1 on the whole quotient number `1 + |I|`. At lengths 1 and 2
  there is no witness, and only the zero class has J(t) < 1. At every
  length step B fails when every state is at least 3.
- **The repair.** The second reader's reason is right for the closing
  text's sentence at its line 201, read as a count over all classes:
  the zero class has J = 0. The closing text restricts its test for a
  witness to the nonzero classes at its line 50; read with that
  restriction, the sentence gives the intended count. The
  qualification of the count is the only change that the statement
  needed.
- **The proof.** Three passages derive it again, line by line: the
  inverse, the classes and the equal sums over the two letters; the
  one drop and the one rise, and the cases for the place of the drop,
  with indices modulo the length; the height, the two ratios of rows,
  the distinct witnesses, and the lengths 1 and 2.
- **The program.** `class_scan` tests every class, the zero class
  included: on every word of 1s and 2s with positive conductor up to
  length 7; class by class on two longer words, with 2,428,309 and
  19,205,525 classes; and, by a second way that groups the classes in
  progressions and accounts for each of them, on three more. One of
  these has length 24 and conductor 4,115,616,974,623; there it finds
  the zero class and six witnesses.

**What the record does not cover.** It asserts no tier. It is not a
review of the claim card: the reader read the second reader's
statement and the closing text, not the card or its proof page. By
its last paragraphs, the reader did not rerun the programs it was
given, and did not reproduce the scans of the second reader. Its
section 5 says that the criterion classifies the witnesses on this
alphabet and is no universal supplier of step B.

**Independence.** The reader is a session of the model that the
report names. It is the model that the second reader's report names,
in a session of its own, and another family than the author of the
claim card. It was given the second reader's report, so it read the
repair with the second reader's reasons before it. Its derivation is
its own, and so is its program; the way of scanning by progressions
is used by no other program of this claim.

**Filing edits.** The report is a copy, with these edits and no
other. Its own words for the notes and for the readers stay as
written.

- `report.md` has a page header added before its text: front matter,
  a title line and a separator.
- In line 5 of the report as returned, the path of the assignment and
  the path of the folder of the supplied texts, both in the reader's
  own folder, are replaced by the words "the assignment, which the
  repository does not hold, and, among the texts supplied with it,".
  The six file names that follow stay as the reader wrote them.

The program in the report's block is unchanged.

**Rerun.** From the repository root, by the command of the report:

    python3 -IBS \
        wiki/theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report_2/refcheck.py

It needs Python 3.9 or later and its standard library, takes about
ten seconds, and exits 0 when its checks hold. Its checks are bare
assertions, so it must not be run with `-O`. Its last line is
`all assertions passed`, after six lines `classes`, one for each
longer word of section 5 and one for (1,2,2,2). The evidence command
does not start it. [The evidence page](../../_index.md) says how the
claim's evidence runs its class scans.
