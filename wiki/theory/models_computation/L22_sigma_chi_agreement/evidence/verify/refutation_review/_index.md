---
name: theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L22 as of 2026-09-18T14:25:53Z:
  the reviewer's report (verdict refutation-failed; four findings, none a
  counterexample or an unproved load-bearing step) with three runnable legs
  and nine planted controls, and the separate grader's grade (PASS; the
  tier-1 acceptance, conditioned on L20 and L21 standing at tier 1 at
  filing) with the grader's own third-route audit, both by fresh-context
  sessions identified by role and model; the record that warranted L22's
  tier 1 for the statement as it stood before 2026-10-07.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-10-07T20:41:57Z
---

# theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/_index|..]]

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/audit30.log|audit30.log]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/author_full.log|author_full.log]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/author_quick.log|author_quick.log]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/grade|grade]]: Grade of the L22 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence checks,
reruns of the author evidence, the reviewer's legs and planted controls, and
the grader's own third-route residue DFS confirming every asserted integer;
grade PASS, tier 1 for L22 on 2026-09-18 under two filing conditions (L20
and L21 at tier 1 with no stale mark at filing; the card reconciled to the
report's rulings), two repairs recommended, no tier 2.

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/grader_audit.log|grader_audit.log]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/grader_audit.py|grader_audit.py]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/indep_audit.py|indep_audit.py]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/indep_scan.log|indep_scan.log]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/indep_scan.py|indep_scan.py]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants/_index|mutants/]]: The nine planted controls of the L22 review as unified diffs against the
frozen evidence main.py as of 2026-09-18: the audit at the literal least
member, a wrong rho recurrence, a non-strict survival test, an off-by-one
total, a flipped parity bit, a scan from n = 1, an audit stopping at level
29, level 29 dropped silently, and the audited member one period below
n_min -- seven caught (exit 1), two uncaught (exit 0), the uncaught ones
mathematical no-ops.

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutations.log|mutations.log]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutations.py|mutations.py]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L22 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): eight attacks, three runnable
exact-integer legs (a class audit over parity words with every class
confirmed on its integer orbit, an own-code sigma/chi scan to 2^24, the
class-to-integer transfer on every n <= 2^22) and nine planted controls;
verdict refutation-failed, four findings, none a counterexample or an
unproved load-bearing step; L20 and L21 the premises, tier 1 on 2026-09-18.

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/step4_completeness.log|step4_completeness.log]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/step4_completeness.py|step4_completeness.py]]: ...

***

