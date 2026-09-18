---
name: theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review_c031baa02
desc: |
  Independent refutation-charge whole-claim review of L498 at revision
  c031baa02: the reviewer's report (verdict refutation-failed) with its runnable
  exact-arithmetic leg, transcript and six planted controls as diffs, and the
  separate grader's grade (PASS, tier 1 asserted once L47 stands at tier at
  least 1, L47 first), both by fresh-context sessions named by role and model;
  the condition met at this landing in the order L47, L48, L498, L497; the
  record L498's tier 1 cites.
tags: []
sources: []
created: 2026-09-18T07:05:00Z
updated: 2026-09-18T07:05:00Z
---

# theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review_c031baa02

[[theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/_index|..]]

[[theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review_c031baa02/grade|grade]]: Grade of the L498 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence checks
(the disclosed exposure ruled not a breach), exact re-derivations of the
Beatty floor, the assembly's strictness and the certificates, reruns of the
author evidence and two planted controls, L48 ruled not load-bearing; grade
PASS, tier 1 asserted once L47 stands at tier at least 1 with no stale mark,
L47 first, with filing conditions.

[[theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review_c031baa02/independent.py|independent.py]]: ...

[[theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review_c031baa02/independent_run.txt|independent_run.txt]]: ...

[[theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review_c031baa02/mutants_run.txt|mutants_run.txt]]: ...

[[theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review_c031baa02/report|report]]: Refutation-charge whole-claim review of L498 at revision c031baa02 by a
fresh-context session (Claude Fable 5.1): the five-step proof re-derived from
the statement text, twelve attacks with a structurally different survivor
count to k = 600, the author evidence rerun and six planted controls; six
findings, none touching a statement clause or a proof step; verdict
refutation-failed, part (e) reported under the current and the prospective
standing of L47.

***

