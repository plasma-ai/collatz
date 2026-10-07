---
name: theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L26 as of 2026-09-18: the
  reviewer's report (verdict refutation-failed; five findings, none
  load-bearing, the first that (C1)+(C2) are jointly unsatisfiable) with
  its leg and seven planted controls filed as diffs, and the separate
  grader's grade (PASS; tier 1 in force only while L24 and L25 stand at
  tier at least 1 with no stale mark; tier 2 declined) with its checks;
  both by fresh-context sessions named by role and model; it warrants
  the statement as it stood on 2026-09-18 and no tier for the statement
  repaired on 2026-10-07.
tags: []
sources: []
created: 2026-09-18T13:40:00Z
updated: 2026-10-07T22:04:05Z
---

# theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/_index|..]]

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review/grade|grade]]: Grade of the L26 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence
checks, hand re-derivation of the descent step, the two-way threshold
and Finding 1, reruns of the author evidence, the reviewer's leg and the
planted controls, and the grader's own exact-arithmetic checks; grade
PASS; tier 1 asserted as of 2026-09-18, in force only while L24 and L25
stand at tier at least 1 with no stale mark; tier 2 declined.

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review/grader_checks.py|grader_checks.py]]: ...

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review/independent_checks.py|independent_checks.py]]: ...

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review/planted/_index|planted/]]: The seven planted controls of the L26 review (report attack A15), each
a one-line edit of the frozen evidence/main.py as of 2026-09-18 filed
as a unified diff: the (B2) offset exponent off by one, the (B1)
boundary moved, the +1 dropped from the stall-guard leg and from the
checker's N** guard, floor for ceil in N_c, the (C3) endpoint check
removed, and the coefficient sign flipped; five exit 1, the boundary
mutation hangs, and the checker-guard mutation passes, the witness for
Finding 3.

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review/planted_controls.sh|planted_controls.sh]]: ...

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L26 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): seventeen attacks including
re-derivation of (B1)/(B2), the (C2) reading, the two-way (C4)
threshold, the discretized descent with its stall guard and the L24 and
L25 instantiations, a search for a real certificate (none exists:
(C1)+(C2) are jointly unsatisfiable), the evidence rerun and seven
planted controls; five findings, none load-bearing; verdict
refutation-failed.

***

