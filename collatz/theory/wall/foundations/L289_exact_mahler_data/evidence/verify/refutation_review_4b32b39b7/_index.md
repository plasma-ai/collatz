---
name: theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7
desc: |
  Independent refutation-charge whole-claim review of L289 at subject
  revision 4b32b39b7: the reviewer's report (verdict refutation-failed; six
  findings, none load-bearing) and the separate grader's grade (PASS; the
  tier-1 acceptance, under five conditions), both by fresh-context sessions
  identified by role and model, with the reviewer's leg, eleven planted
  controls, the grader's third-route check and outputs captured at filing;
  the record L289's tier 1 cites.
tags: []
sources: []
created: 2026-09-18T21:07:25Z
updated: 2026-09-18T22:31:09Z
---

# theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/_index|..]]

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7/author_full.log|author_full.log]]: ...

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7/author_quick.log|author_quick.log]]: ...

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7/grade|grade]]: Grade of the L289 refutation-charge whole-claim review at subject
revision 4b32b39b7 by a separately spawned fresh-context session:
contract and independence checks with the content test, the grader's own
re-derivation of the cylinder generating function, the recurrence and
the level-m valuation-bound induction, a third-route recomputation,
reruns of the author evidence, the reviewer's leg and the eleven planted
controls, and rulings on the two consequence-sentence findings.

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7/grader_checks.log|grader_checks.log]]: ...

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7/grader_checks.py|grader_checks.py]]: ...

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7/independent_checks.log|independent_checks.log]]: ...

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7/independent_checks.py|independent_checks.py]]: ...

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7/planted_controls.log|planted_controls.log]]: ...

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7/planted_controls.py|planted_controls.py]]: ...

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7/report|report]]: Refutation-charge whole-claim review of L289 at revision 4b32b39b7 by a
fresh-context session (Claude Fable 5.1): the parity and C-step closed
forms, the cylinder generating function and valuation-bound induction,
the operator band and the two-branch transforms re-derived by hand and
recomputed by structurally different exact routes; eleven attacks, eleven
planted controls; verdict refutation-failed, six findings, none
load-bearing, two of them wording defects in consequence glosses.

***

**Subject.** L289 at revision `4b32b39b7`
(`4b32b39b725ee42af9a3d2dfdacdfcc00bab1495`), read from a frozen extraction of
these paths, so that the card body was not read: the `statement:` field of
`collatz/theory/wall/foundations/L289_exact_mahler_data/_index.md` together
with the card's Conventions and Scope paragraphs (the extraction rule sends
them with the statement; the preparer assembled the three into the extraction's
`statement.md`, which the reviewer could not byte-compare to the card without
opening it and said so, and the grader confirmed the statement text identical
to the `statement:` field and the two paragraphs identical to the card's),
`_proof.md`, `evidence/_index.md` and `evidence/main.py` in that folder; the
premise statement field of
`collatz/theory/wall/foundations/L30_golden_mean_conjugacy/_index.md`; and the
L30 row of `collatz/standing.md` at `4b32b39b7` (the card's own row and its
front-matter `status` and `tier` were withheld from the reviewer). Also read,
in a read-only worktree at that revision: `wiki/verification.md` (whole page),
the Tiers section of `wiki/anatomy.md`, and `tools/__init__.py`,
`tools/core/harness.py`, `tools/core/dyadic.py` and `tools/core/maps.py`, the
shared package the evidence imports. The reviewer compared the extraction's
`_proof.md`, `evidence/main.py` and `evidence/_index.md` byte for byte with
`git show 4b32b39b7:<path>` and found them identical; the grader repeated the
comparison against the worktree. The extraction is not retained, the subject
being `git show 4b32b39b7:<path>`. No `evidence/verify/` folder existed under
L289 at that revision and the evidence index recounted no earlier review. The
reviewer did not read the card's Significance, Area frame, Standing and Roadmap
text, the L30 card beyond its statement field, any other card, any research
page, any review or grade, and ran no tree search.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran eleven attacks and returned **refutation-failed** on
the whole statement. (1) was re-derived through the continuous extension of
u^x at u = -1 and through the direct finite-difference sum, and recomputed
by a difference table to k = 120 (A1); (2)'s multiplication rule was checked
at 76 rational points, the series regrouping justified (the k-th Mahler
coefficient depends only on the values at 0..k), the hand values c_2 = -7
and c_3 = 19 recomputed, the closed form and valuation law confirmed to
k = 120 and the k = 1 edge noted (A2); the (3) generating function was
re-derived and recomputed by a structurally different route, the cylinder
coefficients as (x - 1)^k reduced modulo x^(2^m) - 1 and the series checked
by multiplication against the denominator for m <= 7, every residue,
k <= 200 (A3); the (3) valuation-bound induction was re-derived with both
cases of its step, Kummer's theorem checked to m = 12, the step inequality
to m = 14, the ceiling subadditivity to m = 8, and a counterexample search
run over m <= 6, every residue, k <= 600 and m = 7, k <= 200, finding none
(A4); the (3) consequence sentence was attacked and its literal reading
refuted by the prefix witness (A5); the sharpness parenthetical was
recomputed under both index conventions (A6); (4)'s exchange of sums, band
(U_{k,m} = 0 for 3k + 1 < m <= 3k + 40, k <= 60, with U_{k,3k+1} = 1 at odd
k), iterate formula, column decay and both transforms as polynomial
identities at 60 rational points including negative and non-integer y were
checked, with the composition identity on functions the author did not use
(all eight level-3 cylinders, binom(x, 5), C itself and a Q-valued level-2
function) (A7); the (4b) gloss was attacked and its K = 0 counterexample
found (A8); the version of Mahler's theorem used was checked against every
use (A9); the premise use was checked (A10); and the author evidence was
rerun in both modes with eleven planted controls, ten caught in both modes
with the failing check named and the eleventh, a loosened lower bound,
passing as a lower-bound check must (A11). Six findings, none touching a
displayed formula, closed form, valuation, generating function, lower bound,
band, iterate formula, decay statement or binomial transform:

