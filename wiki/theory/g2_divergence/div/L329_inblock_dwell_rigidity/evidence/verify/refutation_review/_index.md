---
name: theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review
desc: |
  Independent refutation-charge whole-claim review of L329 as of
  2026-09-18: the reviewer's report (verdict refutation-failed;
  six findings, one a defect in the written (f) proof with its corrected
  argument, none a disproof) with its legs and six planted controls, and
  the separate grader's grade (PASS, tier 1 for L329 as frozen, with
  filing conditions) with its spot-check, both by fresh-context sessions
  identified by role and model; tier 1 for that text, not for the
  statement the card carries.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-11-11T02:55:00Z
---

# theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/_index|..]]

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review/grade|grade]]: Grade of the L329 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence
checks (extraction verified against the frozen bytes; no exposure),
reruns of the author evidence, the reviewer's legs and the planted
copies, the grader's own third-route spot-check and re-derivation of
clauses (a) to (f) with the (f) witness and corrected argument; grade
PASS, tier 1 for L329 as frozen on 2026-09-18, with filing
conditions.

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review/grader_spot.py|grader_spot.py]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review/legs.py|legs.py]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review/planted/_index|planted/]]: The six planted controls of the L329 review: one-line-mutated copies of
the frozen evidence/main.py as of 2026-09-18 with the reviewer's
recorded quick-mode outputs -- b_j shifted by one, the W dynamic
program's seed corrupted, the certificate loosened to 2^80 < 3^50, E_min
raised by one, the no-222 bound tightened to 2^{j+5}, and the delta(20)
bound tightened to 1/20000 -- each failing the harness with exit 1.

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L329 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): twelve attacks with runnable
exact-arithmetic legs (block-exhaustive pinning, Lemma T by inverse
construction, the constants to j = 3000, the orbit-level law on every odd
seed below 2^13, the (f) real-interval induction, six planted controls);
verdict refutation-failed, six findings, one a defect in the written (f)
proof with its corrected argument, none a disproof.

***

**Subject.** L329 as of 2026-09-18, read from a frozen extraction
of these paths: the `statement:` field of
`wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index.md`
(clauses (a) to (f) and the GUARD sentence, carrying its own convention; the
card has no separate Conventions or Scope paragraph), `_proof.md`,
`evidence/_index.md` (with its `evidence/verify/` link paragraph omitted by
the preparer) and `evidence/main.py`; the `statement:` field of
`wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`;
the L325 and L329 rows of `wiki/standing.md`; `tools/__init__.py`,
`tools/core/harness.py`, `tools/core/maps.py` and `tools/core/dyadic.py`, all
as of 2026-09-18; `docs/verification.md` and the Tiers section of
`docs/anatomy.md`. The grader read the report and the reviewer's legs, the
same subject from a read-only worktree of the repository as it stood on
2026-09-18 (clean before and after every rerun) and the two law pages, and
byte-compared the extraction with the frozen paths: `_proof.md` and
`evidence/main.py` identical to the files as they stood on 2026-09-18,
`evidence/_index.md` differing only by the omitted `evidence/verify/`
paragraph, the two statement fields equal to the frozen front matter, the
standing rows equal to the frozen table.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) ran twelve attacks and returned **refutation-failed**: "No
clause of the frozen statement field was refuted: (a) to (e) and their
constants and certificates were re-derived and verified by structurally
independent exact computation, and (f) is true. One real defect survives in
the written proof: the (f) inductive step uses the integer threshold b_j
where the real threshold c_j = (2^{j+2}-1)/3 is required, and the step is
false on (b_j, c_j) (Finding 1, with witness). This is a proof defect, not a
disproof; the corrected argument, which changes only the split constant, is
recorded above and checked exactly in `legs.py` (Legs E1-E5)." The
reviewer's route is structurally distinct from the author's: a pair-state
dynamic program for W against the author's three-state machine, Lemma T by
inverse reconstruction against forward enumeration, runs cut by explicit
T-steps against `syr_step`, block-exhaustive pinning over every odd x in B_j
for j <= 20 and every odd seed below 2^13 against four reference orbits. The
grader (separately spawned fresh-context session, Claude Fable 5.1;
`grade.md`) found every contract part present, verified the extraction
against the frozen bytes, reran the author evidence (`--quick` 21 checks,
full 22 checks, exit 0), the reviewer's legs (exit 0) and the six planted
copies (each differing from the frozen `main.py` by the one line the report
describes, each failing as its `.out` shows), re-derived the two most
load-bearing steps -- clause (c) with Lemma T and the run-count law, and
clause (f) with the witness and the corrected argument, the latter run under
the opposite choice rule from the reviewer's to 200 letters for j = 2..10 --
and (a), (b), (d) and (e) besides, with its own third-route spot-check
(`grader_spot.py`), and graded the report **PASS**: "The statement is
therefore resolved, not unresolved, and no clause was refuted.
refutation-failed is warranted for the frozen statement, with the proof-text
defect recorded as a finding and repaired at filing (condition 1)." The
grade asserts **tier 1** for L329 as frozen on 2026-09-18, "the tier-1
acceptance under `docs/verification.md`", subject to its filing conditions
(below). Tier 2 is not in question: L329 has no Lean declaration.