**Subject.** L22 as of 2026-09-18T14:25:53Z, read from a frozen extraction
of these paths: the `statement:` field of
`wiki/theory/models_computation/L22_sigma_chi_agreement/_index.md` with
the card's Conventions and Scope paragraphs (`statement.md`; the card itself
was not opened); `_proof.md`; `evidence/_index.md`; `evidence/main.py`; the
`statement:` fields of
`wiki/theory/models_computation/L20_dk_exactly_regular/_index.md` and
`wiki/theory/models_computation/L21_fixed_level_obstruction/_index.md`,
the two declared premises (`premises/L20_statement.md`,
`premises/L21_statement.md`); and the L20 and L21 rows of
`wiki/standing.md` as of 2026-09-18T14:25:53Z (`standing_rows.md`); with,
as required input, `tools/` at the same revision (`__init__.py`,
`core/__init__.py`, `core/harness.py`, `core/orbits.py`, `core/maps.py`, the
definitions the evidence imports) and `docs/verification.md` and the Tiers
section of `docs/anatomy.md` as the contract. The grader diffed the
extraction against the worktree of the repository as it stood on
2026-09-18T14:25:53Z: `_proof.md`, `evidence/_index.md` and
`evidence/main.py` byte-identical; the L20 and L21 statement fields identical
to those cards' fields line for line; the standing rows matching
`wiki/standing.md`; `statement.md` exactly the card's `statement:` field
plus its Conventions and Scope paragraphs, the card's Standing, Roadmap and
tier text not in it. The extraction is not retained, the subject being the
named paths as they stood on 2026-09-18T14:25:53Z (no copy of that date is
retained); neither the report nor the grade records a preparer note or a
redaction inside a copied repository file (L22 had no `evidence/verify/`
folder as of 2026-09-18T14:25:53Z, so `evidence/_index.md` traveled
whole).

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) returned **refutation-failed** after eight attacks. It restated
the theorem with its quantifier n >= 2, chi(n) <= 30, the four asserted facts
(the 1,166,059 classes over the 19 levels; the descent inequality at the
least member exceeding 1 with monotone propagation; n = 1 the unique tight
point; the hard boundary at 30 with the conjecture parenthetical) and the
conventions sigma(1) undefined, chi(1) = 2; re-derived by hand sigma >= chi
from the affine identity with rho >= 0 and the parity argument for strictness
(attack 1) and the class-to-integer transfer with completeness and uniqueness
of the audited class (attack 2); ran the author evidence verbatim (quick 10
checks, full 12 checks, exit 0; attack 4); and rebuilt the claim by a route
sharing no primitive with the page (attack 3, `indep_audit.py`): enumeration
over parity words rather than residues, each word's residue built by suffix
recursion through the inverse map with 3^{-1} mod 2^k, rho by its closed
form, and every one of the 1,166,059 classes confirmed by iterating T at its
audited member n_min (the realized word, strict ascents before level j, the
descent at j and the affine identity exact) plus 5,900 further members
n_min + m 2^j up to m = 2^40 + 1; the total, the 19 Beatty levels (30
dipless, 31 a Beatty level), the per-level counts against the reviewer's own
word DP, every per-level minimum and the unique tight point (level 2, residue
1, n = 1) reproduced exactly. An own-code scan (attack 5, `indep_scan.py`)
over 1 < n <= 2^24 found zero n with chi(n) <= 30 and sigma(n) != chi(n), no
step-cap hits at a cap of 5000, and maximum chi 287 at n = 13,421,671 (183
below 2^20); the transfer step was checked on integers (attack 2,
`step4_completeness.py`, n <= 2^22): every n with chi(n) <= 30 lands in an
enumerated class at level chi(n), never below its n_min, and all 55,800
classes with n_min <= 2^22 are realized. The consequence parenthetical was
pressed separately (attack 6): the cycle half proved (a positive cycle not
through 1 has an odd step, so rho_L > 0 forces 2^L > 3^A and chi(m) is finite
while sigma(m) is undefined), the convergence half ruled imprecise (Finding
3). Nine planted controls on the author harness (attack 7, `mutations.py`):
M1, M2, M4, M5, M6, M8 and M9 fail as required, each with its named failing
check; M3 (survival test `>=`) and M7 (audit to 29) pass for the stated
mathematical reasons. Edge cases and conventions were checked (attack 8).
Four findings, none a counterexample, an unproved load-bearing step or a
checklist failure that survives: the proof cites L20's proof page for the
affine identity with rho >= 0 and the descent inequality and "the Terras
bijection" for Step 4, facts neither premise's statement field states, all
elementary and re-derived, the theorem needing only that parity words are
constant on classes (F1, minor); `check_scan` in `evidence/main.py` counts a
double step-cap exhaustion as agreement, harmless in range but not failing
loudly (F2, minor); the statement's "would not imply convergence" is a flat
non-implication that cannot be proved without a divergent-orbit model, the
companion cycle clause being correct under the card's convention (F3, note);
and the proof's "runs 2 at j = 1, 4 at j = 2, up to 24,159,191,040 at j = 29"
is true at its endpoints while the per-level minima are not monotone in j
(F4, note). The grader (separately spawned fresh-context session, Claude
Fable 5.1; `grade.md`) found every contract part present and independence
established, re-derived both load-bearing steps, reran the author evidence
from the frozen bytes (10 and 12 checks, exit 0), the reviewer's legs
(`indep_audit.py 30`, `step4_completeness.py`, `indep_scan.py 16777216`, each
exit 0 with the report's values) and the planted controls (all nine as
reported), confirmed the findings (F1 from the premise statement fields, F2
from `tools/core/orbits.py`, F3 by the attack 6 argument, F4 from its own
table), and ran a third route of its own (`grader_audit.py 30`): a residue
DFS carrying x = T^j(r) along the tree by the even-shift lift
T^j(r + 2^j) = T^j(r) + 3^a, with no rho recurrence, closed form or inverse
map, every first-dip class confirmed by iterating T from scratch at n_min and
the margin recovered as 2^j (n_min - T^j(n_min)); result 1,166,059 classes
over exactly the 19 levels, per-level minima identical to the reviewer's
table and the statement's anchors, zero violations, the literal least member
failing exactly once at level 2, residue 1, and 13,937,332 survivors at
depths 0..29, the evidence docstring's "13.9-million-node" figure; graded the
report **PASS**: the verdict refutation-failed is warranted. The grade asserts
**tier 1 for L22 as of 2026-09-18T14:25:53Z** under two filing conditions,
neither concerning the truth of the statement (L20 and L21 at tier at least 1
with no stale mark at filing; the card reconciled to this report's rulings
including Finding 3), names the files to retain, and recommends two repairs
(F1, F2) that are not conditions on the tier; no tier 2, no Lean declaration
existing for L22.