1. F1, minor, not load-bearing. The (3) consequence sentence "the level ...
   is therefore an invariant of the coefficient TAIL; no finite set of
   Mahler coefficients constrains it" does not follow from the displayed
   lower bound, which is one-directional without the disclaimed sharpness,
   and read literally "constrains" is false: the prefix
   (c_0, c_1, c_2) = (0, 1, -1) is realized by the level-2 function with
   values 0, 1, 1, 0 on 0..3 and by no level-1 function (every a + b pi_1
   has c_2 = -2 c_1), so it forces level >= 2, and the section's own m = 1
   bound is that constraint in contrapositive. Under the intended reading,
   that no finite prefix determines the level or bounds it above, the
   sentence is true by a construction the proof omits: for locally constant
   f and any K, choose L with L above the level of f and 2^L - 1 > K; then
   f + 1_{(2^L - 1) + 2^L Z_2} shares c_0..c_K with f and has level exactly
   L. The tail-invariance half is true because two locally constant
   functions with equal tails differ by a locally constant polynomial,
   hence a constant. Repair recommended: "determines" for "constrains",
   with the two-line construction added to the proof.
2. F2, minor, degenerate edge, not load-bearing. The (4b) gloss "no finite
   window is U-stable" is false at K = 0: U_{0,m} = binom(C(0), m) =
   [m = 0], so c_0(f o C) = f(0) = c_0(f) and the window {c_0} is U-stable,
   every composition operator fixing constants. For K >= 1 it is true but
   unproved on the proof page, by the witness U_{k,3k+1} = 1 at odd k (take
   k = K or K - 1) or by U_{k,1} = c_k(C) != 0. Repair recommended: "no
   finite window with K >= 1 is U-stable", with the one-line witness. The
   neighboring "triples the coefficient window" is approximate (3K + 2, not
   3K + 3); the displayed g^n(K) is exact.
3. F3, cosmetic. The (2) valuation law and the "odd k" sentence inherit
   k >= 2 from their antecedent; at k = 1 the law would read -2 while
   v_2(c_1) = v_2(4) = 2. Repair recommended: "for k >= 2" and "odd k >= 3"
   written explicitly, the ranges the evidence already tests.
4. F4, cosmetic. In (4d), f o h with h(x) = x/2 is defined only on 2Z_2, so
   the identity reads "0 times undefined" on the odd class; any extension
   of f to (1/2)Z_2 makes it literally true independently of the extension.
   Repair recommended: "with f o h read on 2Z_2".
