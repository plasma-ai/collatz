---
name: theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13494 as frozen on 2026-11-29, by
  separate fresh-context reviewer and grader sessions: reviewer's report
  (verdict refutation-failed; presentation/coverage notes only; section 7
  fallback ruled apart) with two programs, and grader's grade (pass; tier 1
  asserted as of 2026-11-29 conditional on L13493 and its published theorem;
  ten verbatim corrections, one a condition; fallback outside tier) with its
  programs. Record cited by L13494's tier 1.
tags: []
sources: []
created: 2026-11-29T13:17:13Z
updated: 2026-12-09T05:59:14Z
---

# theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review

[[theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/_index|..]]

[[theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/corrections_check.py|corrections_check.py]]: ...

[[theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/exact_inequalities.py|exact_inequalities.py]]: ...

[[theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13494 by a separately started
fresh-context grader: assignment/contract checks, re-derivation of proof and
section 7 fallback using the library definitions page, reruns of frozen
evidence and reviewer's programs, third-route checks, and ten verbatim
corrections (one a grade condition). Grade pass; accepted verdict
refutation-failed; tier 1 asserted as of 2026-11-29 conditional on L13493
and its published theorem (excluding the fallback).

[[theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/grader_checks.py|grader_checks.py]]: ...

[[theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/pd_structure.py|pd_structure.py]]: ...

[[theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13494 (depth vs height rate at
present-dominated times), examined 2026-11-29 by a fresh-context non-author
reviewer. Attacks: L13493 window check with intervening runs, forward orbit
scan with proved stopping rule, exact rational inequality checks, abstract
sequence model, and item-by-item check of section 7's fallback. Findings are
presentation/coverage notes only. Verdict: refutation-failed (fallback
survives).

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Claude Opus
  5.5), verdict **refutation-failed**, with findings F1 to F10 and a
  separate ruling on section 7 of the proof page.
- `pd_structure.py` and `exact_inequalities.py`: the reviewer's two
  programs, as in the report's fenced blocks. Each uses the standard
  library only and runs on its own, with no arguments.
- `grade.md`: the grade (separately started fresh-context session,
  Claude Opus 5.5), grade **pass**, accepted verdict
  **refutation-failed**, tier 1 asserted as of 2026-11-29 on its five
  conditions.
- `grader_checks.py`: the grader's own checks, by a route that neither
  the author nor the reviewer used.
- `corrections_check.py`: the grader's check that each old text of its
  corrections occurs exactly once in the reviewed text.

**Subject.** L13494 as frozen on 2026-11-29 at 12:30:33Z: the
`statement:` field and the Statement section of
`wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_index.md`, and the
files `_proof.md`, `evidence/_index.md` and `evidence/main.py` of the
same claim folder. Given with it:

- the premise: the `statement:` field of
  `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_index.md`
  with that claim's row of `wiki/standing.md`;
- for section 7 of the proof page only: the library's page
  `library/evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_20_1.md`,
  whole, and the page
  `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_proof.md`,
  whose notation and sections that fallback reuses.

The reviewer read an extraction of exactly these. It is kept, with the
reviewer's assignment, the grader's assignment and the two contract
texts they were given, in the claim's folder
`evidence/assets/refutation_review/`. The premise, the library page and
the proof page are kept there under `subject/premises/` and
`subject/context/` with `.txt` after their names, so that their links
are not read as links of this folder; their text is unchanged. The
folder `grader_only/` keeps, in the same way, the library's page of
definitions for the 2002 theorem, which the grader was given and the
reviewer was not.

**What the record establishes.** The claim survived the review, as a
theorem conditional on L13493: no counterexample, no invalid inference
and no unstated premise was found, by the reviewer or by the grader's
own re-derivation. The windows the proof builds are admissible in
exactly the sense of L13493's statement field, their hops increase in
the sense it requires, and its bound is applied in a sound order. The
findings are presentation and coverage notes:

- F5: the Statement section did not carry the statement field's last
  sentence, that the proof uses L13493 and through it the published
  theorem. The grade makes its correction a condition of the tier.
- F3, an observation: under the hypothesis to be refuted every number
  of hops the proof uses exceeds `e^(10^7)`, so the evidence's checks
  for up to 2000 hops test the algebra of the inequalities, not the
  parameters the argument uses. The evidence page now says so.
- F6, on the fallback of section 7: the library's definitions page was
  not in the reviewer's read set; the section cited the journal paper
  where the library read the author preprint; and it did not restate
  its choice of k. The grader, with the definitions page, found the
  section's use of the norms exact.
- F7: two imprecisions in section 9, which the proof does not use.
- Two additions by the grader, both in the evidence: a coverage
  sentence that overstated by one trivial case per orbit, and a false
  reason in a docstring for a check that is right for another reason.
- F1, F2, F4, F8 to F10, for information: the use of L13493 clause by
  clause; the facts on present-dominated times on real orbits; every
  numerical inequality in exact arithmetic; the controls; and an
  abstract sequence that satisfies everything the proof derives, which
  only L13493 excludes.

The grade gives ten corrections (C1 to C10), each word for word, all
outside the `statement:` field. It depends on C1. All ten are made; the
claim page lists them under "Where the text differs from the reviewed
text".

**What the tier is conditional on, and what it does not cover.** The
claim is a theorem conditional on L13493, which stands at tier 1 as a
theorem conditional on Theorem 3.1 of Evertse and Ferretti (2013) as
published, whose proof the library has not verified. The tier warrants
the implication, not the published theorem. The grade asks that
L13493's live standing row and statement field be read again at filing.
They were, on 2026-11-29: tier 1, no stale mark, the field as supplied.
The tier does not cover section 7 of the proof page. The reviewer and
the grader ruled on that fallback apart from the claim: it survives,
conditional on Theorem 20.1 of Evertse and Schlickewei (2002) as the
library read it in the author preprint, and it stays author-recorded
text. The tier also does not cover the controls of section 8, section 9
or the evidence.

**Independence.** The reviewer and the grader each ran in a fresh
context and were given only their own assignment. The author requested
the review and built the extraction and both assignments. Each session
was shown, unasked, general working instructions for agents that carry
no mathematics and nothing about this claim, and each disclosed it.

**Three assignment defects the grade names,** each ruled immaterial.

- The assignment gave the freeze time and named no revision. The
  reviewer read only the extraction, and the frozen evidence, rerun by
  both, prints the extraction's own check labels and counts.
- The library's definitions page for the 2002 theorem was not given to
  the reviewer. It touches section 7 only; the grader had it and ruled
  on it.
- The library page and L13493's proof page go beyond the bare cut of a
  subject. They are the context needed to judge section 7, and they
  carry no ruling on this claim.

**Filing edits.** The report and the grade are filed as written, with
these mechanical edits:

- each has a page header added before its text: front matter, its own
  title line, and a separator;
- an empty line is inserted before a list where the page format needs
  one, in four places of the report and none of the
  grade. No word changes.

Neither text contained a machine-local path. The programs are copied
unchanged from the fenced blocks of the report and of the grade.

The kept extraction is unchanged apart from the names of the premise
and context texts. Two pages are added beside it, neither of them part
of the text the reviewer read. The kept proof page and evidence page
link to the claim card by the relative paths they had in the claim's
folder, and `subject/_index.md` is where those links arrive. The kept
proof page also links, in its section 7, to the proof page of L13493 by
such a path; that link arrives at
`L13493_increasing_hop_window_count/_proof.md` in the same assets
folder, a short page that points to the kept copy and to the current
page.

**Rerun.** From the repository root, each program of this folder runs
as `uv run --no-sync python <its path>` and exits 0 when its checks
hold. The reviewer's two programs and `grader_checks.py` take no
arguments; the slowest takes well under a minute.
`corrections_check.py` takes the path of `grade.md` and the kept folder
`evidence/assets/refutation_review/subject`. It checks the corrections
against the text as it was read, not against the current pages.