**Rulings on the findings.** F1: the proof leans on L20's proof page for
elementary facts (the affine identity with rho >= 0, the descent inequality)
and on "the Terras bijection", which neither premise's statement field
states; confirmed by the grader from the L20 and L21 statement fields; the
facts are re-derived in the report (attacks 1 and 2, section (c)) and in the
grade, so not load-bearing; the recommended edit (cite L21's statement
clauses, prefix data and (iii), and prove rho >= 0 in one line on the proof
page) is not a condition. F2: `check_scan` treats a double step-cap
exhaustion as agreement (both shared functions return `None` at
`max_steps=1000`, and `None != None` is false); confirmed by the grader from
`tools/core/orbits.py`; the maximum chi below 2^20 is 183, so the reported
coverage is real and the theorem does not rest on the leg; the recommended
edit (`chi is not None and chi == sigma`) is not a condition. F3: the
statement's "would not imply convergence" is a flat non-implication that
cannot be proved without a divergent-orbit model; the defensible wording is
"is not known to imply convergence" or "does not by itself exclude divergent
orbits"; the companion "would imply no nontrivial positive cycles" is correct
under the card's convention (attack 6, whose argument the grader checked);
the grade reads the parenthetical as a wording note about the open
conjecture, outside the theorem; no condition. F4: the proof's per-level
minima sentence is true at its endpoints while the minima are not monotone
(level 13 below 12, 21 below 20, 24 below 23, 27 below 26), confirmed by the
grader's table; a reading note, no condition. Verifier quotations, the
grader's own check: the card's Standing paragraph as of 2026-09-18T14:25:53Z
recounted an earlier fresh-context review of which no report, grade or record
was retained, said it warranted no tier, and described it as finding both
parentheticals correct as stated; the grader's content test found the
report's Finding 3 disagreeing with that recounted ruling and nothing in the
report traceable to the excluded text; reconciled at this filing to cite this
record and this report's rulings (the grade's second condition).

**Independence.** Fresh context on both sides: the reviewer was given only the
assignment, the extraction, the two law pages and the five `tools/` files the
evidence imports; had no part in authoring L20, L21 or L22 and had built on
none of them before the assignment; received no messages, delegated nothing,
ran no tree search (the only `git` reads were `cat-file -e` and `show` of the
three L22 paths and the diff of `tools/`), and wrote nothing under the worktree
or the main checkout (the author's `main.py` was mutated only in scratch
copies). The grader was spawned separately with only its assignment; it also
read the card's Standing paragraph as of 2026-09-18T14:25:53Z and
`tools/core/orbits.py` (the grader is not blind), the reviewer's scripts and
mutated copies, and wrote the grade and its audit script (`grader_audit.py`).
The preparer's removals from the reviewer's subject are the card body beyond
the statement field and its Conventions and Scope paragraphs (Significance,
Area frame, How to verify, Standing, Roadmap, Next and Research), the
front-matter status and tier (removed from the extraction's statement header
line, which kept only the `depends_on` entry) and the card's own row from the
standing rows supplied (the two premise rows unchanged); nothing was redacted
inside a copied repository file. Exposure: none disclosed, none found by the
grader's content test (every number in the report is recomputed by the
reviewer's retained code, which the grader reran; Finding 3 runs against the
excluded Standing text rather than following it). No materiality ruling was
needed.

