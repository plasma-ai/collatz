---
name: theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review
desc: |
  Independent refutation-charge whole-claim review of L111 as of
  2026-09-18: the reviewer's report (verdict refutation-failed; six
  findings, none a disproof, one a precision defect in the (iv) fence
  sentence) with its checks and five planted controls, and the separate
  grader's grade (PASS; tier 1 for the reviewed text, conditional on the
  fence repair) with its spot-check, both by fresh-context sessions; after
  the repair the card stayed author-recorded until the
  `refutation_review_2/` review.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-10-31T21:50:00Z
---

# theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/_index|..]]

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/grade|grade]]: Grade of the L111 refutation-charge whole-claim review as of
2026-09-18T14:25:53Z by a separately spawned fresh-context session:
contract and independence checks with the content test, the grader's own
re-derivation of the fence constant and of the certified form, an
independent recomputation of the reviewer's fence witness, reruns of the
author evidence, the reviewer's legs and the five planted controls, and
a ruling on the fence-sentence finding.

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/grader_spotcheck.py|grader_spotcheck.py]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/independent_checks.py|independent_checks.py]]: ...

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/planted/_index|planted/]]: The five planted controls of the L111 review: copies of the frozen
evidence/main.py as of 2026-09-18, each with one line changed (the e^3
lower bound 20 raised to 21, the ride of 27 extended past 1 to a repeated
odd value, the n_0^6 factor dropped from the certified form, the k_p = 0
branch tightened to n_0 >= 2^{e+1}, the p factor dropped from the
certified form); the first four exit 1 in quick mode, each failing exactly
its leg, and the fifth passes all 12 checks, the report's Finding 5.

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L111 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): eleven attacks with runnable
exact-arithmetic checks (both branches of the floor, the liminf and its
rational pivot, the profiles, the scope extension, the fence sentence with
an explicit witness word, the certified form, the floor reproduced through
the identity n_p = n_0 M_p P_p on every start n_0 <= 3000, five planted
controls); verdict refutation-failed, six findings, none a disproof.

***