**Findings.** Six, as the report numbers them. (1) Medium; load-bearing for
the written proof of (f), not a disproof: the (f) greedy induction splits at
the integer threshold b_j, but for real x the high-region map (3x+1)/4 lands
in the block only for x >= c_j = (2^{j+2}-1)/3, and c_j - b_j = 1 (even j)
or 1/3 (odd j), so every nondegenerate real interval inside (b_j, c_j) maps
below 2^j; witness j = 2, b_2 = 4, low region (4, 4] empty,
(4, 5) -> (13/4, 4); the literal induction under a low-side-preferred rule
breaks after 0, 26, 17, 98, 21, 210, 277 letters for j = 2..8, and under a
high-side-preferred rule at the first letter for j = 2..9; repair: split at
c_j, whereupon f_1[2^j, c_j) and f_2[c_j, 2^{j+1}) both land in
[2^j, 2^{j+1}) and the induction runs from every nondegenerate interval
(Legs E1-E5); the integer clause (a) is unaffected, since for integers
x > b_j means x >= b_j + 1 >= c_j. (2) Low, not load-bearing: Lemma T's
written injectivity step treats only the two lifts of one class mod 2^N; the
case of classes already distinct mod 2^N follows from the induction
hypothesis in one sentence; the lemma is verified by inverse construction to
N = 14. (3) Low, not load-bearing: the statement's parenthetical "the letter
sequence is the width-1 log2-corridor coding of rotation by log2(3) - 1" is
exact only asymptotically (the maps are
t -> t + (log2 3 - 1) + log2(1 + 1/(3x)) mod 1); the fence rests on the
greedy induction. (4) Informational: `depends_on` over-declares L325, which
is definitional and ambient only; the proof's "block capacity ~2^j/3"
heuristic in (e) affects no stated constant. (5) Informational: the evidence
leg "q/(1-q) < 1 via 8 < 9" has a literal first conjunct that cannot fail
(its second can); the check-6 pin and R_j(L) legs stayed green under an
E_min + 1 plant while other legs caught it; the runtime and exit-code
statements are accurate. (6) Cosmetic: "the finitely many odd points in
B_0, B_1 are carried as an explicit exceptional prefix" -- 3 can only be a
first odd point, but 1 is a terminal point of convergent orbits, not a
prefix; immaterial for j >= 2. The grade found all six accurate and none of
(2) to (6) load-bearing.

