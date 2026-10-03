---
name: theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2
desc: |
  Independent refutation-charge whole-claim review of L521 as of
  2026-09-18T23:06:10Z, the statement as repaired after
  2026-09-18T14:25:53Z: the reviewer's report (verdict
  refutation-failed; ten findings, none load-bearing) with two
  independent programs and nine planted controls filed as diffs, the
  grader's check program and grade (PASS; tier 1 asserted, the
  acceptance L521's tier 1 cites; no tier 2); both by
  fresh-context sessions named by role and model; outputs captured at
  filing.
tags: []
sources: []
created: 2026-09-19T01:30:00Z
updated: 2026-10-03T01:41:48Z
---

# theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/_index|..]]

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/attacks.out|attacks.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/attacks.py|attacks.py]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/grade|grade]]: Grade of the L521 refutation-charge whole-claim review of 2026-09-18 by
a separately spawned fresh-context session (Claude Fable 5.1): contract
and independence checks with the content test, extraction fidelity,
the load-bearing steps re-derived by hand and by the grader's own
exact-arithmetic program, reruns of the author evidence, the reviewer's
code and the planted controls; grade PASS, verdict refutation-failed
accepted, tier 1 asserted with filing conditions.

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/grader_check.out|grader_check.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/grader_check.py|grader_check.py]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/planted/_index|planted/]]: The planted controls of the L521 refutation-charge review of 2026-09-18:
nine one-edit copies of the frozen evidence/main.py filed as unified
diffs, each beside its quick-mode output, plus the quick-mode log of the
unmodified copy (planted_base); seven trip the leg they target (exit 1),
and the two left-side exponent swaps stay green (exit 0) because the
swapped inequalities hold on every funded pair, as the report and the
grade prove.

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/report|report]]: Refutation-charge whole-claim review of L521 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): eleven attacks
on the LOCK, the IDENTITY, clauses (a)-(e), [d1], [d2], the necessity
witness and the map bracket, with two independent programs (10,300
random windows in exact arithmetic; an exhaustive exponent-swap search
over 4,498,500 funded pairs) and nine planted controls; ten findings,
none load-bearing; verdict refutation-failed.

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/swap_search.out|swap_search.out]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/swap_search.py|swap_search.py]]: ...

***