**Subject.** L26 as of 2026-09-18, read by the reviewer from a
frozen extraction of these paths, so that the card file was not opened: the
`statement:` field of
`wiki/theory/spine_potential/L26_schema_v1_reduction/_index.md` (status
proved, tier 0, `depends_on: [L24, L25]`; the card has no Conventions or
Scope paragraph, the statement field carrying its own `[map: Syr -> C]`
convention), `_proof.md`, `evidence/_index.md` and `evidence/main.py`; the
`statement:` fields of the premises
`wiki/theory/spine_potential/L24_windowed_descent_schema/_index.md` and
`wiki/theory/spine_potential/L25_reaching_one_equivalence/_index.md`; the
L24, L25 and L26 rows of `wiki/standing.md` at that revision;
`docs/verification.md` in full and the Tiers section of `docs/anatomy.md`,
read in a read-only worktree of the revision. `tools/` was allowed and not
read: `evidence/main.py` imports only `sys` and `fractions.Fraction`.
Excluded from the read set and not opened: this card's body (Significance,
the emptiness disclosure, the stall-guard paragraph, How to verify,
Standing, Kernel surface, Area frame, Roadmap, Research) and its
front-matter tier beyond the one-line header of `statement.md`, every other
card including
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]] (whose
statement the reviewer did not have), every research page, every
`evidence/verify/` folder (this card had none), every review and grade,
the live ledger and every Lean file; no tree search was run. The grader
read the same subject from a read-only worktree of the repository as it
stood on 2026-09-18, the card body included, together with the live ledger
(`wiki/lemmas.md`, `wiki/standing.md`, the L24 and L25 cards), the
report and the reviewer's code, and confirmed the extraction is the frozen
subject: `_proof.md`, `evidence/_index.md` and `evidence/main.py`
byte-identical to the worktree files, the extracted statement field equal to
the card's `statement:` field, the premise statement fields equal to the L24
and L25 cards', and the standing rows equal to `wiki/standing.md`;
subject defect: none. The extraction is not retained; the subject is the
named paths as they stood on 2026-09-18.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) returned **refutation-failed**: "The statement is a
conditional whose shape it exposes; the proof of the implication is correct
at every load-bearing step (block algebra, class determination and
legibility, the two-way threshold equivalence, discretization with the
stall guard, and the L24 and L25 instantiations), and the author evidence
reruns green in both modes." Seventeen attacks (A1 to A17): (B1) and (B2)
re-derived, (B2) also by the Horner recursion against direct iteration on
400 random n up to 200 bits with L <= 40 and at n = 1; the statement's
"class-determined" proved equivalent to the proof's "iterating (B1)
determines" (constancy of the first valuation on class (r, d) forces
v2(3r+1) < d, and the argument repeats on the image class); the
redundancy of the (C2) bound; (C3) legibility of the end residue; the (C4)
equivalence in both directions, the `max(1, .)` shown redundant, and the
formula for N_c matched against a brute-force member scan on 597 random
passing combos, 65 with members below N_c; the discretization Psi, the
descent transfer and the positivity half, with the Psi = 0 wedge exhibited
when the guard is dropped; the L24 instantiation checked case by case and
the L25 passage to C-orbits; edge cases (tau = 0, d_c = 0, N** = 2, the
member n = 1); circularity on the premise statement fields; the L27
mentions classified as pointers; a search for a real certificate, which
found that none exists (Finding 1; the bad residue -3^{-1} mod 2^d checked
for d <= 24 and all 459,041 dyadic partitions of the odd integers with
d_max <= 6 shown to contain an undetermined class); the evidence rerun
verbatim in both modes (`L26 evidence: PASS`, exit 0; 34 and 225 threshold
combos, 3 mutations bitten); seven planted controls on copies of the
harness, five caught with exit 1, one by a hang, one passing; Remark 4's
unshipped probe reproduced; and the checklist item by item, every canonical
mode and named pattern carrying a verdict. Five findings, none
load-bearing: (1) the antecedent is unsatisfiable, since (C1) and (C2)
cannot hold together (with d_max the largest class depth, the odd residue
-3^{-1} mod 2^{d_max} lies in some class (r_c, d_c), so v2(3 r_c + 1) >= d_c
and the members r_c and r_c + 2^{d_c} have different first valuations), so
no schema-v1 certificate exists and L26 holds vacuously, by an argument
using only that 3 and 1 are odd, which bears on the framing of Remark 2 of
`_proof.md` (medium as a disclosure matter); (2) rho_c is used in the
statement field's N_c but defined only by (B2) on `_proof.md` and
identically by `affine_data` in `evidence/main.py`, the proof page being
part of the frozen subject (low); (3) `evidence/main.py` never exercises the
accepted path of `check_certificate` where N** is assembled, a planted
mutation dropping its +1 passing the whole harness, and by Finding 1 that
path is unreachable, so Remark 1's "reports N** for (C5), stall guard
included" describes untested and dead code (low); (4) Remark 4's exhaustive
probe is not shipped and its "max slack 0" is true as
max_c (s_c - (d_c - 1)) = 0 and false as "every class has zero slack", the
remark's mathematical content being correct (low); (5) the docstring's mode
line misdescribes `--quick`, and `class_window` has no depth guard beyond
its `v >= d` test, correct as written (informational). The grader
(separately spawned fresh-context session, Claude Fable 5.1, distinct from
author and reviewer; `grade.md`) found every contract part present and
identifiable, checked independence (below), confirmed the extraction
against the worktree, reran the author evidence in both modes, the
reviewer's leg (its figures confirmed) and the seven planted controls under
a timeout with the report's outcomes, re-derived by hand the L24 case-(b)
descent above N** and the two-way (C4) equivalence with the (C2) reading,
re-derived Finding 1, confirmed Findings 2 to 5, made the grader-only
checks (verifier quotations on the card, conditional shape, dependency
standing in the live ledger, L27 not load-bearing), and ran its own
exact-arithmetic checks (`grader_checks.py`: the bad residue for d <= 30
and constancy against (B1) for d <= 12; 1,206 random classes passing
(C2) to (C4) with 36,096 strict Psi descents above N** and every Psi = 0
member in [N_c, N**) at or below gmax/gmin; 861 classes with inflated
thresholds, all 1,025,094 members below N_c violating and the first at or
above satisfying). Grade **PASS**. Tier asserted: **1** for the whole
statement field of L26 as of 2026-09-18; the grade is the tier-1 acceptance
under `docs/verification.md` (a PASS grade on a refutation-charge
whole-claim review whose verdict is refutation-failed), and the card
records the tier citing it and asserts none of its own. Tier 2 declined:
the review was a refutation review of the prose statement and proof, no
Lean file was in the reviewer's read set, and no independent
whole-statement fidelity audit of `Collatz.L26.claim` is retained.