**Subject.** L111 as of 2026-09-18T14:25:53Z, read from a frozen extraction
of these paths: the `statement:` field of
`wiki/theory/wall/drift/L111_superlog_crash_exclusion/_index.md` with the
card body's Conventions paragraph (the card has no separate Scope paragraph;
the rest of the body, its front-matter tier and its Standing and Roadmap
were not supplied), `_proof.md`, `evidence/_index.md` and `evidence/main.py`;
the `statement:` fields of L63 (the declared premise,
`wiki/theory/wall/drift/L63_quantified_drift_floor/_index.md`) and of L29
(`wiki/theory/wall/foundations/L29_divergence_dichotomy/_index.md`;
proof-cited, not declared; supplied by the preparer as a flagged supplement
to the assignment's premise list); the L63 row of `wiki/standing.md`;
`tools/__init__.py`, `tools/core/harness.py`, `tools/core/maps.py` and
`tools/constants.py`, all as of 2026-09-18T14:25:53Z; `docs/verification.md`
and the Tiers section of `docs/anatomy.md`. The grader read the report, the
reviewer's checks and planted controls, the same subject from a read-only
worktree of the repository as it stood on 2026-09-18T14:25:53Z (clean status
before and after every rerun), the two law pages, and the card body only for
the verifier-quotation check, and byte-compared the extraction with the
frozen paths: `_proof.md`, `evidence/_index.md` and `evidence/main.py`
identical to the committed files of 2026-09-18T14:25:53Z, and `statement.md`
reproducing the `statement:` field verbatim. (The grade's Subject item lists
the L63, L29 and L111 standing rows; the extraction's `standing_rows.md`
carried the L63 row, and the report reads L29's standing from the premise
file's header, as its Limitations say.)

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) ran eleven attacks and returned **refutation-failed**: "Clauses
(i), (ii), (iii) and the extension in (iv) are proved by the supplied
argument from L63's statement at tier 1; the evidence is honest about its
coverage and reruns green. The fence sentence in (iv) is imprecise: read as
a universal over words with liminf exactly -1/(6 log 6) it is false (Finding
1, witness above); read as the disclaimer its parenthetical and the rest of
the statement force, it is true. No load-bearing defect survives. Not
refuted-as-stated." The reviewer's reproduction route is structurally
distinct from the author's: the floor (i) checked through the exact identity
n_p = n_0 M_p P_p as n_p^6 * 20 * p >= P_p^6, never touching k_p, e_p or n_0
in the comparison, on every start n_0 <= 3000 to its arrival at 1 (212070
cuts with k_p >= 1, 2993 with k_p = 0), on 400-step prefixes of five large
starts and on the k_p = 0 boundary, with the e^3 > 20 certificate re-proved
from ((1 + 1/1000)^1000)^3 > 20 rather than from the series. The grader
(separately spawned fresh-context session, Claude Fable 5.1; `grade.md`)
found every contract part present, verified the extraction against the
frozen bytes, re-derived (i) on both branches, the certified form and its
direction, (ii), (iii) and the (iv) extension, confirmed the fence witness by
an independent derivation with certified 80-digit floors
(`grader_spotcheck.py`), reran the author evidence (both modes exit 0; 12
and 18 checks), the reviewer's checks (exit 0) and the five planted copies
(four exiting 1, the fifth 0 as the report says), and graded the report
**PASS**: "The report meets the complete contract, its independence record
holds under the content test, and its verdict refutation-failed is warranted
by what the grader checked: clauses (i), (ii), (iii) and the scope extension
in (iv) are proved by the supplied argument from L63's statement at tier 1,
the evidence reruns green and says what it does and does not check, and the
one real defect the review found -- the (iv) fence sentence is false under
its natural universal reading -- is a statement-precision defect in a scope
disclaimer that errs in the safe direction (the argument excludes more than
the fence admits), touches no mathematical assertion of (i)-(iv), and is
repaired by narrowing the sentence to what the review verified. It is not a
disproof of the claim's assertions and does not make the verdict
refuted-as-stated." The grade asserts **tier 1** "under the law's rule that a
PASS grade on a refutation-charge whole-claim review whose verdict is
refutation-failed is the acceptance", to be recorded on the card only under
its condition 1 (the fence sentence repaired at filing to its bounded-offset
form and the difference disclosed in Standing; otherwise the record filed
with the verdict but without the tier-1 mark) and its condition 4 (L63
proved at tier at least 1 with no stale mark in the live ledger). Tier 2 is
not in question: L111 has no Lean declaration.

**Standing at this filing.** The (iv) fence sentence is repaired in the
statement field and the proof's matching paragraph is repaired to the same
scope, exactly as the grade's condition 1 specifies, the branch of that
condition the grade puts first. The card nevertheless stays author-recorded
(tier 0): under the frozen-statement rule (`docs/verification.md`, Grading
and claim standing), a repaired statement is a new frozen statement that the
record of the reviewed text does not by itself warrant at any tier, and the
statement field now differs from the reviewed bytes. This record is the
graded review of the reviewed text; the grade's tier-1 assertion is recorded
here and is not adopted by the card, which asserts no tier and owes a fresh
blind refutation-charge review of the repaired statement, its Roadmap's first
item. The grade's condition 4 is met in fact: the live `wiki/standing.md`
at this filing reads L63 proved, tier 1, with no stale mark, as on
2026-09-18T14:25:53Z. The fresh blind review of the repaired statement is
filed under
[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/_index|refutation_review_2/]]
(subject as of 2026-09-18T23:06:10Z; verdict refutation-failed; grade PASS,
tier 1 asserted), the record the card's tier 1 cites.