**Subject.** L521 as of 2026-09-18T23:06:10Z, read from a frozen extraction
of these paths, so that the card body was not read: the `statement:` field
of `collatz/theory/g1_tower/L521_lock_pinch_package/_index.md` (the card has
no Conventions or Scope paragraph; the statement carries its own Setting
sentence, NOT-claimed block and map bracket; `depends_on: [L29, L63]`);
`_proof.md`; `evidence/_index.md` in the standard extraction cut, with the
`verify/` sentence recounting the earlier review removed; `evidence/main.py`;
the `statement:` fields of the two premises,
`collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md` and
`collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md` (as
`premises/L29_statement.md` and `premises/L63_statement.md`); and the L29
and L63 rows of `collatz/standing.md` as of 2026-09-18T23:06:10Z (as
`standing_rows.md`). Beyond the extraction the reviewer read, in a read-only
worktree at that revision, `wiki/verification.md` in full, the Tiers section
of `wiki/anatomy.md`, and, to run the evidence, `tools/core/harness.py` and
the import lines of `tools/__init__.py` with a name listing of `tools/`. The
grader confirmed that the worktree resolves to that commit with a clean
status, that the extraction's `_proof.md` and `evidence/main.py` are
byte-identical to the files at that revision, that the extracted statement
equals the card's `statement:` field line for line, that the extraction's
`evidence/_index.md` carries the standard cut, and that the standing rows
match `collatz/standing.md` as of 2026-09-18T23:06:10Z. The extraction is
not retained; the subject is the named paths as they stood on that date.
The statement reviewed is the repaired statement the card has carried since
the filing of `refutation_review/` beside this folder ([d1] with the
minimality hypothesis and the three label repairs that record's grade named),
which that record left unwarranted at any tier; the earlier record already
sat under `evidence/verify/` as of 2026-09-18T23:06:10Z, outside the
reviewer's read set.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran eleven attacks and returned **refutation-failed**:
"No real defect survives: every display in (a), (b), (d), (e) and the map
bracket is re-derived and holds; the consumed premises are used within
their statements and stand proved at tier 1; the evidence reruns green in
both modes with its frozen counts and fails on planted defects." The eleven
attacks: the LP0 certificates with what each certifies (attack 1); the LOCK with
its equality set and C_s >= 0 (attack 2); the IDENTITY, (a) and (e) on random
windows including even starts, N in {0, 1} and windows through the trivial
cycle, with the control B = minimum + 2 breaking (a) (attack 3); the (d)
39-pinch and drop bound on funded windows, the drop bound checked exactly as
b^13 2^5 >= a^8 2^{5 v(a)} with slack 0 at a = b only (attack 4); D3 attainment
and the pd machinery by a forward search with a certified stop against the
author's backward bracket (attack 5); the necessity witness 2^20 - 1 (attack 6);
(e)'s asymptotic glosses on the trivial cycle and a one-step window (attack 7);
the L63(ii) transfer on repeat-free windows (attack 8); the author evidence in
both modes (attack 9); ten planted controls (attack 10); and reading attacks on
quantifier ranges, N = 0 and O = 0 windows, even x_s, x_s = 1, the pd-endpoint
hypothesis, the Route 2 anchor, the necessity sentence's eps range, (c)'s
vocabulary and the C-to-T transfer of L29(i) and L63(ii) (attack 11). Three
weakest steps re-derived: Route 1's use of L63(ii) with the C-to-T transfer made
explicit, Route 2's transfer back to the original anchor by an eps shift, and
(d)'s drop bound with no case split. The two programs: `attacks.py` (standard
library only; its legs A0 to A7 are attacks 1 to 8; 10,300 random windows, 7,142
funded and 9,338 unfunded random windows, 1,972 orbit points, the witness's
O = 128 with first index of 1 at 117 and density 0.50015 at N = 20000, the (e)
bound / N = 0.7925 from x_s = 1 at N = 4000) and `swap_search.py` (the
exhaustive search of the three exponent-swap readings on 4,498,500 funded pairs
s, k < 3000 behind attack 10's swap census and Finding 2). Ten findings, none
load-bearing (below); the report closes: "No finding is a counterexample to any
display or a gap in a load-bearing step." The grader (separately spawned
fresh-context session, Claude Fable 5.1, distinct from author and reviewer;
`grade.md`) found every contract part present under an identifiable heading, ran
the content test for independence (below), confirmed the extraction against the
frozen revision, re-derived by hand the IDENTITY, (a), (b) by both routes with
the C-to-T transfer, (d) with its drop bound and [d1]'s minimality step, (e)
with the forcing sentence's sustained reading, the map bracket's D3 attainment,
and Findings 1 and 2, reran the author evidence in both modes, `attacks.py`,
`swap_search.py` and the ten planted copies with the outcomes the report states,
ran its own program `grader_check.py` on routes different from the author's and
the reviewer's (below), checked the dependency rows in the live ledger, and
graded the report **PASS**: "The report meets the contract in every part, its
independence record is clean under the content test, and its verdict is
warranted by what I checked myself: every display of the frozen statement
re-derives, the evidence reruns green in both modes with its frozen counts, and
no finding is a counterexample to a stated display or a gap in a load-bearing
step." Tier asserted: 1, in the grader's words: "Under the tier law
(`wiki/anatomy.md` 'Tiers') and the verification contract
(`wiki/verification.md`, 'Independence and the assignment'), a PASS grade on a
refutation-charge whole-claim review whose verdict is refutation-failed is the
tier-1 acceptance. This grade is that acceptance for the statement bytes of L521
as of 2026-09-18T23:06:10Z. The card records tier 1 citing this grade and
asserts none of its own." No tier 2 is asserted: L521 has no Lean declaration,
and the grade calls the review "not a fidelity audit". On the prior record the
grade says: "The card's current Standing characterizes the prior cycle's record
(`refutation_review`: verdict refuted-as-stated on [d1] alone, grade
PASS, no tier asserted); I read that record's `grade.md` and the
characterization is accurate. The new Standing text must quote this grade with
the same fidelity."