5. F5, cosmetic. ">= 140 of the first 200 coefficients" is counted by the
   evidence over 2^m <= k <= 200, not over c_0..c_199; the claim holds under
   both conventions (199/148/145/140 and 199/149/148/148), so nothing false
   is asserted.
6. F6, cosmetic. "Level of a locally constant function" is undefined in the
   frozen statement (the least m with f constant on classes mod 2^m is the
   reading used), and the Conventions sentence "everything else stated as
   proved is proved on _proof.md" is slightly too broad given F1 and F2.

The grader (separately spawned fresh-context session, Claude Fable 5.1,
distinct from author and reviewer; `grade.md`) found every contract part
present, checked the restatement clause by clause with its quantifiers,
ruled on the reviewer's disclosed read-set exposure (below), ran the content
test against the excluded card and consumer text and found nothing in the
report that exists only there, confirmed the frozen subject unchanged and
the extraction faithful, re-derived the generating function and the integer
recurrence (*) and the level-m valuation-bound induction in its own words,
spot-checked the (1), (2), (4) and (4c) displays by hand, recomputed by a
third route (`grader_checks.py`: the recurrence seeded by the first 2^m
direct values against direct finite differences for m <= 5, k <= 300, with
the bound, the m = 3, r = 5 generating function, the step inequality to
m = 16, Kummer to m = 12, both closed forms to k = 80, the band, both
transforms at 33 rational points, the attainment counts and the F1 and F2
witnesses), reran the author evidence (18 and 24 checks, exit 0), the
reviewer's leg (exit 0) and the eleven planted controls from a scratch copy
(each behaving as the report states, each mutation string read against the
frozen `main.py` and found to be the single edit described), ruled on F1
and F2 (the natural readings operative; the literal K = 0 counterexample
and the literal falsity of "constrains" recorded; each a wording matter in
a non-load-bearing gloss), confirmed F3-F6 correct and cosmetic, read the
consumed clause of L30 against L30's statement and its frozen standing row,
and graded the report **PASS**, the verdict **refutation-failed**
warranted: the tier-1 acceptance of the whole statement at `4b32b39b7`,
applying to the statement field with its Conventions and Scope paragraphs,
`_proof.md`, `evidence/_index.md` and `evidence/main.py` as they stand at
`4b32b39b7`, under the five conditions below. No tier 2: L289 has no Lean
declaration and this was not a fidelity audit.