**Findings.** Six, as the report numbers them. (1) Medium, statement
precision, not load-bearing, error in the safe direction: the (iv) fence
sentence "a word with liminf exactly -1/(6 log 6) is NOT excluded (the
n_0-dependent constant absorbs any fixed offset)" is false under its
universal reading. Witness: the golden-mean word w with
k_p = floor(alpha p - T log(p + 10) - sqrt(log(p + 10)) + 2), T = 1/(6 log 6).
Its defining function has increments in (alpha - 0.0400, alpha), so k_0 = 0,
the increments of k_p are 0 or 1 and no two consecutive 1s occur; its
discrepancy lies in (-T log(p + 10) - sqrt(log(p + 10)) + 1,
-T log(p + 10) - sqrt(log(p + 10)) + 2], so D_p(w)/log p -> -T exactly, yet
D_p(w) + T log p <= 2 - sqrt(log(p + 10)) -> -inf while (i) requires
D_p + T log p >= -(log n_0 + 1/2)/log 6 at every p; so for every n_0 the
floor (i) fails at every p with sqrt(log(p + 10)) > 2 + (log n_0 + 1/2)/log 6,
and w is the itinerary of no divergent positive orbit, excluded by L111's own
clause (i). Exact exhibits: n_0 = 4 fails at p = 1000 (k_p = 385, e_p = 615);
n_0 = 20 fails at p = 10^7 (k_p = 3868524, e_p = 6131476); for n_0 = 10^6 and
10^100 the failing range is analytic (log p > 99.8 and > 17105.7). Contrast:
the bounded-offset threshold word k_p = floor(alpha p - T log(p + 10) + 1)
passes (i)'s certified form with n_0 = 100 at every p <= 20000 (the grader:
the real display to p = 5000), and in general a word with
D_p(w) >= -T log p - K for all p satisfies (i) at every p for any n_0 with
(log n_0 + 1/2)/log 6 >= K. The proof's (iv) conclusion "no word-intrinsic
contradiction arises at liminf exactly -1/(6 log 6) from this bound alone"
overreached in the same way. The grade ruled the sentence a scope disclaimer
whose false reading cannot be consumed to derive a false mathematical
statement and which clause (i) of the same statement forces to the narrower
reading, under which it is true; repaired at this filing (below). (2) Low,
fidelity observation, not a defect: the (iv) extension to
non-eventually-periodic positive orbits adds no orbits, since for positive
C-orbits non-eventually-periodic and divergent coincide by an elementary
integer argument; true, and it names the hypothesis the proof consumes. (3)
Low, not load-bearing: the proof's (iv) cites L29 as terrain, but no step
consumes it; the direction used is the contrapositive of determinism, and
"divergent implies no repeated value" is carried by L63(ii)'s statement;
`depends_on: [L63]` is accurate; not applied. (4) Low, cosmetic: (iii) says
"every word" while D_p(w) is defined and (ii) is stated for golden-mean
words; closed because (ii)'s argument never uses golden-mean-ness and a word
containing "11" is the itinerary of no C-orbit; "-c p" needs c > 0, carried
by "decays" and "linear"; not applied. (5) Low, evidence coverage: the data
legs pass unchanged when the p factor is deleted from the certified form
(planted control 5), so the harness does not test the log p term; inherent
in finite-orbit data, the evidence page already naming (ii)-(iii) unchecked
calculus, and the teeth probes do flip with p; the grade's suggested note on
the evidence page is not applied. (6) Low, reproducibility: `main.py` needs
the repository `tools` package on `PYTHONPATH`, and `tools/__init__.py`
transitively imports the third-party `typer`; confirmed by the reviewer and
the grader; the docstring's runtime claim holds (0.16 s each mode); the
grade's suggested rerun-note addition is not applied.

**Independence.** The reviewer read only the frozen extraction, the named
`tools` files (with line ranges) and the two law pages; opened no claim card,
research page, `evidence/verify/` folder, review or grade; ran no tree-wide
search (one `git diff --stat` against the frozen tree of 2026-09-18T14:25:53Z
restricted to the subject paths, `tools/` and the two law pages, which
printed nothing); received no messages and delegated nothing; the extraction
bytes match the committed files of that date. The preparer's removals were
these: the card body (its Significance, Why a separate claim, Fence, Area
frame, Standing and Roadmap prose) and the front-matter tier were not
supplied, the statement field traveling as `statement.md` with the body's
Conventions paragraph appended; the card had no `evidence/verify/` folder as
of 2026-09-18T14:25:53Z, so nothing was cut from `evidence/`; the L29
statement field was added to the premise files, flagged as an undeclared
proof-cited row, because the proof's (iv) cites L29 while `depends_on` names
only L63, an assignment defect the reviewer disclosed and resolved as terrain
and the grade concurs with (below); the standing rows supplied were the L63
row. The grader verified the cut against the frozen bytes. **Exposure.**
None. The report records no exposure to excluded material, no communication
and no search exposure; the grade records that its content test found nothing
in the report that could only have come from excluded material -- in
particular the report's attacks follow none of the routes the card's excluded
Standing paragraph attributes to an earlier unrecorded review, and its fence
witness goes past what that paragraph describes -- and that no exposure
ruling is needed. The grader was distinct from the author and the reviewer,
was given only the grading assignment, received no messages, delegated
nothing and edited nothing.