**Findings.** Ten, as the report numbers them, each marked "Load-bearing:
no"; the grade's class follows each. (1) Minor, evidence only: LP0's third
certificate is mislabeled (`evidence/main.py` lines 12-14 and 190-196);
372^24 < 2^39 123^24 certifies delta*_41 > 8/13, not "delta*_41 < 1/L3",
the labeled fact being the trivial 124 > 123, proved in the proof for
every B. Grade: an evidence-label defect, confirmed by derivation
(372/123 = 124/41); the statement never cites this certificate. (2) Minor,
evidence only: the docstring's failing input for LP5 (`main.py` lines
56-57, "swapping the 39-pinch exponents (24, 15) -> (15, 24)") is a failing
input in one of its three readings only -- the left-side swap and the
both-sides swap leave LP5 passing (0 failures on 4,498,500 funded pairs),
the right-side swap fails (11 failures, all s = k = 2^t - 1); dropping the
funding filter is a clean failing input (8,571 violations among
s, k < 300). Grade: an evidence-label defect, confirmed by proof. (3)
Minor: (e)'s asymptotic glosses ("rate <= L3 - 1 + o(1)", "strictly
tighter at scale", the forcing sentence's o(1)) carry the unstated
hypothesis (C_s + eta~_N)/N -> 0, i.e. eta~_N = o(N), which holds on
divergent orbits by L63(ii) (and linear depth growth itself forces
divergence via v(x) <= log2(x + 1) and L29(i)) but which the proof of (e)
never says; on the trivial cycle from x_s = 1 the (e) bound at N = 4000 is
0.7925 N against the pd cap 0.667 N, so "strictly tighter at scale" is
false there as a comparison of bounds; the integer and log displays are
unconditional and correct. Grade: a precision defect to disclose and
repair, not a counterexample to the frozen statement; "The hypothesis the
o(1) needs is supplied by the growth hypothesis itself; the proof should
say so." (4) Minor: the forcing sentence "LINEAR depth growth at rate
rho > 0 forces sustained density >= (1 + rho)/L3" is true only in its
"sustained" (asymptotic) reading; per window it fails (x_s = 2, N = 1:
Delta v = 1 at density 0 < 1.26; the display holds with equality via
C_s = 2); the statement's word "sustained" carries the correct reading.
Grade: a precision defect, the same class as Finding 3. (5) Minor: [d2]'s
gloss "linear in the START'S log-value" describes only the C_s term; the
eta~_N term is not controlled by the start (on the trivial cycle from
x_s = 1, C_s = 0, every even N is a funded eps-dip for eps < 1/L3 - 1/2 and
the bound is carried entirely by eta~_N); on divergent orbits
eta~_N = O(log N) and the gloss is accurate; the display is correct. Grade:
a precision defect, the same class. (6) Minor, wording: Route 2's display
in the statement writes x_s for the re-anchored start ("past the last odd
point < B ... N <= (log2 x_s)/(...)"), correct only with x_s the value at
the shifted anchor; the proof makes this explicit and transfers back by an
eps shift, correctly. Grade: wording. (7) Minor, presentation: (c) uses
undefined vocabulary ("linear-rate tower", "density-deficient anchored
subsequences", "DEEP-TOP"); its auditable content is (b) plus
liminf_N O/N >= 1/L3 from every anchor on a divergent orbit, both of which
follow. Grade: wording. (8) Note: the "pd-endpoint" hypothesis in (d) is
unused; the 39-pinch, the R_M floor and the drop bound follow from funding
and the LOCK alone, and [d2] correctly drops it; the stated claim is weaker
than what is proved, not wrong. Grade: a weaker-than-proved hypothesis. (9)
Note: LP5's anchored leg is not literally [d1] (it anchors at the pd time
of minimal Phi_pd within the capped window of the first 1,201 points, not
among the orbit's pd times, and its `phi_pd_ge` check is tautological by
construction); the floor check that follows is a valid instance of the
same argument; the proof's Route 1 parenthetical ("the odd points are
eventually large") names a weaker mechanism than the cited packing bound.
Grade: a disclosed evidence-coverage note. (10) Note, disclosed: evidence
coverage of (b) and (c) -- no divergent orbit is available to sample; LP4
certifies only the exact dip arithmetic, the necessity witness and a fence
consistent with (a); (b)'s finiteness rests on the proof (L29(i),
L63(ii)), not on the evidence, and the evidence says so. Grade: a disclosed
evidence-coverage note. The grade's ruling on the set, verbatim: "Findings
1 and 2 are evidence-label defects; the statement cites neither. Findings
3, 4 and 5 concern asymptotic glosses ("+ o(1)", "strictly tighter at
scale", "sustained", "linear in the START'S log-value") that hold in the
reading the statement's own qualifiers give them and fail only in a
per-window or bounded-orbit reading in which the quantity they describe (a
depth-growth rate) is not the object of the clause; the displays they
follow are unconditional and exact. This is the same class the prior
cycle's grade treated as an integrator wording item (its finding 7), and I
treat it the same way: a precision defect to disclose and repair, not a
counterexample to the frozen statement. Findings 6 and 7 are wording; 8 is
a weaker-than-proved hypothesis; 9 and 10 are disclosed evidence-coverage
notes. The verdict refutation-failed is warranted." None is applied at
this filing: each stands on the card's Roadmap as an edit to reviewed bytes
to be disclosed when made, per the grade's third condition, the two
evidence-only repairs (the LP0 label and the LP5 failing-input sentence)
included, so that `evidence/main.py` stays the reviewed bytes; the
statement and proof wording items are governed by the frozen-statement
rule (`wiki/verification.md`, Grading and claim standing). Five of the ten
recur from the prior cycle's Roadmap in substance (the grade's content test
below); five are new (Findings 2, 5, 6, 8 and 9).