**Readings recorded.** The acceptance covers the frozen statement under
these readings, fixed by the grade's third condition: in (3), "no finite set
of Mahler coefficients constrains it" means that no finite set of
coefficients determines the level or bounds it above (a finite prefix can
bound it below, as the section's own bound does); in (4b), "no finite window
is U-stable" is asserted for windows K >= 1, the constants' window being
fixed by every composition operator; in (2), the valuation law and the odd-k
sentence hold for k >= 2 as their antecedent states; in (4d), f o h is read
on 2Z_2. The reviewer's wording repairs are recommended as a separate
statement edit and carried on the card's Roadmap; they are not a condition
of the grade, and any edit to the statement field is a new subject handled
under the corpus rules for changing a statement after acceptance, this
record keeping its subject revision.

**Contract blemish (informational).** Part (b) of the report gives no line
of its own to seven named checklist patterns (a composition inherits its
unproved premises; reproducibility notes are claims; verifier quotations are
claims; verdict words spelled in full; certified-bracket functions fail
loudly; a harness leg with no failing input is decoration; a gate that reads
caches is defective); the grader did not void the report on it, because the
report is not silent on the substance of six of them and the seventh is
inapplicable on inspection, supplied its own verdict on each in section (4)
of `grade.md` (checked and absent; all match; consistent; complied with;
inapplicable; absent; absent), and records that if the owner reads "silence
is not a verdict" as voiding regardless, the remedy is a (b) supplement by a
fresh-context reviewer over the same extraction, with no attack or finding
expected to change.

**Conditions.** The grade's five conditions and their standing at this
filing:

1. Retention at filing: the record under `evidence/verify/` holds the
   report, the grade, the reviewer's `independent_checks.py` and
   `planted_controls.py` with its `SRC` and `TOOLS` constants and the
   report's rerun lines rewritten to repository-relative paths, and the
   captured outputs of the author evidence in both modes, the reviewer's
   leg and the planted controls; the subject identified by revision
   `4b32b39b7` and paths; no names of people, seats, sessions or
   harnesses; `grader_checks.py` optionally filed as a third route. Met:
   this folder holds all of them (see Legs and Filing edits), and the
   optional `grader_checks.py` is filed with its output.
2. Card reconciliation: the card records tier 1 citing the grade, names
   reviewer and grader by role and model, asserts no tier of its own,
   reconciles Standing and Roadmap in the same change, discloses F1 and F2
   with their witnesses (the prefix (0, 1, -1); the window K = 0) and the
   operative readings, lists F3-F6 as cosmetic, and discharges the Roadmap
   item on verification of the pair for L289 alone, L290 remaining its own
   subject. Met in this filing.
3. Readings recorded: as above. Met; the wording repairs stand as a
   Roadmap item, not applied.
4. Dependency at filing: L30 read as proved, tier 1, not stale at
   `4b32b39b7`; the integrator confirms L30's live row at filing and
   records it here. Met: the live ledger at this filing reads L30 proved,
   tier 1, no stale mark (Dependency rows). Because the proof re-derives
   the one consumed clause inline, a later fall of L30 to tier 0 for want
   of a retained record leaves this acceptance in force with the premise's
   live standing disclosed on the card, per the grading law.
5. Informational: the (b) blemish is disclosed above in one sentence with
   a pointer to the grader's supplied verdicts; L290's card prose
   paraphrasing the (3) gloss ("residue level is a TAIL invariant, so
   finite windows never see it"), true under the F1 reading, is flagged
   for L290's own review, and L290's proof does not cite L289.

**Dependency rows.** As read: the report read the L30 row of
`collatz/standing.md` at `4b32b39b7`, L30 proved, tier 1, no stale mark; L289's
own row (proved, tier 0, no stale mark at that revision) was not in the
extraction. The proof consumes from L30 only "C is continuous on Z_2" (L30's
setting sentence and clause (i)), which L30's statement asserts and the proof
re-derives inline (each branch is affine on its clopen residue class); L30
(ii)-(v) are not used; L30's `depends_on` is empty, so there is no circularity;
Mahler's and Kummer's theorems are classical citations, not ledger rows; no
other claim is named in the statement or proof. As live: the reviewer could not
read the live ledger and said so; the grader read the frozen row and deferred
the live reading to filing. The live ledger at this filing reads the same L30
row, proved, tier 1, no stale mark, with its record at
`collatz/theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/`,
filed at `4b32b39b7`, before this one: the cited claim's acceptance precedes
the citing claim's, and both cards record the order. This filing sets L289's
row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L289
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no
tier of its own, and this filing supplies none. The one premise, L30, is
consumed only for the continuity of C and re-derived inline; the fourth
condition says what its later standing does to this acceptance.

**Reviewed bytes.** The `statement:` field with the Conventions and Scope
paragraphs, `_proof.md`, `evidence/_index.md` and `evidence/main.py` are the
reviewed bytes:
`git diff 4b32b39b7 HEAD -- collatz/theory/wall/foundations/L289_exact_mahler_data`
was empty before this filing, and this filing changes none of them. It
changes the card's `tier:` line, `updated:` stamp and body (Standing and
Roadmap), adds the `evidence/verify/` pages and this folder, and adds the
`verify/` index row and a new `updated:` stamp to `evidence/_index.md`; the
statement field, the Conventions and Scope paragraphs, `_proof.md`, the
prose of `evidence/_index.md` and `evidence/main.py` are byte-identical to
`4b32b39b7`, so the current text is the reviewed text. The reviewer's
wording repairs are not applied; each is an edit to a reviewed byte and,
when made, is a new frozen statement this record does not warrant,
disclosed on the card's standing line.

**Legs.** `independent_checks.py` is the reviewer's exact-arithmetic leg
(standard library only; exact integers and Fractions), on routes chosen to
differ structurally from the author's evidence: Mahler coefficients by a
forward difference table rather than the alternating binomial sum; cylinder
coefficients by (x - 1)^k reduced modulo x^(2^m) - 1 rather than `comb`;
generating functions verified by multiplying the series by the denominator
rather than by division; the (4d) transforms as polynomial identities at
negative and non-integer rationals. It checks the parity closed form to
k = 120 and the odd-binomial sum to k = 200; the C-step closed form,
valuation law and odd-k slope to k = 120 with the k = 1 edge and the
unboundedness of v_2(5k + 4); the cylinder route agreement (m <= 4), the
generating functions (m <= 7) and the bound (m <= 7, k <= 200; m <= 6,
k <= 600), Kummer, the step inequality, the ceiling subadditivity and the
degree bookkeeping; the attainment counts under both conventions; the F1
witness and construction; the band (3k + 1 < m <= 3k + 40, k <= 60), the band
edge, the K = 0 window, the non-stability of every window 1 <= K <= 60,
the m = 0 and m = 1 columns, column decay, the composition identity on
eleven functions the author did not use, the window formula, the "triples"
gloss, both transforms at 60 rational points with their ranges, and the
(4d) pointwise identity on 0..500. `planted_controls.py` applies eleven
single mutations, each alone, to a temporary copy of the committed
`evidence/main.py`, runs each in quick and full mode with the repository
root on `PYTHONPATH`, prints exit codes and failing check names, and removes
its copies: M01 5k + 4 -> 5k + 2 in the C-step closed form; M02 the cylinder
bound tightened by one; M03 the numerator exponent 2^m - r - 1 -> 2^m - r;
M04 the band asserted one column wider; M05 the odd branch 3n - 1; M06 the
transform shift m - 1 - j -> m - 2 - j; M07 the m = 2 attainment count
148 -> 147; M08 the window formula (3^n + 1)/2; M09 the parity form 2^k;
M10 C(0) -> 7; M11 the bound loosened to k - 2^m, expected to pass and
documenting the one-sided teeth of a lower-bound check. The controls are
reconstructed at run time from the committed program by the single string
replacement each row names, the program asserting that each pattern occurs
exactly once; no mutant copy is filed. `grader_checks.py` is the grader's
third route (standard library only; described under Verdict and grade); it
is not one of the review's legs. From the repository root, with `W` this
folder:

```sh
W=collatz/theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7
python3 $W/independent_checks.py
python3 $W/grader_checks.py
uv run --no-sync python $W/planted_controls.py
uv run --no-sync python collatz/theory/wall/foundations/L289_exact_mahler_data/evidence/main.py --quick
uv run --no-sync python collatz/theory/wall/foundations/L289_exact_mahler_data/evidence/main.py
```

`independent_checks.py` prints 62 `[ok]` lines and the attainment table
(199, 148, 145, 140, 129, 105, 64 over [2^m, 200] and 199, 149, 148, 148,
144, 136, 128 over [0, 200) for m = 1..7) and ends
`ALL REVIEWER CHECKS PASS`, exit 0, about 10 s. `grader_checks.py` prints
24 `ok` lines and the four attainment counts and ends
`GRADER CHECKS: ALL PASS`, exit 0, about 9 s. `planted_controls.py` reports
M01 to M10 with quick exit 1 and full exit 1, each with its failing checks
named (M01 one, M02 four in full mode and two in quick mode, M03 fourteen
and eight, M04 one, M05 two, M06 one, M07 one, M08 one, M09 three, M10 one)
and M11 with exit 0 in both modes, ends
`SUMMARY: all controls behaved as expected`, exit 0, about 12 s. The author
evidence ends `ALL CHECKS PASS (18 checks)` in quick mode and
`ALL CHECKS PASS (24 checks)` in full mode, exit 0, under 1 s each. At this
filing every line above ran as written, the two standard-library legs under
`python3` (Python 3.13) and the planted-control and author-evidence lines
through `uv run --no-sync python` (Python 3.12 from the repository
`.venv`), and gave these results. `author_quick.log`, `author_full.log`,
`independent_checks.log`, `grader_checks.log` and `planted_controls.log` are
the outputs captured at this filing from those runs; the reviewer and the
grader recorded no output files, and the captures show what the legs print
and carry no weight of their own.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement with its Conventions and Scope paragraphs, the
proof and the author evidence as written at `4b32b39b7`, under the full
report contract: restatement, a checklist with every canonical mode given a
verdict and the blemish above on seven named patterns, three re-derived
weakest steps (the (3) induction's second case, the (2) series regrouping,
the (4) exchange of sums), the strongest attack (a counterexample search
against the (3) valuation bound by a route sharing no primitive with the
author's; the induction closes for every m, r and k), the dependency
reading, and eleven attacks with a runnable leg and eleven planted controls.
The grade's PASS is the tier-1 acceptance of the whole statement. It reads
no research or door page; it does not audit L30's proof, taken at its
recorded tier 1 for the one clause that consumes it; it did not read L290,
taking the Scope's statement that downstream consumers use only the lower
bound as given; sharpness of (3) beyond m = 4 was not proved by reviewer or
grader, and the statement does not claim it proved (the reviewer's counts
129, 105 and 64 for m = 5, 6, 7 over [2^m, 200] show attainment continuing
but prove nothing); the ramification fact v_2(zeta - 1) = 1/2^(j-1) was
accepted as standard, load-bearing nowhere. All machine legs are finite
(m <= 7, k <= 600, K <= 60, 60 rational points); the all-m, all-r, all-k
content rests on the proof, re-derived in the report's A4 and part (c) and
the grade's section (3). Tier 2 is not in reach: no Lean declaration exists
for L289.

**Filing edits.** `report.md` is the reviewer's text with wiki front matter
prepended, its `title` its own heading (the reviewer's heading "L289 (exact
Mahler data) -- refutation-charge whole-claim review" is replaced by the
title). Inside the report's Subject block, the extraction-folder item describes
the folder ("a frozen extraction folder in scratch, not filed") instead of
locating it; the frozen-subject-check item names the review worktree neutrally
in place of its path; the code-location item names this folder in place of the
reviewer's scratch `work/` folder and gives the rerun lines from the repository
root; the author-evidence rerun item writes the review worktree as `<worktree>`
in the rerun line and adds a parenthesis glossing it and naming the committed
path of the same program; and the Limitations item on the code's location says
the code lived in scratch at review time in place of naming that location. One
paragraph of the report's A5 is re-wrapped, whitespace only, so that no line
begins with a list marker (the construction f + 1_{(2^L - 1) + 2^L Z_2} had
broken across a line at its minus sign). `grade.md` is the grader's text with
the grader's own front matter, its `desc` kept as written (it runs past the
wiki's soft 500-character note) and an `updated:` stamp set at filing; inside
it the Report graded item names `report.md` in this folder and places the
reviewer's scratch folder at grading time, and the Subject item names the
review worktree neutrally in place of its path, both re-wrapped after the
substitution, whitespace only. The grade's sections (3) and its first condition
otherwise name `work/` and the grader's scratch as they were at grading time;
the files sit flat in this folder under the same names. `planted_controls.py`
differs from the reviewer's copy by the mechanical path maintenance the grade's
first condition requires: its `SRC` and `TOOLS` constants, which named a frozen
extraction of `main.py` and the review worktree, now resolve from the file's
own location (the repository root eight levels up; `SRC` the committed
`evidence/main.py`, `TOOLS` the root), its mutant folder is a temporary folder
outside the repository in place of a `mut/` folder beside the script, and its
docstring says so; the eleven mutation rows, the run loop and the reporting are
unchanged. `independent_checks.py` and `grader_checks.py` are byte-identical to
the reviewer's and the grader's copies (checked at filing). No mathematical
sentence, count, finding, verdict or condition changed. These edits were made
at filing by an integrator who is neither the reviewer nor the grader, after
the grade was written; the removed scratch and worktree paths were the only
strings that located a working folder, and they carried a home-directory user
name and a scratch prefix; no other name of a person, seat, session or harness
was present to remove. Reviewer and grader are identified by role and model
only.

**Exposure and ruling.** The report discloses that the assignment text carried
the preparer's clause-by-clause scope summary and a list of suggested attack
surfaces, which the reviewer treated as the commission while attacking the
frozen bytes directly and adding attacks the list did not name. The grader
ruled the exposure immaterial by the content test: a refutation charge naming
attack surfaces is part of what the assignment must contain, not an exclusion;
a scope summary is admissible beside the frozen statement, which the reviewer
restated from the frozen bytes; nothing in the report could only have come from
that text; and both findings arise from attacks the report says the list did
not name (the prefix witness; the K = 0 window). The preparer's cut, as an
independence fact: the extraction carried the statement field with the
Conventions and Scope paragraphs, the proof, the evidence index and program,
L30's statement field and its standing row, and nothing else; the card's
Significance, Area frame, Standing and Roadmap text, its front-matter `status`
and `tier` and its own standing row, every other card, every research page and
every review were withheld; no other excluded text reached the reviewer, and
the grade records no other exposure.
