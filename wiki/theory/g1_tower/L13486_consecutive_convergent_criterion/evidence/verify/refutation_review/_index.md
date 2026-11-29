---
name: theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13486 as frozen on
  2026-11-29: the reviewer's report (verdict refutation-failed; two
  defects, one in a consequence sentence of the card and one in the
  evidence) with its four programs, and the separate grader's grade
  (pass; tier 1 asserted as of 2026-11-29 on its conditions; required
  and optional corrections, word for word) with its programs; both by
  fresh-context sessions named by role and model; the record L13486's
  tier 1 cites.
tags: []
sources: []
created: 2026-11-29T11:28:17Z
updated: 2026-11-29T11:30:44Z
---

# theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/_index|..]]

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/apply_c8.py|apply_c8.py]]: ...

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/apply_corrections.py|apply_corrections.py]]: ...

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/compare_blocks.py|compare_blocks.py]]: ...

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/convergents_euclid.py|convergents_euclid.py]]: ...

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/convergents_independent.py|convergents_independent.py]]: ...

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/f2_witness.py|f2_witness.py]]: ...

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13486, by a separately
started fresh-context grader (Claude Opus 5.5): assignment and contract
checks, a re-derivation of all four clauses, reruns of the frozen
evidence and the reviewer's programs, a third route for the convergents
and for the table, a witness that the uncovered case of the card's
sentence occurs, and rulings on the findings with seven required and
two optional corrections word for word. Grade pass; accepted verdict
refutation-failed; tier 1 asserted as of 2026-11-29 on the conditions
it lists.

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/grade_addendum|grade_addendum]]: Addendum to the grade of the review of L13486, by the same grader in
the same role, in answer to one question from the commissioner: whether
the evidence page's short description, which names the rank among the
things checked, needs a correction after the grade's own. It does:
correction C8, word for word, required for the tier; condition 1 of
the grade is restated with it. Grade, verdict and tier are unchanged.

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/mutate_evidence.py|mutate_evidence.py]]: ...

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/orbits_independent.py|orbits_independent.py]]: ...

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13486 (consecutive convergent
criterion), examined 2026-11-29 by a fresh-context reviewer (Claude Opus
5.5), not the author. Attacks: a counterexample to clause (iv) by four
routes, the degenerate cases of the convergents, an enumeration of
convergents that does not use the rank the claim asserts, exact orbit
checks of clause (iii), and an exact recomputation of the card's table.
Two defects outside the statement field: a consequence sentence of the
card without its limit on the degrees, and an evidence leg that cannot
fail. Verdict: refutation-failed.

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/table_decimal.py|table_decimal.py]]: ...

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/table_exact.py|table_exact.py]]: ...

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Claude Opus
  5.5), verdict **refutation-failed**, with findings F1 to F4.
- `table_exact.py`, `convergents_independent.py`,
  `orbits_independent.py` and `mutate_evidence.py`: the reviewer's four
  programs, as in the report's fenced blocks. The third imports the
  second, so they stay in one folder. The fourth loads the claim's
  evidence program and runs it with one fault injected at a time.
- `grade.md`: the grade (separately started fresh-context session,
  Claude Opus 5.5), grade **pass**, accepted verdict
  **refutation-failed**, tier 1 asserted as of 2026-11-29 on its seven
  conditions.
- `table_decimal.py` and `convergents_euclid.py`: the grader's third
  routes for the card's table and for the convergents.
- `f2_witness.py`: the grader's search for plateau words on which the
  uncovered case of finding F2 occurs. It imports
  `convergents_euclid.py`.
- `compare_blocks.py` and `apply_corrections.py`: the grader's helpers.
  They compare copies of the reviewer's programs with the report's
  fenced blocks, and apply the grade's corrections to copies of the
  reviewed text.
- `grade_addendum.md` and `apply_c8.py`: the grader's addendum, with
  the program that checks its one correction. After the grade's
  corrections were applied, the author found that the short description
  of the evidence page still named the rank among the things checked,
  and asked the same grader, in the same session, to rule on that line.
  The addendum gives correction C8, makes it a condition of the tier,
  and restates the grade's first condition with it.