**Independence.** The reviewer disclosed a fresh context with only the
assignment text, the extraction folder, the two law pages and the shared
package's two files; no messages received or sent; no delegation; no other
sessions; no search of the tree; the frozen subject unchanged for the
duration (the worktree held the repository as it stood on
2026-09-18T23:06:10Z with a clean status, and the extraction files carry
that revision's identity in their headers); the only commands
run outside the extraction `git rev-parse HEAD` and `git status` in the
worktree, an `ls`/`grep` inside `tools/` for the two imported names, and
the evidence reruns; nothing written under the worktree or the repository.
"No excluded communication or search exposure occurred." The grader, who
as the non-blind grader read the card's Standing and Roadmap text and the
prior record `refutation_review/` (its `grade.md` for the
fidelity of the card's characterization), compared the report against that
excluded material by the content test: five of the ten findings (the LP0
label, the (e) glosses, (c)'s vocabulary, LP4 as data) coincide in
substance with items the prior cycle left on the Roadmap, but each is read
directly off the extraction and the reviewer's witnesses differ from the
prior cycle's (x_s = 2, N = 1 against the forcing sentence where the prior
cycle used 14 -> 7; x_s = 1, N = 4000 for the at-scale comparison, which
the prior cycle did not compute); five findings are new. The ruling,
verbatim: "Nothing in the report could only have come from excluded
material, and the attack directions (random windows through the trivial
cycle, forward D3 with a certified stop, the exhaustive swap search) are
not the prior cycle's. No exposure occurred and none is disclosed. The
review qualifies as independent." No materiality ruling was needed. The
report discloses that `typer` is an undeclared transitive dependency of
`tools` that the rerun needs importable (0.27.0 in the reviewer's
interpreter; 0.27.2 in the repository `.venv` at this filing).
Interpreter at review and grading: `python3` 3.13.12 with `PYTHONPATH` at
the read-only worktree, `PYTHONDONTWRITEBYTECODE=1`, the evidence run from
a scratch copy of the frozen `main.py`. Reviewer and grader are identified
by role and model only.

**Dependency rows.** `depends_on: [L29, L63]`; the proof cites exactly
these two and no other claim (the string L3 is the constant log2 3), both
declared. Consumed clauses: L29(i) only (the positive-integer dichotomy:
unbounded implies n_k -> infinity with pairwise distinct values),
load-bearing for (b) Route 2 directly and for (b) Route 1 through L63(ii)'s
distinctness hypothesis, and implicitly for (e)'s asymptotic glosses; and
L63(ii) only (the packing cap E_p <= 1/2 + (1/6) log k_p under pairwise
distinct odd-step values), load-bearing for (b) Route 1 and for the
finiteness reading of the explicit bound, and implicitly for (e)'s o(1).
Both premises are stated for the map C while the claim is about T;
reviewer and grader each re-derived the elementary transfer (an odd T-step
is an odd C-step at the same value followed by one halving, an even T-step
one halving, so the first N + O C-steps from x_s have exactly the window's
odd points as their odd steps), and the grader's G1 checks it on the map C
itself. L63(i) is context (G1 confirms it is the IDENTITY as exact
rationals); L29(ii)-(iv) and L63(iii)-(v) are not consumed; no undeclared
claim is cited; (a), (d) and (e)'s displays are premise-free. As read by the
report from `standing_rows.md` as of 2026-09-18T23:06:10Z: L29 wall, proved,
tier 1, no stale mark; L63 wall, proved, tier 1, no stale mark. As read by the
grader in the live ledger as of 2026-09-19T00:15:11Z (one commit past the tree
of 2026-09-18T23:06:10Z): both rows the same, and neither premise's card
changed. As read at this filing, the live ledger as of 2026-09-19T01:21:48Z (the
tip this filing branches from) and again in the ledger regenerated at this
landing: L29 proved, tier 1, no stale mark, its record retained at
`collatz/theory/wall/foundations/L29_divergence_dichotomy/evidence/verify/refutation_review/`;
L63 proved, tier 1, no stale mark, its record retained at
`collatz/theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/`;
both with `depends_on: []`, so there is no cycle; between the trees as they
stood on 2026-09-18T23:06:10Z and on 2026-09-19T01:21:48Z both premise card
folders, the L521 folder, `collatz/standing.md` and `wiki/anatomy.md` were
unchanged (`collatz/lemmas.md` differed at the L68 row only; under `tools/` a
docstring in `tools/core/files.py` and three lines of `tools/README.md`, no
code the evidence runs). The grade's second condition, both premises at
`proved`, tier at least 1, no stale mark at the filing commit, is met, as of
2026-09-19T01:21:48Z and in the ledger regenerated at this landing; nothing is
pending. This filing sets L521's row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L521
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no
tier of its own, and this filing supplies none. The acceptance covers the
statement bytes as of 2026-09-18T23:06:10Z, which are the current bytes. It
rests on L29(i) and L63(ii) at tier 1 with no stale mark, and the grade is
written conditional on those rows (its second condition), so the sentence
of `wiki/verification.md` "Grading and claim standing" applies: if a
load-bearing premise later falls to tier 0 for want of a retained record
rather than by refutation, the acceptance stays in force and the card
discloses the premise's live standing, the grade being governed by its
condition; a refutation of L29(i) or L63(ii) would make L521 stale. The
prior record `refutation_review/` stays as filed and is history
by revision: its verdict refuted-as-stated on the [d1] frozen on
2026-09-18T14:25:53Z, its grade PASS with no tier asserted, the repair it
specified made at its filing and reviewed here; the grader read its grade
and found the card's characterization accurate. The acceptance is recorded
here at filing by the integrator, distinct from the author, the reviewer
and the grader, against the ledger regenerated at this landing; the author
records nothing. The grade's five conditions are met as follows. Condition
1 (file the record durably): the report, the grade, `attacks.py`,
`swap_search.py`, `grader_check.py`, the nine planted controls as diffs
with the unmodified copy's log, and the captured output of every run are
filed here, identified by date (2026-09-18T23:06:10Z) and
repository-relative paths; the condition's "ten `planted_*.py` controls"
and "captured outputs of each run" describe the record before filing and
are met as the Planted controls and Legs paragraphs describe; no
verdict-bearing content was removed, and no name of a seat, session or
harness was present to drop. Condition 2 (live-ledger check): met as the
Dependency rows paragraph states. Condition 3 (card standing): the card's
Standing records tier 1 citing this grade, names the reviewer and grader by
role and model only, asserts no tier of its own, discloses the ten findings
with their severities and the grade's classes, and states that the
acceptance covers the statement bytes as of 2026-09-18T23:06:10Z; no repair
the findings invite is made at this filing, each standing on the Roadmap as
an edit to reviewed bytes to be disclosed when made. Condition 4
(consumers): L308, L309 and L305 read (a), (b), (c), [d2], (e) and (d)'s
floor, all of which survived; no consumer reassessment follows, and the
card's consumer paragraph says so. Condition 5 (the grader's footprint):
nothing of the grader's is filed beyond `grade.md` and `grader_check.py`;
its scratch copy of the frozen evidence and its two copies of the statement
field (identical to each other and to the card's field) are not retained,
the subject being the named paths as they stood on 2026-09-18T23:06:10Z.

**Reviewed bytes.** The `statement:` field, `_proof.md`, `evidence/_index.md`
and `evidence/main.py` are the reviewed bytes: the L521 folder was unchanged
between the trees as they stood on 2026-09-18T23:06:10Z and on
2026-09-19T01:21:48Z, before this filing. This filing changes the card's
`tier:` line (0 to 1), its `updated:` stamp and its body (Standing and
Roadmap), adds this folder and its `planted/` page, rewrites the desc and
prose of `evidence/verify/_index.md`, and regenerates the `verify/` row and
stamp of `evidence/_index.md`; no mathematical text changed, and the
statement field, `_proof.md`, `evidence/_index.md` outside its generated
`verify/` row and `evidence/main.py` are byte-identical to their text of
2026-09-18T23:06:10Z (and still so on 2026-10-02). The repairs
the findings invite are not made: the LP0 label and the LP5 failing-input
sentence in `evidence/main.py` (evidence-only, which the grade permits
without touching the statement), the o(1) hypothesis in (e) and the proof,
the [d2] gloss and Route 2's anchor value (statement or proof wording), and
the rest of the Findings paragraph each stand on the card's Roadmap as an
edit to reviewed bytes to be disclosed when made. Under the
frozen-statement rule (`wiki/verification.md`, Grading and claim standing)
a change to the `statement:` field makes the repaired statement a new
frozen subject this record does not warrant, while a correction confined
to reviewed bytes outside that field, made as the grade specifies and
disclosed on the card as the place where the current text differs from the
reviewed text, leaves the acceptance in force.

**Legs.** `attacks.py` is the reviewer's independent program (standard
library only; no path, no file I/O, no `tools` import; seeded random
windows; exact integer arithmetic in every verdict path): A0 the LP0
certificates with what each certifies; A1 the LOCK, C_s >= 0 and the
equality cases on 1..2^17; A2 the IDENTITY, (a) and (e) on 10,300 random
windows including even starts, N in {0, 1} and the trivial cycle, with the
B = minimum + 2 control; A3 the (d) 39-pinch and exact drop bound on 7,142
funded random windows (9,338 unfunded skipped) with the sharpness probe
from 2^t - 1; A4 D3 attainment by forward search with a certified stop
against the backward bracket on 1,972 orbit points, pd(1), not pd(2), and
3 Delta v <= 2N from pd anchors; A5 the necessity witness 2^20 - 1; A6
(e)'s glosses on the trivial cycle and the one-step window 2 -> 1; A7
eta~_N against the L63(ii) packing bound on repeat-free windows. It prints
21 `[ok]` lines with their figures and ends `no reviewer check failed []`;
exit 0 means no reviewer check failed. `swap_search.py` is the reviewer's
exhaustive search of the three exponent-swap readings of the LP5 pinch on
funded pairs s, k < 3000 (standard library only; exit 0 always, its content
the printed counts):
`funded pairs searched: 4498500 | both-swap fails: 0 | rhs-swap fails: 11 | lhs-swap fails: 0`
and `unfunded pairs (s,k < 300) violating the pinch: 8571`, after the first
three right-side failures at s = k = 1, 3, 7. `grader_check.py` is the
grader's own program (standard library only; exact arithmetic; routes
different from the author's and the reviewer's): G1 runs the charter map C
itself on 300 random windows up to 2^50 and confirms
C^{N+O}(x_s) = x_{s+N}, that the odd C-steps are the odd T-points in order,
e_p = N, and that L63(i)'s identity is the IDENTITY as exact rationals; G2
checks Route 1's display as an integer inequality on 3,311 actual dip
prefixes of five orbits at eps = 1/10, 1/16, 1/100; G3 checks the (d) chain
link by link on 10,018 funded pairs among 20,000 random pairs up to 2^60
plus the engineered 2^t - 1 pairs, with the drop-bound equality at
a = b = 1 only; G4 confirms the swap analysis of Finding 2 on the same
pairs and the right-side failure at 2^t - 1 for t = 1..39; G5 recounts the
necessity witness through the C-orbit; G6 checks Route 2's display on the
orbit of 27's >= 3 prefix at eps = 1/10, B = 3. It prints 13 `[ok]` lines
and ends `no grader check failed []`; exit 0 means no grader check failed.
From the repository root, with `E` the evidence folder and `W` this folder:

```sh
E=collatz/theory/g1_tower/L521_lock_pinch_package/evidence
W=$E/verify/refutation_review_2
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $E/main.py --quick
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $E/main.py
python3 $W/attacks.py
python3 $W/swap_search.py
python3 $W/grader_check.py
```

The author evidence ends `ALL CHECKS PASS (9 checks)`, exit 0, in both modes,
full mode printing the frozen counts 20,325 (LP3), 17,362 funded of 45,514 pd
pairs and 6,458 anchored (LP5), 30,000 (LP6) and 420 (LP7). At this filing every
line above ran as written from the repository root, `python3` resolving to the
repository `.venv` interpreter (Python 3.12.13, typer 0.27.2), with
`PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH=.` on every leg, and gave these
results: the evidence exit 0 in both modes, 15 to 21 seconds each here across
three runs (the report and the grade measured about 5 to 6 seconds);
`attacks.py` exit 0, under a second (as the report says); `swap_search.py`
exit 0, 18 seconds (the grade measured 14.5); `grader_check.py` exit 0, 202
seconds here (the grade states no runtime; about 100 seconds at preparation).
`attacks.out`, `swap_search.out` and `grader_check.out` are the outputs of those
legs captured at this filing from these runs; the reviewer and the grader
recorded no output files, the captures made at preparation (under Python 3.13.12
with `PYTHONPATH` at the read-only worktree) were byte-identical to these and
were replaced by them; they show what the legs print and carry no weight of
their own. Nothing else of the grader's is filed beyond `grade.md` and
`grader_check.py`.