**Dependency rows.** `depends_on: [L20, L21]`. As read: the report read
`standing_rows.md` as of 2026-09-18T14:25:53Z, where L20 and L21 are both
`proved`, tier 1, with no `standing: stale` mark; the grader read the live
ledger at the same revision and at the later tip of 2026-09-18T19:46:23Z,
both reading the same, with no change to either card folder between the two
revisions. As live at this filing: `wiki/standing.md` as of
2026-09-18T20:53:20Z, the tip this filing builds on, reads
`| L20 | dk exactly regular | models_computation | proved | 1 |  |` and
`| L21 | fixed level obstruction | models_computation | proved | 1 |  |`, so
the grade's first condition is met and the premise-falls rule is not engaged.
Order: L20's acceptance is on its record of 2026-09-18T09:03:29Z and L21's on
its record of 2026-09-18T12:20:51Z, both accepted before this record's
subject date 2026-09-18T14:25:53Z; cited claims before the citing claim.
Classification: the proof takes from L20's proof page the affine identity
with rho >= 0 and the descent inequality n d_p > rho_p (steps 0-2) and the
Terras bijection for Step 4, and from L21 the Beatty dip levels (ii) and the
n = 1 datum (iii); the report re-derived every one of these (attacks 1 and 2,
section (c)) and notes that neither premise's statement field asserts rho >=
0 or the words-to-classes bijection (Finding 1), the theorem needing only
that parity words are constant on classes; under either classification part
(e) is met. No undeclared ledger row is consumed. This filing sets L22's row
to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L22
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no tier
of its own, and this filing supplies none. The grade was written on L20's and
L21's tier-1 standing and conditions on it: should either later fall to tier
0 for want of a retained record rather than by refutation, the acceptance
stays in force and the card discloses the premise's live standing, under the
standing rules; should either be refuted or its proof fail, the grade's (e)
reading no longer holds and L22 becomes stale under the standing rules until
re-verified as a whole. On 2026-10-07 the statement field was corrected
(Finding 3), which made a new frozen subject this record does not cover; L22's
tier 1 now cites the second review's governing grade,
`refutation_review_2/grade_2.md`.

**Reviewed bytes.** The acceptance covers the `statement:` field, the
Conventions and Scope paragraphs, `_proof.md`, `evidence/_index.md` and
`evidence/main.py` of L22 exactly as they stood on 2026-09-18T14:25:53Z: the
L22 folder was byte-identical to its text of that date when this filing
began, and this filing changes no reviewed byte. It changes the card's
`tier:` line, `updated:` stamp and body, adds the `verify/` pages (whose
link rows, and the `verify/` row and new `updated:` stamp of
`evidence/_index.md`, the wiki tool writes) and adds this folder.
The repairs the review recommends (F1's citation of L21's statement clauses
and one-line proof of rho >= 0 on the proof page; F2's
`chi is not None and chi == sigma` in `check_scan`; F3's "is not known to
imply convergence" in the statement field; F4's per-level-minima sentence on
the proof page) are not made; each is an edit to a reviewed byte, and when
one is made the card's standing line must say that the current text differs
from the reviewed text and by exactly what.