**Dependency rows.** As read on 2026-09-18T14:25:53Z: L63 proved, tier 1, no
stale mark (the one standing row supplied); L29 proved, tier 1 (from the
premise file's header; the grader confirmed the row in both the frozen and
the live ledger); L111 proved, tier 0. L63 is the only load-bearing premise,
consumed through its statement's clause (i) (the exact identity and floor,
used on the k_p = 0 branch with the empty product), clause (ii) with its
parenthetical that distinctness holds at every p when the orbit repeats no
value, and the first sentence of clause (iv) (the display rearranged, and the
k_p = 0 outright floor); (iii), the (100)^inf example and (v) are not
consumed; the proof uses nothing beyond what L63's statement states; passes
part (e) at tier 1. L29 is cited in the proof's (iv) as terrain ("consumed
inside L63(ii)") and consumed by no step: the grade concurs that the
direction used is the contrapositive of determinism and that L63(ii) itself
asserts that a divergent orbit repeats no value; `depends_on: [L63]` is
accurate, the extraction's flag is resolved with no omitted consumed row, and
the grade is not conditional on L29's tier. As live at this filing: L63 reads
as on 2026-09-18T14:25:53Z (proved, tier 1, no stale mark), meeting the
grade's condition 4; L29 reads proved, tier 1; `depends_on` stays `[L63]`.