**Subject.** L498 at revision `c031baa02`
(`c031baa02d081bfea059f8ada763a69f98a3db02`), read from a frozen extraction
of these paths: the `statement:` field of
`collatz/theory/models_computation/L498_m3_survival_upper_bound/_index.md`
(lines 16 to 40; status proved, tier 0, `depends_on: [L47, L48]`) with the
card's Conventions paragraph (lines 82 to 92) and, through the extraction
defect disclosed below, the card body from Scope through Research;
`_proof.md` (95 lines), `evidence/_index.md` and `evidence/main.py` (153
lines); the `statement:` fields of the premises
`collatz/theory/models_computation/L47_survival_sturmian_cocycle/_index.md`
and `collatz/theory/models_computation/L48_b_blindness_theorem/_index.md`;
the rows of L47, L48 and L498 in `collatz/standing.md` at that revision;
`tools/__init__.py`, `tools/core/__init__.py` and `tools/core/harness.py`
(the names the evidence imports); `wiki/verification.md` in full and the
Tiers section of `wiki/anatomy.md`. The report and the grade carry the full
paths.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) returned **refutation-failed**: "Every load-bearing step of the
five-step proof was re-derived independently and survives." Twelve attacks:
the author evidence rerun verbatim (13 of 13 checks in `--quick` and full
modes, exit 0, timings matching the docstring); Step 1's endpoint relaxation
as a set inclusion for every k; Step 2's tilt direction, with the t < 1
reversal as a control; the exact-minimizer aside; Step 3's floor
65 nu3(k) >= 41 k + 1 from I1 with its "+1" shown sharp (equality exactly
at k = 19 and k = 84, the convergent identity for 65/41 and 19/12; the
constant 42 failing first at k = 11); Step 4's strict inequality riding on
the spare factor 24/41 and the exact base identity; I2 and both isolating
endpoints by fresh big-integer cross-multiplication and by 120-digit
decimal logarithms with an explicit 10^-100 margin (the interval sharp to
four decimals on both sides); the consequence sentence's strictness
(966/1000 = 1932/2000 exactly); the statement's edge cases and wording; a
structurally different survivor count (a state DP applying 3^a > 2^i per
state, no excess coordinate, no hard-coded anchor, cross-checked by raw
enumeration to k = 20) against which (a), (b), the r3^k form and the
density consequence hold exactly to k = 600; six planted controls on the
author's program, five caught and one (a factor-2 miscount past the 14-term
prefix) passing; and a probe of the proof page's commentary sentence on
prefix structure with the next convergent from below, 306/485. Six
findings, none touching a statement clause or a proof step: the commentary
sentence "any strict improvement of the rate bound must re-consume prefix
structure" is false as written, the same mechanism with 306/485 giving
R'^(1/485) < r3 (Finding 1); two evidence checks have no failing input
(Finding 2); leg E's rebuilt count is anchored only by its prefix (Finding
3); the Standing paragraph's account of an earlier review could not be
checked against a retained record (Finding 4); the floor's "+1" is attained
at k = 19 and k = 84 (Finding 5); "for every k >= 1" is vacuous on clause
(c) (Finding 6). The grader (separately spawned fresh-context session,
Claude Fable 5.1; `grade.md`) found every contract part present and the
twelve attacks a serious set, reran the author evidence (13 of 13 in both
modes, exit 0), re-derived the Beatty floor with nu3 by binary search on
exact powers to k = 20000, the assembly's strictness with the spare factor
to k = 400, I2 and both endpoints with their sharpness, the class-count
identification on the actual maps T_{3,+1} and T_{3,-1} to k = 14, and the
chain by a fourth route to k = 400, confirmed all six findings (Finding 1
with 3^306 < 2^485 and R'^65 < R^485 exactly), and graded the report
**PASS**, asserting **tier 1, effective on the ordering condition**: L47
must stand at tier at least 1 with no stale mark in the live ledger before
this record is filed, L47 promoted first and the order recorded on both
cards; failing that the grade stays PASS with no tier asserted. The grader
asserts no tier 2, no Lean declaration existing for L498.

**Independence.** Through a defect in the commissioning extraction, since
repaired (the extraction now ends at the Conventions paragraph), the frozen
`statement.md` the reviewer received carried, beyond the statement field and
the Conventions paragraph, the card's Scope, Area frame, How to verify,
Standing, Roadmap and Research paragraphs as they stood at `c031baa02` (the
Significance paragraph was withheld), including the Standing paragraph's
account of an earlier, unretained review of this claim. The reviewer listed
the carried paragraphs in the report's subject block and, in its Independence
section, disclosed the Standing paragraph as the one place the extraction
went beyond the statement and conventions, reported building the attack list
from the statement and proof before reading that paragraph closely, and
audited the paragraph under "Verifier quotations are claims" (Finding 4). The
grader diffed the extraction against the frozen worktree, applied a content
test and ruled the exposure **not a breach**: the paragraph is committed text
of the subject card at `c031baa02`, not a sibling verdict or private author
narrative, and asserts no tier; the reviewer's sweep bound k <= 600 matches
the paragraph's figure, but the report's attack coverage (the floor-equality
lever at k = 19 and k = 84, the six planted defects, the decorative-leg
audit, the t < 1 direction control and the 306/485 probe) appears nowhere in
that paragraph. "Independence stands." No message was received or sent,
nothing was delegated, and the frozen subject resolved to `c031baa02` with a
clean status at review and at grading.

**Dependency rows.** The report read `collatz/standing.md` at `c031baa02`:
L47 proved, tier 0; L48 proved, tier 0; L498 proved, tier 0; no stale mark.
The grader read the same rows in the live ledger at grading, then at
`c031baa02`. What the proof consumes: no clause of L47 or L48; its inputs
are the word-level definition of survival, nu3(k) as an exact integer
threshold, the binomial theorem, positivity, and the integer inequalities
I1 and I2. What the statement consumes: L47 (iii), the Terras bijection,
for the one sentence identifying N3(k) with the number of never-dipped
residue classes mod 2^k and so for the class-density reading of the
consequence, load-bearing for that sentence and for nothing else; L48,
cited in the parenthetical "(equivalently (3, -1): every object below is
b-blind, L48)" and the `[map: ...; b-blind]` tag, ruled **not load-bearing**
by the grader, every object in the statement being defined without
reference to b and the b-independence of the class count being a clause of
L47 (iii), so that its tier does not gate this claim. At this filing the
live ledger reads L47 at tier 1 on its own filed record of the same subject
revision,
`collatz/theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/`
(verdict refutation-failed, grade PASS, tier 1 accepted), promoted first at
the landing that files both records, and L48 at tier 1 on its record
`collatz/theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/`
(verdict refutation-failed, grade PASS, tier 1 under the ordering rule
behind L47), promoted second; neither carries a stale mark. The ledger
regenerated at this landing reads the rows so.