**Legs.** `indep_audit.py [JMAX]` is the reviewer's independent class audit
(word DFS, inverse-map residues, closed-form rho, every class confirmed on
its integer orbit, the word DP, the Beatty list, the tight-point scan);
`indep_scan.py [NMAX]` the reviewer's own sigma/chi scan with its own
arithmetic; `step4_completeness.py [NMAX]` the class-to-integer transfer
checked on every 1 < n <= NMAX against the reviewer's class set (it imports
the two scripts beside it); `mutations.py` the planted controls;
`grader_audit.py [JMAX]` the grader's third route. None of the reviewer's
three mathematical legs or the grader's imports the repository; the author
evidence and `mutations.py` need an interpreter that imports the repository's
`tools` (the repository's `.venv`), the repository root supplied on
`PYTHONPATH` for the author evidence and found from the script's own location
by `mutations.py`. From the repository root:

```sh
E=wiki/theory/models_computation/L22_sigma_chi_agreement/evidence
W=$E/verify/refutation_review
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $E/main.py --quick
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $E/main.py
python3 $W/indep_audit.py 30
python3 $W/indep_scan.py 16777216
PYTHONDONTWRITEBYTECODE=1 python3 $W/step4_completeness.py
python3 $W/grader_audit.py 30
PYTHONDONTWRITEBYTECODE=1 python3 $W/mutations.py
```

The author evidence ends `ALL CHECKS PASS (10 checks)` in quick mode and
`ALL CHECKS PASS (12 checks)` in full mode, exit 0; `indep_audit.py 30` ends
`INDEPENDENT AUDIT PASS`, `indep_scan.py 16777216` `INDEPENDENT SCAN PASS`,
`step4_completeness.py` `STEP4 COMPLETENESS PASS` and `grader_audit.py 30`
`GRADER AUDIT PASS`, each exit 0; `mutations.py` prints one block per control
with its exit code and failing checks and ends `MUTATION SUITE AS EXPECTED`,
exiting 0 whatever the controls do (it reports, it does not gate). At this
filing all ran from the repository root: the author evidence and
`mutations.py` with the repository's `.venv` (Python 3.12), the reviewer's
legs and the grader's audit with Python 3.13, every exit 0;
`indep_audit.py 30` reproduced `audit30.log` line for line apart from the
elapsed time. Wall times on a loaded machine: author full 21 s (5.5 s of
processor time), `indep_audit.py 30` 23 s, `indep_scan.py 16777216` 19 s,
`step4_completeness.py` 36 s, `grader_audit.py 30` 51 s. The outputs recorded
at this filing are filed beside the legs as `author_quick.log`,
`author_full.log`, `indep_scan.log`, `step4_completeness.log`,
`grader_audit.log` and `mutations.log`, each ending in an `EXIT=` line;
`audit30.log` is the reviewer's own recorded output of `indep_audit.py 30`,
filed as received. Every value the report and the grade quote (1,166,059; the
19 levels; the per-level minima; 5,900 further members; 55,800 realized
classes; maximum chi 287 at n = 13,421,671 and 183 below 2^20; 13,937,332
survivors) appears in these outputs.

**Planted controls.** The nine controls of attack 7 are filed as unified
diffs on
[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/mutants/_index|the
mutants/ page]] with the reconstruction line (a copy of the committed
`main.py` into an empty folder, `patch -p1`, then
`PYTHONPATH=<repository root> python3 main.py`, with `--quick` for the six
quick-mode controls); `mutations.py` regenerates the mutated copies from its
own mutation list in a temporary folder and prints each verdict, recorded in
`mutations.log`. At this filing every control, run by the script from the
frozen `main.py`, gave the outcome the report states: M1 caught (2 of 10
checks), M2 (4 of 10), M4 (1 of 12), M5 (4 of 10, the DP-count identity
passing), M6 (1 of 10), M8 (4 of 12) and M9 (4 of 10), all exit 1; M3 and M7
uncaught (exit 0) for the reasons the report gives (3^a = 2^j has no solution
for j >= 1; level 30 is dipless, so the audit to 29 covers the same classes
and the total-at-30 check is skipped for jmax < 30).

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as of 2026-09-18T14:25:53Z
under the full report contract: restatement, a checklist with every mode and
pattern (the Collatz-specific 2-adic item included) given a verdict, three
re-derived weakest steps (rho >= 0 with the affine identity; strictness in
Step 1; the class-to-integer transfer), the strongest attack (the class
machinery bypassed and the theorem tested on the integer orbits at every
audited point), the dependency reading, and eight attacks with runnable legs
and planted controls. The grade's PASS is the tier-1 acceptance of the whole
statement. Its finite checks stop where the report's Limitations say: the
class audit runs to level 30, which is the statement's bound, and the scans
to 2^24 and 2^22 are corroboration, the theorem's coverage of the infinite
set resting on the class audit and the monotonicity argument; L20's proof
page, cited by the proof, was outside the extraction, and its cited facts
were re-derived rather than checked for citation fidelity. Timing figures are
one machine's. It asserts no tier 2.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report's Subject
block, the review worktree is named neutrally ("the read-only worktree of
that revision"), the extraction folder is described ("a frozen extraction
folder in scratch, not filed") with its seven files instead of located, the
code-location item names this folder in place of the reviewer's scratch
location and describes `mutations.py` in its filed form, and the last item of
the Independence section says the reviewer's output is filed in this folder
in place of naming its scratch location. Inside the grade, the Report graded
line names `report.md` in this folder, the Subject line names the worktree
neutrally, the third-route line names `grader_audit.py` in this folder, and
the fourth filing note names this folder in place of the reviewer's work
folder and the grader's own folder. No mathematical sentence, count, finding,
verdict or condition changed. In `mutations.py` the two machine-local lines
(the extraction's `main.py` and the review worktree put on `PYTHONPATH`) are
replaced by the frozen `main.py` (at filing fetched from the history as its
text of 2026-09-18T14:25:53Z; since 2026-10-02 read from the committed
`evidence/main.py`, byte-identical to that text) and the repository root
found from the file's own location, and the work folder
is a fresh temporary directory in place of a `mutants/` folder beside the
script (which now holds the filed diffs), with a docstring paragraph saying
so; the mutation list and the run-and-report logic are unchanged.
`grader_audit.py` is the grader's script, filed under this name from its own
folder, unchanged; the three reviewer legs and `audit30.log` are filed
unchanged. The nine unified diffs under `mutants/` are the mutated copies'
differences from the frozen `main.py`, each a one-line change checked at this
filing to apply to `<path>` as it stood on 2026-09-18T14:25:53Z and to match
the script's mutation list; in `mutations.log` the temporary work folder is
written `<work folder>`. Not retained: the extraction folder and the mutated
copies. Reviewer and grader are identified by role and model only.
