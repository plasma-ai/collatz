---
name: theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L13499 as frozen on
  2026-11-29: the reviewer's report (verdict refutation-failed; its
  findings in sentences about the proof and about outside sources) with
  its four programs, and the separate grader's grade (pass; tier 1
  asserted as of 2026-11-29, as a theorem conditional on a published
  theorem read with its constant positive; three texts for the card,
  four required and six optional corrections, word for word; the
  statement field kept as read) with its programs; both by fresh-context
  sessions named by role and model; the record L13499's tier 1 cites.
tags: []
sources: []
created: 2026-11-29T12:39:37Z
updated: 2026-11-29T12:42:37Z
---

# theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/_index|..]]

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/check_corrections.py|check_corrections.py]]: ...

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/compare_copies.py|compare_copies.py]]: ...

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/grade|grade]]: Grade of the refutation-charge review of L13499, by a separately
started fresh-context grader (Claude Opus 5.5): assignment and contract
checks, a re-derivation of the weakest steps, reruns of the frozen
evidence and the reviewer's programs, checks by routes of its own,
rulings from two texts the reviewer did not have, three texts for the
card, four required and six optional corrections word for word, and a
ruling that the statement field stays as frozen. Grade pass; accepted
verdict refutation-failed; tier 1 asserted as of 2026-11-29, as a
theorem conditional on the published theorem read with its constant
positive, on the conditions it lists.

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/grader_checks.py|grader_checks.py]]: ...

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L13499 (finiteness of cycles
with few circuits), examined 2026-11-29 by a fresh-context reviewer
(Claude Opus 5.5), not the author. Attacks: the application of
Evertse's Theorem 2 clause by clause against the library's page, the
use of L328 against its statement field, the proof's bookkeeping on
blocks built from prescribed parity words, a scan of claim (i) at two
runs that is complete over first depth up to 26, and models in which
the conclusion fails, with the failing step named in each. Findings are
in sentences about the proof and about outside sources, none in claims
(i) and (ii). Verdict: refutation-failed.

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/review_blocks.py|review_blocks.py]]: ...

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/review_constants.py|review_constants.py]]: ...

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/review_cycles.py|review_cycles.py]]: ...

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/review_r2_sup.py|review_r2_sup.py]]: ...

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Claude Opus
  5.5), verdict **refutation-failed**, with findings F1 to F10.
- `review_blocks.py`, `review_r2_sup.py`, `review_cycles.py` and
  `review_constants.py`: the reviewer's four programs, as in the
  report's fenced blocks. Each uses the standard library only and runs
  on its own, with no arguments.
- `grade.md`: the grade (separately started fresh-context session,
  Claude Opus 5.5), grade **pass**, accepted verdict
  **refutation-failed**, tier 1 asserted as of 2026-11-29 on its five
  conditions.
- `grader_checks.py`: the grader's own checks, by routes that neither
  the author nor the reviewer used.
- `check_corrections.py`: the grader's check that each old text of its
  corrections occurs exactly once in the reviewed text and that the
  corrected program still compiles.
- `compare_copies.py`: the grader's helper, which compares copies of the
  reviewer's programs with the report's fenced blocks.

**Subject.** L13499 as frozen on 2026-11-29 at 11:40:30Z: the
`statement:` field and the Statement section of
`wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index.md`,
and the files `_proof.md`, `evidence/_index.md` and `evidence/main.py`
of the same claim folder. Two premises were given with it: the
library's page `library/evertse_1984_sums_of_s_units/theorem_2.md`,
whole, and the `statement:` field of
`wiki/theory/g1_tower/L328_rhin87_effective_measure/_index.md` with
that claim's row of `wiki/standing.md`. The reviewer read an extraction
of exactly these. It is kept, with the reviewer's assignment, the
grader's assignment and the two contract texts they were given, in the
claim's folder `evidence/assets/refutation_review/`. The two premise
texts are kept there under `subject/premises/` with `.txt` added to
their names, so that their links, which are written for the library and
for the root of this wiki, are not read as links of this folder; their
text is unchanged. The folder `grader_only/` keeps, in the same way, two
texts that the grader was given and the reviewer was not: the
`statement:` field and standing row of L13501, and the library's card
of Simons and de Weger.

**What the record establishes.** Claims (i) and (ii), and the
equivalence of the two forms of (ii), survived the review, as theorems
conditional on the published theorem: no counterexample, no invalid
inference and no unstated premise was found, by the reviewer or by the
grader's own re-derivation. The published theorem is applied
hypothesis by hypothesis as the library's page states it, and L328 is
used exactly as its statement field gives it. The findings are in
sentences about the proof and about outside sources:

- F1: the library's page did not say that the constant of the published
  theorem is positive, and the proof needs it. The grader showed that
  positivity is neither printed nor a consequence of the printed
  clauses: it is the reading under which the theorem's inequality says
  anything, and the grade makes it a condition of the tier.
- F2: the sentences on effectivity. The last sentence of the statement
  field says that the proof gives no value of `C(r, lam)`, which fails
  at `r = 1`, where the proof gives 0; and it calls the statement
  ineffective where it describes the proof. The Statement section
  identified `C(r, lam)` with the published constant and said that the
  published proof does not compute it, which goes beyond what the
  library records. The grader found the last assertion also in section
  6 of the proof page.
- F3: the "Reading" paragraph rests on two outside sources that the
  reviewer did not have. The grader, who did, found the form of the
  published ceiling right for one range of m, with a constant the
  sentence left undefined, and found L13501 quoted correctly but at
  tier 0.
- F4 and F5: a step left unstated (every orbit has the runs the proof
  numbers), and an incomplete list in section 9 of the proof page.
- F6: the evidence page described its coverage slightly inexactly, one
  of its checks cannot fail on its inputs, and the program skipped
  silently at its step limits; nothing was skipped in the runs.
- F7 to F10, for information: symbols used twice without error; both
  remarks on sharpness confirmed exactly; a scan of claim (i) at two
  runs, complete over first depth up to 26, with no sign of growth; and
  models in which the conclusion fails, each breaking a named step that
  holds for the map itself.

The grade gives three texts for the card (D1 to D3) and four
corrections (C1 to C4) on which it depends, six optional corrections
(O1 to O6), and one optional sentence for the statement field, which
its tier would not cover. The three texts are on the claim page, the
ten corrections are made, and the sentence for the field is not: the
statement field is as it was read. The claim page lists the corrections
under "Where the text differs from the reviewed text".

**What the tier is conditional on.** The claim is a theorem conditional
on Theorem 2 of Evertse (1984) as published, read with its constant
positive, which the print does not state. The library holds that
theorem at read status claims checked: its statement was compared with
the print, and its proof was not verified, by the library or by this
review. The proof also consumes L328. The row given to the reviewer and
the grader shows it at tier 1; the grade asks that the live row be read
again at filing, and it was, on 2026-11-29: tier 1, with no stale mark.
The tier does not cover the "Reading" paragraph's sentences on Simons
and de Weger and on L13501, or any text of the claim page outside the
reviewed extraction.

**Independence.** The reviewer and the grader each ran in a fresh
context and were given only their own assignment. The author requested
the review and built the extraction and both assignments. Each session
was shown, unasked, general working instructions for agents that carry
no mathematics and nothing about this claim, and each disclosed it. The
grader also discloses that one of its shell commands, which only read
files, broke a rule of conduct it had been given.

**Four assignment defects the grade names,** each ruled immaterial.

- The "Reading" paragraph states facts from L13501 and from Simons and
  de Weger. The assignment named both as context and supplied neither,
  so the reviewer could not check those sentences, and said so. The
  grader resolved it with the two texts it alone was given.
- The assignment gave the freeze time and named no revision. The
  reviewer read only the extraction, and the frozen evidence, rerun by
  both, prints the extraction's own check lines and counts.
- The extraction carries the whole Statement section, with its
  "Ineffective" and "Reading" paragraphs. The grade rules that this was
  right: they are sentences of the claim page that assert something.
- The last lines of the library's page say of this claim that its proof
  page checks each hypothesis against the statement. That describes the
  subject. Nothing in the report rests on it, and the reviewer's own
  audit found the gap of finding F1.

**Filing edits.** The report and the grade are filed as written, with
these mechanical edits:

- each has a page header added before its text: front matter, its own
  title line, and a separator;
- an empty line is inserted before a list where the page format needs
  one, in thirty-two places of the report and three of the
  grade. No word changes.

Neither text contained a machine-local path. The programs are copied
unchanged from the fenced blocks of the report and of the grade.

The kept extraction is unchanged apart from the names of the two
premise texts. One page is added to its folder, `subject/_index.md`,
which was not part of the text the reviewer read: the kept proof page
and evidence page link to the claim card by the relative paths they had
in the claim's folder, and that page is where those links arrive.

**Rerun.** From the repository root, each program of this folder runs
as `uv run --no-sync python <its path>` and exits 0 when its checks
hold. The reviewer's four programs and `grader_checks.py` take no
arguments; the longest takes a few seconds. `compare_copies.py` takes
the path of `report.md` and this folder. `check_corrections.py` takes
the path of `grade.md` and a folder that holds the reviewed text under
`subject/`. It checks the corrections against the text as it was read,
so it is run on the kept extraction, not on the current pages; there
the theorem's page carries `.txt` after its name, and the check of the
one correction to that page needs a copy under the name the grade gives.