**Reviewed bytes and the repairs.** The L111 folder was byte-identical to its
text of 2026-09-18T14:25:53Z before this filing (unchanged since that date).
At this filing the `statement:` field differs from the reviewed
text by exactly one edit, the grade's condition 1: the (iv) fence sentence,
which read "a word with liminf exactly -1/(6 log 6) is NOT excluded (the
n_0-dependent constant absorbs any fixed offset)", now reads "a word whose
discrepancy stays within a bounded offset of the threshold line,
D_p(w) >= -(1/(6 log 6)) log p - K for some constant K (in particular such a
word with liminf D_p(w)/log p exactly -1/(6 log 6)), is NOT excluded: for
every n_0 with (log n_0 + 1/2)/log 6 >= K the floor (i) is satisfied by
D_p(w) at every p >= 1 (the n_0-dependent constant absorbs any fixed
offset)"; the sentence's closing clause on realizability above the threshold
and every other word of the statement are as reviewed. The wording follows
the grade's suggested text with one change of connective: the grade's
parenthetical "(so liminf D_p(w)/log p = -1/(6 log 6))" is written "(in
particular such a word with liminf D_p(w)/log p exactly -1/(6 log 6))",
because a bounded offset below the line gives liminf D_p(w)/log p >= -1/(6
log 6), not equality (a golden-mean word with bounded discrepancy has liminf
0), and the fence's subject is the threshold words among the bounded-offset
words; the mathematical content the grade specified -- the bounded-offset
hypothesis and the n_0 for which (i) is satisfied at every p -- is as
specified, and no assertion is added. `_proof.md` differs from the reviewed
text by exactly the matching repair of the (iv) fence paragraph: its
conclusion "no word-intrinsic contradiction arises at liminf exactly
-1/(6 log 6) from this bound alone" is replaced by the bounded-offset
implication (for a word with D_p(w) >= -(1/(6 log 6)) log p - K at every
p >= 1 and any n_0 with (log n_0 + 1/2)/log 6 >= K, the right side of (i) is
at most D_p(w) at every p >= 1, so no word-intrinsic contradiction arises for
such a word from this bound alone) and the sentence that the argument says
nothing about a threshold word whose offset below the line is unbounded; the
(iv) extension paragraph and sections (i)-(iii) are as reviewed. The repairs
the grade recommends but does not require (condition 5: the determinism
direction in place of the L29 pointer, "c > 0" in the statement's example, a
note on the evidence page about the log p term, a softening of the reviewer
code's docstring, the `typer` requirement in the rerun note) are not applied;
`evidence/main.py` is the reviewed bytes, and `evidence/_index.md` differs
from the reviewed text only by the `verify/` link row this folder's existence
adds. This filing also changes the card's `desc:` line ("no exclusion at
equality" now "no exclusion within a bounded offset of it"), its body's Fence
paragraph (reconciled to the same scope, with a pointer to the witness), its
Standing paragraph and its Roadmap, all outside the reviewed subject, and adds
this folder; the card's `tier:` line stays 0.

**Legs.** `independent_checks.py` is the reviewer's independent check, filed
unchanged (standard library only; exact integer and Fraction arithmetic in
every certified comparison): C, e^3 > 20 by ((1 + 1/1000)^1000)^3 > 20 and
e^3 < 21 by a series tail bound; A and B, the exact identity
n_p = n_0 3^{k_p}/2^{e_p} P_p at every cut and the floor (i) through it as
n_p^6 * 20 * p >= P_p^6 on every start n_0 <= 3000 to its arrival at 1, on
400-step prefixes of 63728127, 2^100 + 1, 3^80 + 2, 10^60 + 7 and 2^200, and
on the k_p = 0 boundary n_0 = 2^t, p = t; D, the consumed L63(ii) constant's
sanity for k <= 2000 (outside the subject); E, the fence witness -- the
golden-mean property to p = 200000 and the increment argument for all p, the
ratio and offset at p = 10^2 to 10^7, the exact failing cuts for n_0 = 4 and
20 on the necessary form with e^3 < 21, the analytic failing range for
n_0 = 10^6 and 10^100, and the bounded-offset contrast to p = 20000; F, the
realizability bounds behind Finding 4, printed. Its docstring says floats
never enter a pass/fail test; the golden-mean scan of leg E and the contrast
check use float floors, as the report's Limitations disclose, and the all-p
golden-mean property rests on the increment argument, which the grader
re-derived and rechecked with certified Decimal floors; the docstring line is
filed as written. `grader_spotcheck.py` is the grader's spot-check, filed
unchanged from its scratch copy (standard library only): the real display in
80-digit Decimal against the integer certified form on 2012 boundary tuples
where the certified form holds and 1988 where the necessary form with an
upper bound of e^3 fails; the k_p = 0 branch equivalence for all n_0 < 300
and p < 40 plus three large n_0; the fence witness recomputed from scratch
with certified 80-digit floors to p = 50000, its increment bracket, its
analytic envelope and offset, the failure of the real display at n_0 = 4,
p = 1000 (gap -0.1575) and of the necessary integer form with
UB = (27183/10000)^3, the onset of the sufficient failing condition at
p >= 11143 and four later cuts, and the bounded-offset contrast to p = 5000;
and the exact equality n_0 = 2^t, p = t. Neither reads a repository file, so
no path maintenance was needed; each runs from anywhere:

```sh
python3 -u wiki/theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/independent_checks.py
python3 wiki/theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/grader_spotcheck.py
```

`independent_checks.py` ends `ALL CHECKS PASS` and exits 0 iff every check
passes; `grader_spotcheck.py` ends `ALL CHECKS PASS` and exits 0 iff every
check passes. At this filing both ran from the repository root with the
repository's `.venv` (Python 3.12) and exited 0 (about 17 s and about 8 s;
the report measured about 55 s and the grade 63 s and about 30 s on the
review machine), printing the figures the report and the grade quote (212070
cuts with k_p >= 1 and 2993 with k_p = 0; the bracket 0.0400 < alpha =
0.3869; n_0 = 4 failing at p = 1000 with k_p = 385 and n_0 = 20 at p = 10^7
with k_p = 3868524; the gap -0.1575 and the offset -1.2103 at n_0 = 4,
p = 1000). The author evidence, run from the repository root as

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 wiki/theory/wall/drift/L111_superlog_crash_exclusion/evidence/main.py --quick
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 wiki/theory/wall/drift/L111_superlog_crash_exclusion/evidence/main.py
```

exited 0 in both modes at this filing (`ALL CHECKS PASS (12 checks)` and
`ALL CHECKS PASS (18 checks)`), as on 2026-09-18T14:25:53Z; `tools` must be
importable, which needs the repository root on `PYTHONPATH` and the
repository's environment (`tools/__init__.py` imports `typer`, Finding 6).
The five planted controls are filed under
[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/planted/_index|planted/]]
as the full mutated copies the reviewer ran, each the frozen
`evidence/main.py` with one line changed (shown by `diff` against the
retained copy `evidence/assets/frozen_subject/collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/main.py`,
the text of 2026-09-18T14:25:53Z), run from the repository
root with the same `PYTHONPATH=.` line and `--quick`; at this filing
`c1_lb21.py`, `c2_repeat.py`, `c3_no_n0.py` and `c4_k0_branch.py` exited 1,
each failing exactly the leg the report names, and `c5_no_p.py` exited 0
with all 12 checks passing, as the report (attack 10, Finding 5) and the
grade record.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as of 2026-09-18T14:25:53Z
under the full report contract: restatement, a checklist with every mode and
pattern given a verdict (the Collatz-specific 2-adic conjugacy mode
included), three re-derived weakest steps (the k_p = 0 branch of (i), the
passage from (i) to the exclusion in (ii), the (iv) extension), the strongest
attack (the fence sentence, which established a statement-precision defect
with an explicit witness and not a disproof), the dependency reading, and
eleven attacks with runnable checks and planted controls. The grade's PASS on
a verdict of refutation-failed is the tier-1 acceptance of the statement
field as reviewed, clauses (i)-(iv) with the fence sentence read in its
coherent narrower (bounded-offset) sense; the card does not take that tier
for the repaired statement (Standing at this filing, above). It does not
review L63 or L29; its computational horizons are as the report's Limitations
state (the witness's exclusion exact for n_0 = 4 and 20 and analytic beyond,
the all-p content resting on the re-derived arguments); and it asserts no
tier 2.

**Filing edits.** `report.md` is the reviewer's text with wiki front matter
prepended; `grade.md` carried its own front matter, kept as written. Inside
the report's Subject block, the review worktree is named neutrally ("a
read-only worktree at that revision"), the extraction folder is described
("a frozen extraction folder in scratch, not filed") instead of located, and
the reviewer code item names `independent_checks.py` and `planted/` in this
folder in place of the reviewer's scratch path; in attack 10 the planted
copies are located under `planted/` here; in the Evidence rerun section the
author rerun lines are rewritten to run from the repository root with
`PYTHONPATH=.` against the committed `evidence/main.py` (byte-identical to
the extraction's copy the review ran) and the reviewer code and planted
control rerun lines to this folder's paths, the recorded exit codes,
outputs and timings as written; in the Independence section the writes
sentence names the review's scratch folder generically. Inside the grade,
the Report graded item names `report.md`, `independent_checks.py` and
`planted/` in this folder and drops the grader's sentence anticipating that
the report would land beside the grade at filing; the Subject item names the
review worktree neutrally and describes the extraction folder instead of
locating it; the grader's code item names `grader_spotcheck.py` here in
place of its scratch subfolder; and the Dependencies section names the live
checkout without its machine-local path. The grade's contract check cites
the report by line numbers; those count the report as graded, before the
seventeen lines of front matter (sixteen lines and a blank) were prepended,
the Subject item's path maintenance took two lines and the rerun blocks were
rewrapped, so each now sits fifteen to nineteen lines lower (the heading
moved from line 1 to line 18, the Subject heading from line 9 to line 26).
No mathematical sentence, count, finding, verdict or condition changed.
`independent_checks.py`, `grader_spotcheck.py` and the five planted copies
are filed unchanged. Not retained: the extraction folder (the subject is the
named paths as they stood on 2026-09-18T14:25:53Z; no copy of that date is
retained). Path maintenance after filing: the planted controls' `diff`
reconstruction, here and on the `planted/` page, reads the retained copy of
`evidence/main.py` under `evidence/assets/frozen_subject/` in place of the
committed `evidence/main.py`, which drops leg 3; no control, check or verdict
changed. Reviewer and grader are identified by role and model only.