**Independence.** The reviewer read only the frozen extraction, the four
`tools` files and the two law pages, opened no card, research page,
`evidence/verify/` folder, review or grade, searched the tree only for the
three imported `tools` definitions by name, received no messages and
delegated nothing; the commit resolves and the extraction bytes match it.
The preparer's redactions and removals were these: the card body (its
Significance, Standing, Roadmap and other prose) and the front-matter tier
were not supplied, the statement field alone traveling as `statement.md`;
the `evidence/verify/` link paragraph of `evidence/_index.md`, which
describes the earlier retained harness, was removed; nothing else was cut,
and the grader verified the cut against the frozen bytes. No excluded
material reached the reviewer, and the grade records no exposure to rule on.
The grader applied the content test regardless: the card body as of
2026-09-18 describes an earlier unreported review with a Lemma T inverse at
N = 25 and a 300-letter (f) run at j = 12 and j = 20, and names L343, L335,
L330 and L93 as context; the report mentions none of those claims or
parameters, and its central finding is absent from that description and
would not follow from it. The report's remark that L325 had a "pending
grade" is an assignment fact carrying no mathematical content (the
contract's item 6 asks for both readings when a dependency's grade is
pending), and L325 is not load-bearing. The grader was distinct from the
author and the reviewer, was given only the grading assignment, received no
messages and delegated nothing.

**Dependency rows.** As read on 2026-09-18: L325 proved, tier 0, Lean
declaration `Collatz.L325.claim`; L329 proved, tier 0; no stale mark. The
report derived the consumed rows from the frozen bytes: L325 is cited once
in the proof's setting and once in its consumption ledger as ambient
distinct-values setup (clause (a)), and no inference in (a) to (f) invokes
any L325 assertion; the only orbit property used is the
pairwise-distinct-values hypothesis written into L329's own statement, so
part (e) passes under the frozen reading and identically under any later
standing of L325. The grade concurs and places no condition on L325:
`depends_on: [L325]` may stay as ambient context or be dropped without
affecting the grade. L320 is named only as not consumed; Lemma T is proved
on the page. As live at this filing, L325 moves to tier 1 in the same
landing on its own graded record at the same subject revision
(`wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/`),
filed first in the landing's order; L329's acceptance does not read that
standing. `depends_on: [L325]` is kept as ambient context.

**Reviewed bytes and the (f) correction.** The L329 folder was
byte-identical to its text of 2026-09-18 before this filing. The grade's
first condition offers two dispositions and recommends the first, which this
filing takes: in `_proof.md` section (f) the split at b_j is replaced by the
real threshold c_j = (2^{j+2}-1)/3 (with the note c_j = b_j + 1 for even j
and b_j + 1/3 for odd j), and the appeal to "the real-interval content of
(a)" is replaced by the explicit real inequalities f_1[2^j, c_j) into [(3
2^j+1)/2, 2^{j+1}) and f_2[c_j, 2^{j+1}) into [2^j, 3 2^{j-1} + 1/4), both
inside [2^j, 2^{j+1}) for j >= 1. The current (f) text therefore differs from
the reviewed text as of 2026-09-18 by exactly this correction, which the
report specified and verified (Finding 1, Legs E1-E5) and the grade
re-derived; the card's Standing paragraph says so. No other reviewed byte
changed: the statement field, `evidence/_index.md`, `evidence/main.py` and
every other section of `_proof.md` are as reviewed. The grade's recommended,
not required, repairs (Findings 2, 3, 5 and 6) are not applied; each would be
a further edit to a reviewed byte, to be disclosed on the card if made. This
filing also changes the card's `tier:` line, its Standing paragraph and its
Roadmap, and `evidence/verify/_index.md`, and adds this folder.
The statement field and `_proof.md` the card carries are those frozen at
2026-11-11T00:27:37Z, whose clause (f) states the coding of the perturbed
circle map: a new frozen subject this record does not warrant, reviewed at
`refutation_review_2/` beside this folder, whose grade is the acceptance the
card's tier cites; the card's Standing says where its text differs from that
record's subject.