**Planted controls.** The ten controls of the report's attack 10 are filed
on [[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/planted/_index|the
planted/ page]]: nine as unified diffs `planted_<name>.patch` against the
frozen `evidence/main.py` as of 2026-09-18T23:06:10Z (headers
`--- evidence/main.py` and `+++ planted/planted_<name>.py`), each beside
its quick-mode output `planted_<name>.out`, and the tenth, `planted_base`,
as its quick-mode output alone, being byte-identical to the frozen program
(the grade checked this) and so having no diff; the grade's first condition
names "the ten `planted_*.py` controls" and is met in this form. That page
tables each edit by line of the frozen `main.py` and its outcome.
Reconstruction, from the repository root into a scratch folder outside the
tree (the program reads nothing from its own location; the committed
`main.py` is the frozen program, byte-identical to its text of
2026-09-18T23:06:10Z on 2026-10-02):

```sh
E=collatz/theory/g1_tower/L521_lock_pinch_package/evidence
W=$E/verify/refutation_review_2
cp $E/main.py <scratch>/main.py
patch -o <scratch>/planted_<name>.py <scratch>/main.py $W/planted/planted_<name>.patch
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 <scratch>/planted_<name>.py --quick; echo "planted_<name> exit $?"
```

At this filing every patch applied cleanly and every reconstructed copy
and the frozen program ran by these lines under the repository `.venv`
with the outcomes of the grade's table, exactly: `planted_base` exit 0
(9 checks pass); `planted_identity` exit 1 (`FAILURES (2 of 9 checks)`:
LP2, LP6); `planted_lp3b` exit 1 (LP3); `planted_lp4` exit 1 (LP4);
`planted_lp6` exit 1 (LP6); `planted_lp7` exit 1 (LP7); `planted_unfunded`
exit 1 (LP5, "16013 funded of 16013 pd pairs"); `planted_swap_rhs` exit 1
(LP5); `planted_swap` exit 0 and `planted_swap_both` exit 0 (Finding 2:
the left-side and both-sides swapped inequalities hold on every funded
pair); 14 to 20 seconds each here. The ten `.out` files are the outputs
captured at this filing from these runs, byte-identical to the captures
made at preparation (the reviewer recorded none); they carry no weight of
their own. The reviewer's copies were checked byte-identical to the
reconstructions at preparation, the diffs having been made from them.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement field (with its Setting sentence, NOT-claimed block
and map bracket), the proof and the author evidence as written on
2026-09-18T23:06:10Z, under the full report contract: restatement of every
clause, a checklist with every canonical mode and named pattern given a
verdict, three re-derived weakest steps, the strongest attack (adversarial
windows on (d) and (e): even starts, N = 0 and N = 1, the trivial cycle,
starts 2^t - 1 where the LOCK is tight, funded pairs with the 39-pinch
tightest; it failed because the displays are one-line consequences of an
exact telescoping identity and an exact divisibility bound), the dependency
reading, and eleven attacks with runnable legs and planted controls, on a
read set that excluded the card body, every research page, every prior
report and grade and every `evidence/verify/` folder. The acceptance is of
the whole statement: the LOCK and the IDENTITY, (a), (b) with both routes
and the necessity witness, (c), (d) with [d1] and [d2], (e), the
NOT-claimed block and the map bracket. All machine legs are finite (the
battery of 505 windows, random windows with starts up to 2^40 and 2^60, the
exhaustive swap search below 3000); the all-orbit content of (a), (b), (d)
and (e) rests on the proof, re-derived in the report's part (c) and the
grade's section 3, and (b)'s finiteness on the two tier-1 premises, no
divergent orbit existing to sample (Finding 10). The asymptotic glosses of
(e) and [d2] are accepted in the reading the statement's own qualifiers
give them (Findings 3, 4, 5), and the grade asks that the proof name the
hypothesis they use; the findings and the repairs they invite are recorded
on the card's Roadmap and not applied. The review does not assess the
card's Standing or Roadmap text, the research collections that read the
package, or the consumers L308, L309 and L305, which the grade's fourth
condition reassesses by what they read (all surviving clauses). Tier 2 is
not in reach: no Lean declaration exists for L521.

