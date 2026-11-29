---
name: theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13483 as frozen on
  2026-11-29: the reviewer's report (verdict refutation-failed; six
  findings, all on the evidence's account of its coverage and on
  wording) with its three programs, and the separate grader's grade
  (pass; tier 1 asserted as of 2026-11-29 on its conditions; four
  required and four optional corrections, word for word) with its
  programs; both by fresh-context sessions named by role and model; the
  record L13483's tier 1 cites.
tags: []
sources: []
created: 2026-11-29T08:20:00Z
updated: 2026-11-29T08:42:19Z
---

# theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/_index|..]]

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/apply_corrections.py|apply_corrections.py]]: ...

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/aux_checks.py|aux_checks.py]]: ...

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/compare_outputs.py|compare_outputs.py]]: ...

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/extract.py|extract.py]]: ...

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/extraction_run/_index|extraction_run/]]: The grader's stand-in for the repository's helper module, kept in a
folder of its own so that it shadows nothing: beside a copy of the
reviewed evidence program it lets that program run outside the
repository, to compare its output with the frozen checkout's.

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13483, by a separately started
fresh-context grader (Claude Opus 5.5): assignment and contract checks, a
re-derivation of the proof, reruns of the frozen evidence and the
reviewer's programs, a third census, rulings on the six findings with four
required and four optional corrections word for word. Grade pass;
accepted verdict refutation-failed; tier 1 asserted as of 2026-11-29 on
the conditions it lists.

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/grader_census.py|grader_census.py]]: ...

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/indep_census.py|indep_census.py]]: ...

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/map_search.py|map_search.py]]: ...

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/per_k_words.py|per_k_words.py]]: ...

[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13483 (equal-run cycle occupancy
floor), examined 2026-11-29 by a fresh-context reviewer (Claude Opus 5.5),
not the author. Attacks: the cap on the forward walk, the boundary cases,
transport to the maps 3x+q, and two independent searches. Six findings,
all on the evidence's account of its coverage and on wording, none in the
statement field or the proof's steps. Verdict: refutation-failed.

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Claude Opus
  5.5), verdict **refutation-failed**, with findings F1 to F6.
- `indep_census.py`, `map_search.py` and `aux_checks.py`: the reviewer's
  three programs, as in the report's fenced blocks. The last two import
  the first, so the three stay in one folder.
- `grade.md`: the grade (separately started fresh-context session,
  Claude Opus 5.5), grade **pass**, accepted verdict
  **refutation-failed**, tier 1 asserted as of 2026-11-29 on its six
  conditions.
- `grader_census.py` and `per_k_words.py`: the grader's own census, by a
  third route, and its count of census words per run length.
- `extract.py`, `compare_outputs.py` and `apply_corrections.py`: the
  grader's helpers. They copy the reviewer's programs out of the report,
  compare reruns with the outputs the report prints, and apply the
  grade's corrections to copies of the reviewed text.
- The folder `extraction_run/` holds the grader's stand-in for the
  repository's helper module, kept apart so that it shadows nothing.

**Subject.** L13483 as frozen on 2026-11-29 at 07:20:36Z: the
`statement:` field and the Statement section of
`wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/_index.md`,
and the files `_proof.md`, `evidence/_index.md` and `evidence/main.py`
of the same claim folder. The reviewer read an extraction of exactly
these, which is kept, with the reviewer's assignment, the grader's
assignment and the two contract texts they were given, in the claim's
folder `evidence/assets/refutation_review/`.

**What the record establishes.** The statement and its proof survived
the review: no counterexample, no invalid inference, no unstated
hypothesis and no consumed premise was found, by the reviewer or by the
grader's own re-derivation. All six findings concern text outside the
`statement:` field:

- F1 and F2: on the evidence's census the check of the proof's count and
  the check of Lemma 2 meet no case in which they could fail.
- F3: the evidence's control has content for run lengths 2 and 3 only.
  The next j gap letters fix a circuit start modulo `2^(M + l)`, which
  the reviewer derives and both sessions check.
- F4 to F6: three points of wording.

The grade gives four required corrections (R1 to R4) and four optional
ones (O1 to O4), each word for word. All eight are made; the claim page
lists them under "Where the text differs from the reviewed text".

**Independence.** The reviewer and the grader each ran in a fresh
context and were given only their own assignment. The author requested
the review and built the extraction and both assignments. Each session
was shown, unasked, a general instruction file for agents that carries
no mathematics and nothing about this claim. The reviewer disclosed it,
and the grader ruled the exposure immaterial by the content test.

**An assignment defect the grade names.** The assignment gave the
freeze time and named no revision. The grader ruled the gap immaterial:
the verdict rests on the extraction, and the extracted evidence program
prints what the frozen checkout's prints. Tracked text carries no
commit id, so the subject stays identified by its paths, its freeze
time and the kept extraction.

**Filing edits.** The report and the grade are filed as written, with
two mechanical edits:

- each has a page header added before its text: front matter, its own
  title line, and a separator;
- in the report, the eight machine-local paths of its "Command used"
  lines are replaced by `<the frozen checkout>` and
  `<the reviewer's scratch folder>`.

The programs are copied unchanged from the fenced blocks of the report
and of the grade.

The kept extraction is unchanged. One page is added to its folder,
`subject/_index.md`, which was not part of the text the reviewer read:
the kept proof page and evidence page link to the claim card by the
relative paths they had in the claim's folder, and that page is where
those links arrive.

**Rerun.** From the repository root, each program of this folder runs
as `uv run --no-sync python <its path>` and exits 0 when its checks
hold. The reviewer's three take a few seconds each, the last about 25
seconds.