**Independence.** From the report's own independence section: the reviewer
is a fresh-context session given only its assignment, with no part in
writing L26, its proof or its evidence; it read the whole extraction folder
and the two law pages and nothing else (the only repository commands were
`git rev-parse HEAD`, `git status --short`, `wc`, a heading `grep` on
`docs/anatomy.md` and prints of the two law pages); no card, research page,
`evidence/verify/` folder, review, grade or ledger was opened; no messages
were received or sent, nothing was delegated, no search over the tree was
run; the frozen subject stayed unchanged (the commit resolves and the
extraction files are what was read); nothing was written under the
worktree or the main checkout. The preparer's removals from the reviewer's
subject, disclosed as independence facts: the card body beyond the
statement field and the front-matter tier (the `statement.md` header
recorded status proved, tier 0 and `depends_on`), every other card, every
research page, every review and grade, and the live ledger;
`evidence/_index.md` was supplied whole, the card having had no `verify/`
row. Exposure: none disclosed by the reviewer and none found by the
grader's content test (the name "schema v1 impossibility" for L27 and the
word "template" come from the proof page's link text and Remark 2, the
names of the excluded card sections from the law page's assignment item 3,
and Finding 1 derives from (C1)+(C2) alone; nothing in the report could
only have come from excluded material, and no attack direction followed
from any). No materiality ruling was needed. The grader is distinct from
the author and from the reviewer and was given only its grading
assignment; no reconciliation reached the review before its verdict.
Neither reviewer nor grader wrote anything under the worktree or the main
checkout. Independence stands.

**Dependency rows.** `depends_on` is `[L24, L25]`, and the frozen statement,
proof, evidence index and evidence program consume no other claim: L24 is
load-bearing for the descent (the proof instantiates exactly the objects
L24 names and verifies its case (a) or (b) for every odd n >= 3), L25 is
load-bearing for the passage from Syr-orbits to every C-orbit (its
certificate-transfer corollary is quoted with the same triple), and L27,
cited in Remarks 2 and 4 of `_proof.md`, is a pointer only, consumed by no
step and correctly absent from `depends_on`. The report read the L24, L25
and L26 rows of `wiki/standing.md` as of 2026-09-18 from the extraction:
L24 proved, tier 1; L25 proved, tier 1; L26 proved, tier 0; no stale mark
on any; neither premise's statement field mentions L26, so no circularity
is visible from the frozen bytes (the premises' proof pages were outside the
read set). The grader read the live ledger as of 2026-09-18
(`wiki/lemmas.md`, `wiki/standing.md`, the L24 and L25 cards): L24
proved, tier 1, `depends_on` empty, acceptance in force; L25 proved, tier 1,
its acceptance conditioned on L24 standing at tier at least 1 with no stale
mark, which is met; no stale mark on either; L27 tier 0 and not load-bearing.
At this filing the L24 and L25 rows read the same (this landing changes
neither), so the grade's premise condition is met and part (e) is satisfied
under the frozen and the live reading alike. This filing sets L26's row to tier
1 on this record; the ledger regenerated at this landing reads the row so.

**Standing and condition.** The grade's acceptance is in force from this
landing: L26 stands at tier 1 citing `grade.md` and `report.md` and asserts
no tier of its own; the acceptance is recorded here at filing by the
integrator, distinct from the author, the reviewer and the grader, and the
author records nothing. The grade's first condition governs
(`docs/verification.md`: an accepted review is read at its filing, and a
grade written conditional on a premise's tier is governed by its
condition): the acceptance is in force only while
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] and
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] stand at
tier at least 1 with no stale mark in the live ledger. Should either later
read tier 0 or carry a stale mark for any reason, the same condition takes
the acceptance out of force and the card says so; should either be refuted
or return to open, L26 also becomes stale under the standing rules. The
grade's card conditions are met on the card: its Standing paragraph cites
this grade and the report, records tier 1 citing the grade, keeps the
conclusion conditional, states Finding 1 (the antecedent is unsatisfiable
by (C1)+(C2) alone, so the theorem is vacuous; the card's existing
emptiness disclosure via L27 stays), records that the reviewer read the
frozen extraction and the two law pages and nothing else, and replaces the
sentence about an earlier unrecorded review; the Roadmap's tier-1 item is
marked done and the tier-2 item left open. The card's verifier-quotation
sentences were checked against the report's verdict (refutation-failed)
and this grade (PASS; tier 1 asserted under the premise condition; tier 2
declined).