**Filing edits.** `report.md` is the reviewer's text with wiki front matter
prepended at filing, its `title` its own heading. `grade.md` arrived with
wiki front matter written by the grader (its `name` matching this folder,
its `title` its own heading, `created` and `updated` stamps); it is kept as
the grader wrote it except that its `desc` was shortened at filing to the
wiki's 500-character rule, dropping no claim of the grade. Inside the
report's Subject block, paths outside the repository change and nothing
else: the extraction item describes the extraction folder ("a frozen
extraction folder in scratch outside the repository, not filed") in place
of its path; the law-pages item names the read-only worktree by its
revision in place of its path; the code-location item names this folder in
place of the reviewer's scratch `work/` folder, saying where the code sat
at review time, and its `planted_*.py` item gains a sentence saying the
controls are filed as `planted/<name>.patch` beside `planted/<name>.out`
and that `planted_base` has no diff (the reviewer's description of the
controls is kept); the author-evidence rerun line is written from the
repository root with `PYTHONPATH=.` and the evidence's repository path,
saying how it ran at review time (from the extraction's `evidence/` copy
with `PYTHONPATH` at the read-only worktree), the interpreter sentence
unchanged; and the Independence bullet on writes and the closing
Independence facts name the reviewer's scratch folder neutrally in place
of its path. Inside the grade, the Report graded item names `report.md` in
this folder and places the reviewer's scratch copy at grading time, with
the leg names bare and the planted copies located as `planted/<name>.patch`;
the Subject item names the review worktree neutrally ("a read-only worktree
at that revision"); and the section 3 sentence on the grader's own program
says "filed beside this grade; at grading time kept in a `grader_work/`
folder beside it" in place of locating that folder, its first lines
reflowed (whitespace only). The grade's fifth condition keeps the
`grader_work/` name the grader wrote (historical, no path), and its first
condition's "ten `planted_*.py` controls" and "captured outputs of each
run" describe the record before filing and are met as this page describes.
The report's Subject item still describes the controls as `planted_*.py`
copies "run as the evidence is run", which is how the reviewer made them;
the files sit here as diffs. No count, finding, verdict, condition or
mathematical sentence changed, and the reviewer's and the grader's
spellings are kept. `attacks.py`, `swap_search.py` and `grader_check.py`
are filed byte-identical to the reviewed and graded copies; none carried a
path. The `.out` files are captures, as the Legs and Planted controls
paragraphs say. The machine-local paths removed carried a home-directory
user name, the review worktree's name and a scratch prefix holding a
temporary root and its folder identifier; no other name of a person, seat,
session or harness was present to remove (the grade says so too). The
word "harness" survives in the report's checklist item "A harness leg with
no failing input is decoration" and in the grade's contract table and
first condition, where it is the corpus's own word for the evidence
harness; "session" survives only in the role phrase "fresh-context
session". The path maintenance was made after the grade was written by a
preparer who is neither the reviewer nor the grader; the front matter,
this page and the `planted/` page were written at filing by the
integrator, likewise neither. The extraction folder is not retained (the
subject is the named paths as they stood on 2026-09-18T23:06:10Z). Reviewer
and grader are identified by role and model only.
