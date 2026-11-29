---
name: theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13487 as frozen on
  2026-11-29: the reviewer's report (verdict refutation-failed; one
  observation and two wording findings, none in the statement field or
  a step of the proof) with its four programs, and the separate
  grader's grade (pass; tier 1 asserted as of 2026-11-29; two optional
  corrections, word for word) with its programs; both by fresh-context
  sessions named by role and model; the record L13487's tier 1 cites.
tags: []
sources: []
created: 2026-11-29T13:17:13Z
updated: 2026-11-29T13:20:03Z
---

# theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/_index|..]]

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/capcheck.py|capcheck.py]]: ...

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/check_corrections.py|check_corrections.py]]: ...

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/compare_copies.py|compare_copies.py]]: ...

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/exact.py|exact.py]]: ...

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13487, by a separately
started fresh-context grader (Claude Opus 5.5): assignment and contract
checks, a re-derivation of the proof, reruns of the frozen evidence and
the reviewer's programs, every number recomputed by a third route in
decimal arithmetic, rulings on the heights above the table's and on
compiled-cache files, and two optional corrections word for word. Grade
pass; accepted verdict refutation-failed; tier 1 asserted as of
2026-11-29 on the conditions it lists.

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/grade_check.py|grade_check.py]]: ...

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13487 (exclusion of plateaus
of bounded spread), examined 2026-11-29 by a fresh-context reviewer
(Claude Opus 5.5), not the author. Attacks: a line-by-line
re-derivation from L13486's statement field, with each use of it
checked against its clause; every number of the Statement section
recomputed by rational enclosures and thresholds built from the
definitions; an exhaustive search for a counterexample over all plateau
words below a proved height cap, complete at depths 7 to 13; and the
claim read against six research pages. Findings: one observation on
heights above the table's, one loose sentence and one overstated
coverage sentence, none in the statement field or a step of the proof.
Verdict: refutation-failed.

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/search.py|search.py]]: ...

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/thresholds.py|thresholds.py]]: ...

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Claude Opus
  5.5), verdict **refutation-failed**, with findings F1 to F15.
- `exact.py`, `thresholds.py`, `search.py` and `capcheck.py`: the
  reviewer's four programs, as in the report's fenced blocks. They use
  the standard library only. They stay in one folder, because
  `exact.py` is a module that the other three import and `capcheck.py`
  imports the other two.
- `grade.md`: the grade (separately started fresh-context session,
  Claude Opus 5.5), grade **pass**, accepted verdict
  **refutation-failed**, tier 1 asserted as of 2026-11-29 on its four
  conditions.
- `grade_check.py`: the grader's own recomputation of every number of
  the Statement section, by a third route.
- `compare_copies.py`: the grader's helper, which compares the four
  programs of this folder with the report's fenced blocks.
- `check_corrections.py`: the grader's check that each old text of its
  two corrections occurs exactly once in the reviewed text.

**Subject.** L13487 as frozen on 2026-11-29 at 12:16:19Z: the
`statement:` field and the Statement section of
`wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index.md`,
and the files `_proof.md`, `evidence/_index.md` and `evidence/main.py`
of the same claim folder. Given with it:

- the premise: the `statement:` field of
  `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/_index.md`
  with that claim's row of `wiki/standing.md`;
- six research pages of the corpus that treat the same plateaus by
  other means, as text to read the claim against, not as premises and
  not as evidence. The file `subject/context/PATHS.txt` lists their
  repository paths.

The reviewer read an extraction of exactly these. It is kept, with the
reviewer's assignment, the grader's assignment and the two contract
texts they were given, in the claim's folder
`evidence/assets/refutation_review/`. The premise and the six pages are
kept there under `subject/premises/` and `subject/context/` with `.txt`
after their names, so that their links are not read as links of this
folder; their text is unchanged.