**Legs.** `legs.py` is the reviewer's independent check, filed unchanged
(standard library only; exact integers and Fractions in every verdict): Leg
A, block-exhaustive pinning and word structure over every odd x in B_j for
j = 2..20; Leg B, Lemma T by inverse construction for N <= 14; Leg C, the
constants as exact integers to j = 3000 and m = 3000 (the complement
identity, the no-222 inequality with its j = 0 failure, W by a pair-state
dynamic program against brute enumeration with the recurrence and the bound,
the delta certificates as squared rationals, 2^79 < 3^50, the L*(j) chain,
and the (d) geometric form for all L < L*(j), j < 400); Leg D, the (c) law,
the (d) mass bound for every L_0 and the (e) count on every odd seed below
2^13 plus seven large seeds; Leg E, the (f) defect at the b_j split (E1, E2)
and the corrected induction at c_j to 300 letters for j = 2..12 with exact
realizers (E3-E5). `grader_spot.py` is the grader's spot-check, filed
unchanged from its scratch copy (standard library only): W by a
transfer-vector third route against brute force to m = 14 with the
recurrence and the bound to m = 600, the E bracket attained at both ends for
m <= 12, the complement identity to j = 2000, Lemma T as 2^N distinct
vectors for N <= 16 and the algebraic injectivity step for N <= 11, the
run-count law and cross-orbit pinning on 450 seeds of a different family,
the (d) and (e) constants, and the (f) witness with the corrected induction
under the high-side-preferred rule to 200 letters for j = 2..10. The grade's
section 3 states this W check as running to m = 1500; the script computes W
to m = 1500 and checks the recurrence and the bound to m = 600 (the
reviewer's Legs C4 and C5 check both to m = 3000). Neither reads a
repository file, so no path maintenance was needed; each runs from anywhere:

```sh
python3 wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review/legs.py
python3 wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review/grader_spot.py
```

`legs.py` ends `ALL LEGS PASS` and exits 0 iff every leg passes;
`grader_spot.py` ends `ALL OK` and exits 0 iff every check passes. At this
filing both ran from the repository root under Python 3.13 and exited 0
(about 2.6 s and 2.8 s), `legs.py` printing the values the report quotes
(max in-block dwell 8, 8, 9, 10, 11 for j = 12..16; L*(12..16) = 10, 11, 11,
12, 13; the j = 2 witness). The author evidence, run from the repository
root with `PYTHONPATH=.`, exited 0 in both modes at this filing (`--quick`:
21 checks; full: 22 checks), as on 2026-09-18. The six planted controls are
filed as the one-line-mutated copies of the frozen `evidence/main.py` the
reviewer ran, with their recorded quick-mode outputs, described on
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review/planted/_index|the
planted/ page]]; at this filing each reran to exit 1 with output identical
to its filed `.out`. The earlier harness in the parent folder
(`evidence/verify/main.py`) is a leg without a report and is not part of
this record.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as of 2026-09-18 under
the full report contract: restatement, a checklist with every mode and
pattern given a verdict, three re-derived weakest steps, the strongest
attack (the (f) induction, which succeeded against the written proof and
failed against the statement), the dependency reading under the frozen and
the prospective standing of L325, and twelve attacks with runnable legs and
planted controls. The grade's PASS on a verdict of refutation-failed is the
tier-1 acceptance of the whole statement field, clauses (a) to (f) and the
GUARD sentence, under its own convention. It does not check the GUARD's
characterization of the L320 lane (outside the extraction; what was checked
is that the proof consumes nothing from it); it does not review L325; its
computational horizons are as the report's Limitations state, the all-j
content resting on the re-derived proofs; and it asserts no tier 2.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report's Subject
block, the review worktree is named neutrally ("a read-only worktree at that
revision"), the extraction folder is described ("a frozen extraction folder
in scratch, not filed") instead of located, the reviewer code item names
`legs.py` and `planted/p1.py` to `p6.py` in this folder in place of the
reviewer's scratch location, and the author rerun line's `PYTHONPATH` names
the worktree root generically; in attack 10 and the Verdict, `work/planted/`
and `work/legs.py` read `planted/` and `legs.py`; the closing Independence
item names the review worktree and the main checkout neutrally and says the
reviewer's files were written in the review's scratch folder. Inside the
grade, the Report graded item names `report.md`, `legs.py` and
`planted/p1.py` to `p6.py` in this folder, the Subject item names the review
worktree neutrally, the section 2 remark on L325 drops the scratch name of
its review folder, and the section 3 spot-check parenthetical names
`grader_spot.py` here in place of its scratch path. No mathematical
sentence, count, finding, verdict or condition changed. `legs.py`, the
planted copies and their outputs, and `grader_spot.py` are filed unchanged.
Not retained: the extraction folder (the subject is the named paths as they
stood on 2026-09-18; no copy of that date is retained). Reviewer and grader
are identified by role and model only.