**Reviewed bytes and the findings.** The acceptance applies to the
`statement:` field, `_proof.md`, `evidence/_index.md` and
`evidence/main.py` as they stood on 2026-09-18, which are the current
text: the folder was unchanged since that date before this filing, and this
filing changes the card's `tier:` line, `updated:` stamp and body (the
Standing paragraph, the closing sentence of the Kernel surface paragraph
and the Roadmap), adds `evidence/verify/_index.md` and this folder, and
lets the wiki regenerate the `verify/` row and `updated:` stamp of
`evidence/_index.md` from the verify page's desc; no reviewed byte changed,
so the reviewed text is the current text. None of the findings is applied.
Finding 1 is a disclosure and is stated on the card. Finding 2 invites
naming rho_c inline in the statement field; that is an edit to a reviewed
byte and, if made, must reproduce (B2)'s definition exactly and be
disclosed on the card as an edit made after review. Findings 3 to 5 are
non-blocking repairs left to the author (a leg for the accepted path of
`check_certificate` and Remark 1's description of it; Remark 4's probe and
the wording of its summary; the docstring's mode line), each an edit to a
reviewed byte to be disclosed on the card's standing line when made; they
are open Roadmap items on the card. On 2026-10-07 Finding 2's inline
rho_c was made in the `statement:` field, which made the repaired statement
a new frozen subject: this record warrants no tier for it, and L26's tier 1
cites the fresh review filed at `evidence/verify/refutation_review_2/`.

**Legs.** Filed unchanged, standard library only, exact integer and
rational arithmetic, no file read or written. `independent_checks.py` is
the reviewer's leg, by routes that deliberately differ from
`evidence/main.py`: (A) (B2)'s rho by the Horner recursion against direct
Syr iteration on 400 random n of up to 200 bits with L <= 40 and at n = 1;
(B) "class-determined" as constancy over 24 sampled members against the
(B1) predicate for d <= 9, and the multi-block version for L <= 6 against a
greedy length computed by residue reduction; (C) the emptiness of
(C1)+(C2), the bad residue for d <= 24 and the exhaustive enumeration of the
459,041 dyadic partitions with d_max <= 6; (D) the threshold formula against
a brute-force member scan on 597 random passing combos; (E) the
discretization and descent transfer on random rational data with the
Psi = 0 wedge exhibited 6 times, and the positivity half; (F) Remark 4's
slack probe over all classes with d <= 10 for 3n+1, 3n-1 and 5n+1 (maximum
excess 0; 512 classes attaining s = d - 1 and 511 not, per map; the
report's "511 of the 1013" sets aside the depth-1 class). Seeded 20260918;
prints one line per check and `independent checks: PASS`, exit 0 iff every
check passes. `planted_controls.sh` is the reviewer's generator of the seven
planted controls: it copies the frozen `evidence/main.py`, applies one
`sed` edit per control, runs the copy and prints its exit code and FAIL
lines; the copies it produced are filed as unified diffs on
[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review/planted/_index|the
planted/ page]], which gives the per-control reconstruction line and each
outcome. `grader_checks.py` is the grader's own check, seeded 1926: (G1)
Finding 1 re-derived for d <= 30 and constancy against (B1) for d <= 12;
(G2) the end-to-end L24 case-(b) descent on random single classes passing
(C2) to (C4), with class-constant gauge residues and the Psi = 0 members
confined below gmax/gmin; (G3) threshold exactness by direct iteration,
including inflated thresholds; prints `grader checks: PASS`, exit 0 iff
every check passes. From the repository root:

```sh
R=wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review
python3 $R/independent_checks.py
python3 $R/grader_checks.py
sh $R/planted_controls.sh
python3 wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/main.py --quick
python3 wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/main.py
```

`planted_controls.sh` derives the repository root from its own location,
copies the frozen source (the card's `evidence/main.py`, byte-identical to
its text of 2026-09-18), writes the copies to a temporary directory (or to
`$W` when that variable is set) and needs BSD `sed`; its second control
hangs by design, so run it under a timeout or use the per-control lines on
the `planted/` page. At this filing `independent_checks.py` ran from this
path with Python 3.13 and exited 0 in about 3 s with the report's figures
(459,041 partitions; 597 combos, 65 with members below N_c; the wedge seen 6
times; maximum excess 0 on all three maps); `grader_checks.py` exited 0 in
about 8 s with the grade's figures (1,206 classes, 36,096 descents; 861
classes, 1,025,094 members); the author evidence ran in both modes and ended
`L26 evidence: PASS`, exit 0, in under a tenth of a second each (34 and 225
combos, 3 mutations bitten); and each planted control, reconstructed from
its diff, matched the reviewer's copy byte for byte and ran with the
report's outcome (five exit 1, `window_boundary` killed by a 20-second
timeout, `checker_guard_no_plus1` `L26 evidence: PASS`, exit 0).

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as of 2026-09-18 under
the full contract, on a read set that excluded the card body, L27, the
premises' proof pages, research pages, every review and grade and
`evidence/verify/`: restatement, a checklist with every canonical mode and
named pattern given a verdict, three re-derived weakest steps, the strongest
attack (an actual certificate driven through the pipeline, blocked
structurally by Finding 1, and the descent step attacked at its Psi = 0
boundary), the dependency reading, and seventeen attacks with a runnable
independent leg. The grade's PASS is the tier-1 acceptance of the whole
statement field: the implication, whose antecedent is an explicit hypothesis
that the review proved unsatisfiable, so the theorem is vacuous and can
never be activated; the standing value of the claim is the block algebra,
the reduction template and the precise schema definition, as the card says.
The record does not review L24's or L25's proofs (their tiers rest on their
own records), does not check Remark 2's characterization of what L27 proves
(L27 was outside the read set), and does not audit the Lean declaration
`Collatz.L26.claim`, which no reviewer read; tier 2 stays blocked until an
independent whole-statement fidelity audit of it is reviewed, graded and
filed with the non-author clean-checkout Lean gate. The computations are
cross-checks of algebraic facts derived by hand, not the warrant for them.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report's
Subject block, the frozen-subject item names the review worktree
neutrally ("a read-only worktree of the repository as it stood on that
date") in place of its path, the extraction-folder item names the
extraction neutrally ("a scratch folder outside the repository, not filed")
in place of its path, and the reviewer-code item names
`independent_checks.py` and `planted_controls.sh` beside the report in
place of their scratch paths and says the mutated copies are filed under
`planted/` as unified diffs; the Independence section's closing bullet says
"a scratch folder outside the repository and the reviewer's own output
file" in place of the scratch path. Inside the grade, the report-graded
item names `report.md` beside the grade in place of its scratch path, the
subject item names the worktree neutrally, the grader-code item names
`grader_checks.py` beside the grade in place of its scratch path and says
the frozen `main.py` copy the rerun used was scratch and is not filed, and
section 2's closing sentence names the scratch folder neutrally. No
mathematical sentence, count, finding, verdict or condition
changed. In `planted_controls.sh` the header comment is extended and the
two path assignments are replaced: the repository root is taken from the
file's own location, the source is the frozen evidence of 2026-09-18 (read
from the history at filing; since 2026-10-02 copied from the card's
`evidence/main.py`, byte-identical to it), and the mutated copies go to a
temporary directory unless `$W` is set, which is created if needed; the
`run` function, the seven `sed` edits and their expectation lines are
unchanged. The mutated copies the reviewer ran are filed as the unified
diff of each against `evidence/main.py` as it stood on 2026-09-18, produced
at filing, each a one-line change, rather than as full copies of the
harness; the report and the grade describe them as the reviewer ran them,
as copies. `independent_checks.py` and `grader_checks.py` contained no
machine-local path and are filed unchanged. Not retained: the extraction
folder, the mutated copies and the grader's copy of the frozen `main.py`.
Reviewer and grader are identified by role and model only.
