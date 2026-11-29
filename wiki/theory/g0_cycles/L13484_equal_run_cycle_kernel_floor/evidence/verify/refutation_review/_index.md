---
name: theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13484 as frozen on
  2026-11-29: the reviewer's report (verdict refutation-failed; seven
  findings, all on the evidence and on prose outside the statement
  field) with its two programs, and the separate grader's grade (pass;
  tier 1 asserted as of 2026-11-29 on its conditions; eight required
  corrections and one optional, word for word) with its programs; both
  by fresh-context sessions named by role and model; the record L13484's
  tier 1 cites.
tags: []
sources: []
created: 2026-11-29T08:20:00Z
updated: 2026-11-29T08:42:19Z
---

# theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/_index|..]]

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/extract_programs.py|extract_programs.py]]: ...

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/extracted_run/_index|extracted_run/]]: The grader's stand-in for the repository's helper module, kept in a
folder of its own so that it shadows nothing: beside a copy of the
reviewed evidence program it lets that program run outside the
repository, to compare its output with the frozen checkout's.

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13484, by a separately started
fresh-context grader (Claude Opus 5.5): assignment and contract checks, a
re-derivation of every step with rigidity by a third route, reruns of the
frozen evidence and the reviewer's programs, the grader's own checks,
rulings on the seven findings and one of its own, with eight required
corrections and one optional, word for word. Grade pass; accepted verdict
refutation-failed; tier 1 asserted as of 2026-11-29 on the conditions it
lists.

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/grader_checker_exit.py|grader_checker_exit.py]]: ...

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/grader_frozen_testbed.py|grader_frozen_testbed.py]]: ...

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/grader_short_denominators.py|grader_short_denominators.py]]: ...

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/l13484_census_rigidity.py|l13484_census_rigidity.py]]: ...

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/l13484_chain_independent.py|l13484_chain_independent.py]]: ...

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13484 (equal-run cycle kernel
floor), examined 2026-11-29 by a fresh-context reviewer (Claude Opus 5.5),
not the author. Attacks: the passage between the integers and the 2-adic
numbers, the size bound and valuation floor, no carry, rigidity with short
denominators, the pigeonhole lemma, and two independent programs. Seven
findings, all on the evidence and on prose outside the statement field.
Verdict: refutation-failed.

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Claude Opus
  5.5), verdict **refutation-failed**, with findings F1 to F7.
- `l13484_chain_independent.py` and `l13484_census_rigidity.py`: the
  reviewer's two programs, as in the report's fenced blocks.
- `grade.md`: the grade (separately started fresh-context session,
  Claude Opus 5.5), grade **pass**, accepted verdict
  **refutation-failed**, tier 1 asserted as of 2026-11-29 on its
  conditions C1 to C6, with one finding of its own (G1).
- `grader_frozen_testbed.py`, `grader_short_denominators.py` and
  `grader_checker_exit.py`: the grader's own checks, on the frozen
  evidence's own sampled words, on the words with a short reduced
  denominator, and on the exit status of the repository's helper.
- `extract_programs.py`: the grader's helper that copies the reviewer's
  programs out of the report.
- The folder `extracted_run/` holds the grader's stand-in for the
  repository's helper module, kept apart, as the grade requires, so that
  it cannot shadow the helper that `grader_checker_exit.py` imports.

**Subject.** L13484 as frozen on 2026-11-29 at 07:20:36Z: the
`statement:` field and the Statement section of
`wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_index.md`,
and the files `_proof.md`, `evidence/_index.md` and `evidence/main.py`
of the same claim folder. The reviewer read an extraction of exactly
these, which is kept, with the reviewer's assignment, the grader's
assignment and the two contract texts they were given, in the claim's
folder `evidence/assets/refutation_review/`.

**What the record establishes.** Claims (i) and (ii) and their proof
survived the review: every step was re-derived by the reviewer and
again by the grader, the rigidity step by three different arguments, and
no counterexample, no unproved step and no checklist failure was found
in the `statement:` field or the proof. The findings concern text
outside the `statement:` field:

- F1: on the integer cycles of the maps `3x+d`, the evidence's two
  checks of the claims' own inequalities hold by one term alone and
  cannot fail.
- F2: the "Size of the bound" passages dropped the hypothesis
  `2r < m / gcd(m, m1)`.
- F3 and F4: two inaccurate sentences on what the proof uses, and an
  overstatement of what the evidence checks.
- F5 to F7 and G1: four points on how the evidence describes its own
  checks and counts.

The grade gives eight required corrections (R1 to R8) and two optional
ones (O1 and O2), the first nine word for word. R1 to R8 and O1 are
made; the claim page lists them under "Where the text differs from the
reviewed text". O2, an optional change to the evidence program, is not
made: the grade says it is not needed once R5 is applied.

**Independence and the exposure ruling.** The reviewer and the grader
each ran in a fresh context and were given only their own assignment.
The author requested the review and built the extraction and both
assignments. Each session was shown, unasked, a general instruction
file for agents that carries no mathematics and nothing about this
claim. Both disclosed it, and the grader ruled the exposure immaterial
by the content test, for the reviewer and for itself.

**Assignment defects the grade names,** each ruled immaterial: the
assignment gave the freeze time and named no revision (D1); the
repository's helper module that the evidence program imports was not
listed among its inputs (D2); and the extraction carries the "Size of
the bound" paragraph, which the grade rules admissible (D3). Tracked
text carries no commit id, so the subject stays identified by its
paths, its freeze time and the kept extraction.

**One quotation in the grade.** The grade quotes the old text of its
correction R6 with other line breaks than the reviewed text has, and
without the word "of" that opens the reviewed line. The words it
replaces and the words it supplies are unambiguous; the correction was
made to those words, keeping the line's opening "of".

**Filing edits.** The report and the grade are filed as written, with
three mechanical edits:

- each has a page header added before its text: front matter, its own
  title line, and a separator;
- an empty line is added before the first item of a list wherever the
  wiki tool asks for one: at 15 places in the report and 17 in the
  grade;
- in the report, the ring names `Z[[Y]]` and `Z_2[[Y]]` of its attack
  log, item 2, are put in code spans, so that the wiki tool does not
  read them as links.

The programs are copied unchanged from the fenced blocks of the report
and of the grade; the block the grade heads `extracted_run/tools.py` is
filed under that name.

The kept extraction is unchanged. One page is added to its folder,
`subject/_index.md`, which was not part of the text the reviewer read:
the kept proof page and evidence page link to the claim card by the
relative paths they had in the claim's folder, and that page is where
those links arrive.

**Rerun.** From the repository root, each program of this folder runs
as `uv run --no-sync python <its path>` and exits 0 when its checks
hold. The reviewer's two take about 20 and 70 seconds.