**Ordering and standing.** The grade's first condition is met at this landing
and governs: L47 stands at tier 1 with no stale mark before this record is
filed, and the order recorded here and on the cards is L47, L48, L498, then
L497 (whose clause (iv) consumes this claim's bound); L115, which consumes
L498(b), is reassessed after them on its own record. The card reads `tier: 1`
on this record, cites the grade and asserts no tier of its own; this filing,
by an integrator distinct from the author, the reviewer and the grader,
supplies none. The tier lapses if L47 is refuted, returns to open or is
marked stale; should L47 later fall to tier 0 only for want of a retained
record, the acceptance stays in force and the card discloses the premise's
live standing (`wiki/verification.md`, Grading and claim standing). The
grade's second condition is met in the form the Legs paragraph describes: the
reviewer's leg and transcript are filed, the six planted copies are filed as
diffs against the frozen program, each reconstructible by the line given
there, and the record identifies its subject by revision and paths, with no
per-file hash, and its reviewer and grader by role and model. The reviewed
text is the current text except for one paragraph: the card's `statement:`
field and `evidence/main.py` are byte-identical to `c031baa02`,
`evidence/_index.md` differs only by the generated link row for `verify/` and
its `updated:` stamp, and `_proof.md` differs only by a gloss appended at
this filing after its "Where the slack lives" paragraph, the qualification
the grade's fourth condition asks for, recording Finding 1 and citing this
record; the proof's Steps 1-5 and the statement are unchanged, and the review
examined the page as it stood at `c031baa02`, before the gloss. The grade's
third condition, replacing the card's account of the earlier unretained
review with this record and reconciling the Roadmap, is met on the card. The
grade's flagged items (Findings 2 and 3, not required for the tier) are
unmade: each would move `evidence/main.py` off the reviewed subject, and if
they are repaired later this record keeps `c031baa02` as the reviewed
revision.

**Legs.** `independent.py` is the reviewer's independent reproduction,
filed unchanged: standard library only (`math`, `decimal`, `fractions`),
exact integer or `Fraction` arithmetic wherever a verdict is asserted,
floats only to pick candidates that are then confirmed exactly, no file
read or written, so it runs from anywhere. From the repository root:

```sh
python3 collatz/theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review_c031baa02/independent.py
```

Its six routes print one `[ok]` line per check and end
`ALL REVIEWER CHECKS PASS`, exit 0, in about a minute; a failed check
prints `[FAIL]` and the program exits 1 listing the failures.
`independent_run.txt` is the reviewer's transcript of that run (68 s of
user time), ending `exit=0`. At this filing the program ran from this path
with Python 3.13 in 66 s and exited 0 with output identical to the
transcript apart from its timing line. The author evidence reran at this
filing from the repository root with
`uv run --no-sync python collatz/theory/models_computation/L498_m3_survival_upper_bound/evidence/main.py --quick`
and without the flag: 13 of 13 checks, exit 0, in both modes. The six
planted-defect controls (attack 11; Finding 3) are one-line edits of the
frozen `evidence/main.py`; they are filed as diffs, not as copies:
`mutants_run.txt` holds, for each control under a `=== mutants/<name> ===`
header, its diff against the frozen program in `diff`'s normal format,
then the program's 13 check lines and its exit code. To reconstruct a
control, write the frozen program to `<name>` with
`git show c031baa02:collatz/theory/models_computation/L498_m3_survival_upper_bound/evidence/main.py > <name>`,
feed the block's diff lines (those before its first `[ok]` or `[FAIL]`
line) to `patch <name>`, and run `PYTHONPATH=<repository root> python3
<name>`. The recorded outcomes are `m1_I1_42.py` exit 1 (leg A fails),
`m2_dp_doubled_past_prefix.py` exit 0 (all 13 checks pass, the Finding 3
witness), `m3_R_24pow23.py` exit 1 (legs C and D), `m4_upper_1931.py` exit
1 (leg D, upper endpoint), `m5_floor_plus2.py` exit 1 (leg B) and
`m6_lower_19320.py` exit 1 (leg D, lower endpoint). At this filing all six
reconstructed so and reproduced those exit codes and failing legs. The
grader's own scripts are not retained; the grade records their results.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as written at
`c031baa02`, under the full report contract: restatement, the checklist
item by item including the 2-adic conjugacy item, three re-derived weakest
steps (the floor, the assembly's strictness, the upper endpoint), the
strongest attack (the floor-equality points k = 19 and k = 84 as the lever
against Step 4's strict inequality, and the small margin of the upper
endpoint), the dependency reading under both the current and the
prospective standing of L47. The all-k quantifier rests on the re-derived
Steps 1-3; the sweeps to k = 600 (reviewer) and k = 400 (grader) are
consistency data. It does not review L47 or L48, whose statement fields
alone were read; the grader's iteration of the actual maps to k = 14 is a
spot-check of the class-count identification, not a proof of L47 (iii). It
is one independent cycle.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report, the
extraction folder's scratch location is replaced by a description of the
frozen extraction, the worktree placeholder in the subject block and in the
rerun line is reworded (the rerun line now reads `PYTHONPATH=<worktree>`),
and the `work/` scratch sub-folder names are replaced: `independent.py` and
`independent_run.txt` sit flat in this folder, and the planted copies are
described as diffs in `mutants_run.txt` where the report named copies under
`work/mutants/` (the code-location item, attack 11, Finding 1's witness line
and Finding 3's witness). Two passages of the report (attack 11 and
Finding 3) are re-wrapped where that replacement left a line beyond the
report's width; no word changed. The report's Limitations sentence placing
the reproduction leg in scratch describes the review time; the leg is filed
here. Inside the grade, the worktree placeholder in the subject line is
reworded, the live-ledger line names the main checkout in place of a
machine-local path, and the `work/` names in the contract check, in the
Finding 3 rerun and in the second condition are replaced the same way. No
mathematical sentence, count, finding, verdict or condition changed.
`independent.py`, `independent_run.txt` and `mutants_run.txt` are filed
byte-for-byte as the reviewer wrote them; the program contains no path, so
no maintenance was needed and no check changed. Reviewer and grader are
identified by role and model only.