**What the record establishes.** The claim survived the review: no
counterexample, no invalid inference and no unstated premise was found,
by the reviewer or by the grader's own re-derivation. Every use of
L13486 matches a clause of its statement field with that clause's own
hypotheses met; the report lists the ten uses. Every number of the
Statement section (the table, the sentence on spread 4, the control at
spread `M/4` and both lists of depths) was reproduced exactly by three
routes that differ in arithmetic and in algorithm: the evidence, the
reviewer's and the grader's. An exhaustive search over all plateau
words below a height cap proved for every word, slope and spread found
no integer that follows a plateau word: complete at depths 7 to 13,
partial at depth 14, absent from depth 15 on. Nothing in the six
research pages contradicts the claim, and none of their families is a
counterexample. The findings:

- F9, an observation: the table's `B_max` ends the first run of heights
  at which the hypotheses hold. Above it they hold again at a few
  heights (at depth 12 at height 102; at depth 13 from 229 to 234; none
  at depths 15 and 16). The grade rules that no sentence of the
  Statement section is false or incomplete for this and that none is to
  be added: an exclusion at those heights would be a stronger reading,
  to be filed as a new claim.
- F11: one sentence of section 8 of the proof page said that above the
  reach a shadow "can persist" and that nothing excludes it. With F9
  the grade rules it false as worded, and rewrites it.
- F12: one sentence of the evidence page overstated the depths of one
  sub-check.
- The other findings record what was checked and found correct.

The grade gives two corrections, each word for word, both outside the
`statement:` field, and depends on neither. Both are made; the claim
page lists them under "Where the text differs from the reviewed text".

**What the tier covers.** The implication that the statement field
gives, with L13486 at tier 1 as its one premise. The grade asks that
L13486's live standing row and statement field be read again at filing.
They were, on 2026-11-29: tier 1, no stale mark, the field as supplied.
The tier does not assert that the hypotheses hold anywhere beyond the
heights, depths and seed sizes that the Statement section computes.

**Independence.** The reviewer and the grader each ran in a fresh
context and were given only their own assignment. The author requested
the review and built the extraction and both assignments. Each session
was shown, unasked, a general instruction file for agents that carries
no mathematics and nothing about this claim, and each disclosed it. The
grade rules that the six research pages widened the attack and narrowed
nothing: no finding rests on them. Both sessions ran the frozen
evidence by a command that may have let the interpreter write
compiled-cache files in the checkout they ran it in; the grade rules
that this changes no reviewed text and no result.

**Four assignment defects the grade names,** each ruled immaterial or
cured.

- The assignment took its list of consumed claims from the proof page's
  own sentence. The reviewer and the grader each derived the list from
  the text and found it right.
- The six research pages go beyond the bare cut of a subject. They are
  labelled as context, say nothing about this claim and carry no
  verdict on it.
- The assignment gave the freeze time and named no revision. The
  reviewer read only the extraction, and the frozen evidence prints
  the extracted program's own checks and constants.
- The assignment did not say how the premise's standing is checked at
  filing. The grade makes that check its first condition.

The grade also notes three small inaccuracies of the report that change
no ruling: the heights of F9 are short runs, not isolated heights,
except at depth 12; the partial search at depth 14 covers heights up to
471, not 470; and one sentence on writes in the checkout is qualified
by the report's own disclosure.

**Filing edits.** The report and the grade are filed as written, with
these mechanical edits:

- each has a page header added before its text: front matter, its own
  title line, and a separator;
- an empty line is inserted before a list where the page format needs
  one, in twenty-one places of the report and seventeen of the
  grade. No word changes.

Neither text contained a machine-local path. The programs are copied
unchanged from the fenced blocks of the report and of the grade.

The kept extraction is unchanged apart from the names of the premise
and context texts. One page is added to its folder,
`subject/_index.md`, which was not part of the text the reviewer read:
the kept proof page and evidence page link to the claim card by the
relative paths they had in the claim's folder, and that page is where
those links arrive.

**Rerun.** From the repository root, each program of this folder runs
as `uv run --no-sync python <its path>` and exits 0 when its checks
hold. `thresholds.py`, `capcheck.py` and `grade_check.py` take no
arguments. `search.py` takes the depths to search, as the report
gives them, or the word `caps`. `compare_copies.py` takes the path of
`report.md`. `check_corrections.py` takes the kept folder
`evidence/assets/refutation_review/subject`, and checks the corrections
against the text as it was read, not against the current pages. The
slowest of them takes under a minute.