**Subject.** L13486 as frozen on 2026-11-29 at 10:02:13Z: the
`statement:` field and the Statement section of
`wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/_index.md`,
and the files `_proof.md`, `evidence/_index.md` and `evidence/main.py`
of the same claim folder. The reviewer read an extraction of exactly
these, which is kept, with the reviewer's assignment, the grader's
assignment and the two contract texts they were given, in the claim's
folder `evidence/assets/refutation_review/`. The reviewed text was
never on the default branch; the kept extraction is its snapshot.

**What the record establishes.** The four clauses and their proof
survived the review: no counterexample, no invalid inference, no
unstated hypothesis and no consumed premise was found, by the reviewer
or by the grader's own re-derivation. The card's table was recomputed
by two further routes and all eight rows agree. Two defects were found,
both outside the `statement:` field:

- F1: one leg of the evidence could not fail. The search for
  convergents admits a degree only when the matrix `T_m` has full rank,
  and the leg then checked that rank. The evidence page also described
  the search as coming from the definition.
- F2: the last sentence of "Size of the condition" on the claim page
  had no upper limit on the degrees. Clause (iv) needs the larger
  degree to be at most `(M-1)/2`. The grader built plateau words on
  which the uncovered case occurs, and found the sentence unproved
  there, not false: for the word it followed to the end, the least
  integer that follows the window is far above the entering bound.

The grade and its addendum give eight required corrections (C1 to C8)
and two optional ones (O1 and O2), each word for word. All are made;
the claim page
lists them under "Where the text differs from the reviewed text".

**Independence.** The reviewer and the grader each ran in a fresh
context and were given only their own assignment. The author requested
the review and built the extraction and both assignments. Each session
was shown, unasked, a general instruction file for agents that carries
no mathematics and nothing about this claim, and saw the name of the
folder it ran in. The reviewer disclosed both, and the grader ruled the
exposure immaterial by the content test.

**Two things the grade names.**

- The assignment gave the freeze time and named no revision. The grader
  ruled the gap immaterial: the reviewer read the supplied extraction,
  and the extracted evidence program prints what the frozen checkout's
  prints. Tracked text carries no commit id, so the subject stays
  identified by its paths, its freeze time and the kept extraction.
- The reviewer's first run of its fourth program left a compiled-cache
  folder beside the extraction's program. The reviewer removed it and
  disclosed it. No kept byte changed.

**Filing edits.** The report, the grade and the addendum are filed as
written, with these mechanical edits:

- each has a page header added before its text: front matter, its own
  title line, and a separator;
- in the report, the fourteen machine-local paths of its command lines
  and of one printed output line are replaced by
  `<the frozen checkout>`, `<the reviewer's scratch folder>` and
  `<the assignment folder>`;
- in the report, two sentences on what the reviewer was shown lose the
  path of the general instruction file, the path of a working directory
  and the name of a folder;
- in the grade, the five SHA-256 values of its table of files are
  replaced by "(removed at filing)", since tracked records carry no
  per-file hash. Before the removal the five values were compared with
  the kept extraction, with the same files at the frozen text, and with
  the report as saved, and all agreed;
- an empty line is inserted before a list in ten places of the grade,
  two of the addendum and one of the report, where the page format
  needs one. No word changes.

The programs are copied unchanged from the fenced blocks of the report
and of the grade.

The kept extraction is unchanged. One page is added to its folder,
`subject/_index.md`, which was not part of the text the reviewer read:
the kept proof page and evidence page link to the claim card by the
relative paths they had in the claim's folder, and that page is where
those links arrive.

**Rerun.** From the repository root, each program of this folder runs
as `uv run --no-sync python <its path>` and exits 0 when its checks
hold. Most take a few seconds; `convergents_independent.py` takes about
25 seconds and `orbits_independent.py` about three minutes.
`mutate_evidence.py` reports the exit status of each faulted run and
itself exits 0. `apply_corrections.py` takes the kept `subject` folder
and an output folder as its arguments, and `compare_blocks.py` the path
of `report.md` and this folder.
