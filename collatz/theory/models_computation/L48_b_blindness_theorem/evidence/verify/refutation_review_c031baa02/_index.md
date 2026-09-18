---
name: theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02
desc: |
  Independent refutation-charge whole-claim review of L48 at c031baa02
  from a frozen extraction: the reviewer's report (verdict
  refutation-failed; six findings, none a counterexample or an unproved
  load-bearing step) with a disjoint reproduction leg and five planted
  controls, the grader's spot-check, and the separate grader's grade
  (PASS; tier 1 under the accepted-together ordering rule, met at this
  landing in the order L47, L48); both by fresh-context sessions named by
  role and model.
tags: []
sources: []
created: 2026-09-18T07:10:00Z
updated: 2026-09-18T08:06:15Z
---

# theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/_index|..]]

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/grade|grade]]: Grade of the L48 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence
checks, exact re-derivations of the conjugation-descent identity, the m
= 3 mod-4 disjointness and the b = -1 threshold vacuity, reruns of the
author evidence, the reviewer's legs and the five planted controls;
grade PASS; tier 1 only under the accepted-together ordering rule (L47
promoted first), no tier under the current reading.

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/l47_recursion_crosscheck.out|l47_recursion_crosscheck.out]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/l47_recursion_crosscheck.py|l47_recursion_crosscheck.py]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted/_index|planted/]]: The five planted controls of the L48 review (report attack 12), each a
one-line edit of the frozen evidence/main.py at c031baa02 filed as a
unified diff with the reviewer's --quick transcript: identity in place of
the negation involution, dip comparison flipped, cycle seed 3 in place of
5, no sign flip of b in the conjugation leg, sign error in the b = -1 rho
recursion; each fails exactly the leg the report names and exits 1.

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/report|report]]: Refutation-charge whole-claim review of L48 at c031baa02 by a
fresh-context session (Claude Fable 5.1): fourteen attacks on the
conjugation identity, the negation involution on a grid the author
evidence does not cover, the m = 3 disjointness, the T_{3,-1} cycle and
the b = -1 vacuity, with a disjoint word-first reproduction leg and five
planted controls; six findings, none a counterexample or an unproved
load-bearing step; verdict refutation-failed under both readings of
L47's tier.

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/repro.py|repro.py]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/repro_lib.py|repro_lib.py]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/repro_output.txt|repro_output.txt]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/spotcheck.out|spotcheck.out]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/spotcheck.py|spotcheck.py]]: ...

***

**Subject.** L48 at revision `c031baa02`
(`c031baa02d081bfea059f8ada763a69f98a3db02`), read from a frozen
extraction of these paths, so that the card body was not read: the
`statement:` field of
`collatz/theory/models_computation/L48_b_blindness_theorem/_index.md`
(status proved, tier 0, `depends_on: [L47]`), `_proof.md`,
`evidence/_index.md` and `evidence/main.py`; the `statement:` field of
the premise
`collatz/theory/models_computation/L47_survival_sturmian_cocycle/_index.md`;
the rows of L47 and L48 in `collatz/standing.md` at that revision;
`wiki/verification.md` in full and the Tiers section of `wiki/anatomy.md`;
and, under `tools/`, the harness modules the evidence imports together with
`tools/core/maps.py` and `tools/core/words.py`, read to compare the
statement's rho recursion with the corpus convention. The grader read the
same subject from a read-only worktree of that revision, the card body
included, plus the `statement:` field of L20 and the L20, L47 and L48 rows
of `collatz/standing.md` and `collatz/lemmas.md`.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) returned **refutation-failed**: "Every mathematical
sentence of (i), (ii) and (iii) survived re-derivation and counterexample
search, the author evidence reruns as documented and detects five planted
defects, and my structurally disjoint reproduction agrees at every level
tested." Fourteen attacks: the author evidence rerun verbatim in both modes
(exit 0, 18 checks each); the conjugation identity re-derived on both
branches and checked for m in {3, 5, 7, 9, 11}, b in {1, 3, 5, 7},
|n| <= 5000; the class-function and bijection property over Z re-derived
and checked with positive and negative representatives and an exact inverse
solver; the survivor sets rebuilt by two routes structurally different from
the author's forward walk on positive representatives (word-first
enumeration mapped to classes by the inverse bijection; forward walk on
negative representatives), agreeing with each other at every k <= 13 for
the four rigs; the negation set identity at k = 1..13 for the four rigs and
on the grid m in {3, 5, 7, 9, 11}, b in {1, 3, 5, 7} against -b, k <= 11;
the m = 3 mod-4 disjointness re-derived and checked at each k = 2..13, with
the k = 1 coincidence and the generalization to every odd b; the m = 5
intersection at each k = 2..13 with a witness class per level and the
nesting S(k) mod 2^j in S(j); the cycle 5 -> 7 -> 10 -> 5 and its never-dip
word by the closed form a_j = j - floor(j/3) and the exact inequalities
9^t > 8^t, 3 9^t > 2 8^t, 9^{t+1} > 4 8^t; the prefix identity and the
b = -1 threshold vacuity with the b = +1 control; wrong involutions
(identity, shift) shown not to carry S_{3,+1} to S_{3,-1}; the L47 bridge
cross-check (the b-free g_1, M_0, M_1 recursion gives N_m(k) equal to the
word-first class counts for m in {3, 5, 7}, b in {1, -1, 3}, k <= 14); five
planted controls on the author harness, each caught by the leg it targets;
the (iii) consequence sentence attacked as a claim surface; and the edge
cases (k = 1, |b| > 1, negative representatives, the two word indexings,
the positivity hypothesis). Six findings, none a counterexample or an
unproved load-bearing step: the (iii) consequence sentence has an undefined
quantifier domain and "decide" overstates what the argument shows, which
blocks a survival-only proof of convergence to 1 but not a survival-only
disproof (Finding 1, medium, wording); "machine-checked, k = 2..13"
describes a per-level check the author evidence does not perform, its leg C
testing k = KSET only (Finding 2, minor); the assignment's L20 premise file
was missing (Finding 3, an assignment defect, disclosed); the proof of (ii)
cites the class -> word bijection it does not use (Finding 4, note); the
descent sentence's n >= 1 hypothesis is implicit in the statement
(Finding 5, minor); two word indexings coexist harmlessly (Finding 6,
note). Part (e) was reported under both readings, L47 at tier 0 (the frozen
standing; a load-bearing tier-0 citation) and L47 at tier 1 (its grade
pending in the same batch), with L20 classified as terminology. The grader
(separately spawned fresh-context session, Claude Fable 5.1; `grade.md`)
found every contract part present and the independence record clean, reran
the author evidence (18 of 18 in both modes) and the reviewer's legs
(`ALL LEGS PASS`, `ALL OK`), diffed and ran the five planted controls, and
confirmed the verdict by its own hand re-derivations and a third-route
spot-check (the canonical representative s itself; `spotcheck.py`, 17
checks, exit 0) of the conjugation-descent identity and its descent to
classes, the m = 3 mod-4 disjointness, the m = 5 intersection per level and
the nesting, the b = -1 vacuity with the n = 0 and n = -1 boundary
witnesses, the well-definedness of the L47 construction without L47's
unproved assertions, and the L47 bridge; it recorded **PASS**. Tier
asserted: tier 1, effective only under the accepted-together ordering rule:
the PASS is the tier-1 acceptance for L48 at `c031baa02` if and only if
L47's review is graded PASS and L47 stands at tier at least 1 with no stale
mark in the live ledger, having been promoted first, and the L48 subject
paths are unchanged from `c031baa02`; under L47 at tier 0 the grade confers
no tier and L48 stays author-recorded with the record retained.

**Independence.** The reviewer read the extraction, the two law pages and
the shared tooling and nothing else: not the card body, any other card,
research page, `evidence/verify/` folder, review or grade, the ledger or the
live standing table; no tree search, no messages, no delegation; the frozen
subject stayed unchanged. The grader ruled the reading of
`tools/core/maps.py` and `tools/core/words.py` beyond the two imported names
non-contaminating (shared tooling, used only to confirm that the statement's
0-indexed rho recursion is the corpus convention); ruled the assignment-side
exposures (a sibling grade named as a precedent, the remark that the (iii)
gloss was marked as a reading, the excluded L143 and L571 citations, the
batch order and L47's pending grade) procedural and non-contaminating, with
an assignment-hygiene note; and applied the content test, finding nothing in
the report that could only have come from the card's Standing prose, whose
horizons the report's do not track. The grader also noted that the report's
subject block states the interpreter as Python 3.13.12 where the worktree's
`.venv/bin/python` reports 3.12.13, immaterial to exact integer arithmetic,
and asked that the line be corrected at filing; the line stands as the
reviewer wrote it (filed texts receive front matter and path maintenance
only), the note is recorded here, and at this filing the reviewer's legs
ran under Python 3.13 and the reconstructed planted controls under the
repository's Python 3.12.

**Dependency rows.** At `c031baa02` (the reviewer's and the grader's
reading; the main checkout's HEAD was the same commit at grading)
`collatz/standing.md` read L47 proved, tier 0; L48 proved, tier 0; L20
proved, tier 0; no stale mark on any of them (the table's stale rows are
L302 and L303). Load-bearing consumption, from the frozen proof: L47
supplies the definitions inspected by (i) and (iii) (nu_m, s, M_0, M_1,
g_j, N_m(k), the survival predicate), whose well-definedness the grader
confirmed without L47's unproved assertions; the class-function property of
parity words, which the proof of (ii) delegates to L47 step 4 and which the
reviewer and the grader each re-derived; and, for the count sentence of (i),
L47(iii)'s bridge (attack 11). L20 is terminology, not a consumed row: the
statement names it as the home of the descent-threshold formulation, the
proof's vacuity argument is self-contained, and L20's statement contributes
no premise. At this filing (`ed04172cd`) L47 has moved to tier 1 on its own
filed and graded record at
`collatz/theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/`
(grade PASS with tier 1 asserted), promoted in this landing before L48; L20
reads tier 0; no row carries a stale mark. The ledger regenerated at this
landing reads the rows so.

**Ordering and standing.** The grade's ordering condition is met at this
landing and governs (`wiki/verification.md`: for separate reports accepted
together, grade and promote the cited claim first, then the consuming
claim, and record that ordering on both cards). The order is L47, L48, then
L498, L497 and L115: the L47 card records the first place and the L48 card
the second; L498 and L497, which consume this claim, follow it.
`git diff c031baa02 --` over
`collatz/theory/models_computation/L48_b_blindness_theorem/_proof.md` and
`evidence/main.py` is empty, and the card's `statement:` field is
byte-identical to its text at `c031baa02` (the card's front matter differs
in `tier:` and `updated:`, its body in the Standing paragraph and the
Roadmap; `evidence/_index.md` differs only in its generated link row for
`verify/` and its `updated:` stamp; the statement field is the subject, the
body is not). The report's mathematical content is unchanged; its filing
edits are the path maintenance disclosed below. The acceptance is recorded
here at filing by the integrator, distinct from the author, the reviewer and
the grader, against the ledger regenerated at this landing; the author
records nothing. The card records tier 1 citing `grade.md` under that
condition, asserts no tier of its own, and this filing supplies none. The
grade's second and third conditions are met on the card's Standing
paragraph with the frozen statement bytes kept: next to the tier record it
states the exact verified content of the (iii) consequence sentence (every
function of the L47 survival data is b-independent, and T_{3,-1} has a
positive never-dipping cycle that misses 1, so no property of that data can
imply "every positive orbit of T_{3,+1} reaches 1" by an inference valid
for all odd b; "decide" is to be read as "establish", a survival-only
disproof not being excluded) and that "a first coefficient dip forces
descent" holds for n >= 1, with n = 0 and n = -1 as the boundary witnesses
on Z; it also says, per the fourth condition, that the filed `repro.py`
leg 6 is the per-level machine check of the m = 5 intersection at
k = 2..13 that the statement describes. Should L47 be refuted or return to
open, L48 becomes stale under the standing rules; should it later fall to
tier 0 only for want of a retained record, the acceptance stays in force
and the card discloses the premise's live standing.

**Legs.** `repro.py` is the reviewer's structurally disjoint reproduction:
nine legs, 204 checks, exact integers only, standard library only, no file
read or written. Leg 1, the class-function and bijection property with an
exact inverse solver over Z (m in {3, 5, 7, 9, 11}, b in {1, -1, 3, -3, 5,
-5, 7, -7}, k <= 8); leg 2, the conjugation identity on |n| <= 5000 for the
grid; leg 3, the survivor sets by the word-first and the
negative-representative routes, agreeing with each other, negation-related
and nested, k <= 13, four rigs; leg 4, the negation identity and equal
counts on the grid to k <= 11; leg 5, the m = 3 mod-4 split, disjointness
and its generalization to every odd b in 1..11, per level; leg 6, the m = 5
intersection at each k = 2..13 with a witness class; leg 7, the cycle, its
word and the closed-form inequalities to t = 2000 and j <= 3000; leg 8, the
prefix identity, rho <= 0 on all words to length 16, and dip-forces-descent
for n <= 20000 under (3, -1) with the b = +1 control; leg 9, the wrong
involutions. `repro_lib.py` is the definitions part of `repro.py` (the map,
the nu table, the survival test, the inverse solver and both survivor-set
builders) without the legs, imported by the cross-check.
`l47_recursion_crosscheck.py` is the L47 bridge cross-check: the b-free
recursion's N_m(k) against the word-first class counts, m in {3, 5, 7},
b in {1, -1, 3}, k <= 14, 126 checks. `spotcheck.py` is the grader's
third-route spot-check, 17 checks. The recorded outputs are
`repro_output.txt`, `l47_recursion_crosscheck.out` and `spotcheck.out`.
Each runs from anywhere; from the repository root:

```sh
python3 collatz/theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/repro.py
python3 collatz/theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/l47_recursion_crosscheck.py
python3 collatz/theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/spotcheck.py
```

Each prints one `[ok]` line per check and ends `ALL LEGS PASS` (204
checks), `ALL OK` (126) or `ALL GRADER CHECKS PASS` (17), exit 0; a failed
check prints `[FAIL]` and the leg exits 1 (the cross-check ends `MISMATCH`).
At this filing all three ran from these paths with Python 3.13 and exited 0
with outputs identical to the recorded ones (the timing line at the end of
`repro_output.txt` aside). The five planted controls (report attack 12) are
filed under `planted/` as unified diffs against the frozen
`evidence/main.py` with the reviewer's `--quick` transcripts;
`planted/_index.md` gives the reconstruction line and the leg each control
makes fail.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence at `c031baa02` under the
full contract, on a read set that excluded the card body, every research
page, every prior report and grade and every `evidence/verify/` folder
(this card had none); the card's Standing description of an earlier
unrecorded review, its citations of L143 and L571 and the statement of L20
were outside the reviewer's read set (the grader read the card body and the
L20 statement). L47 was consumed as its statement reads, its consumed
content re-derived rather than reviewed; it is reviewed on its own record.
The review's wording findings (1, 2 and 5) are recorded as qualifications
on the card's Standing paragraph and not as statement edits; any such edit
moves the bytes off this reviewed subject. The record asserts tier 1 only
under the ordering rule stated above.

**Filing edits.** `report.md` has wiki front matter prepended; `grade.md`
arrived with its own. Inside the report, only paths outside the repository
change: the review worktree and the extraction folder are named neutrally
("a read-only worktree of that revision"; "the frozen extraction of L48 at
`c031baa02`"), the main checkout is named in place of its path, the
code-location item names this folder in place of the scratch code folder,
the scratch mutant folder is dropped from the code-location item and from
attack 12, and the independence section and the last limitation say "a
scratch folder outside the repository" in place of the scratch folder
the review wrote to. Inside the grade, the same worktree, extraction,
main-checkout and scratch-folder paths change (the report-graded item, the
subject line, the read-set item, the contract table's subject row, the
reruns paragraph, where `planted/` stands in place of the scratch mutant
folder, and the spot-check heading), and the sibling L47 report is named
without its scratch location; the grader's fourth condition still names
the scratch layout it instructed the integrator to copy from, and is met
as this page describes. No mathematical sentence, count, finding, verdict
or condition changed.
`l47_recursion_crosscheck.py` now puts its own folder on `sys.path` with
`pathlib` instead of the working directory, so it runs from anywhere; no
check changed. `repro.py`, `repro_lib.py` and `spotcheck.py` contained no
machine-local path and are filed unchanged, as are the three transcripts.
The planted controls are filed as diffs of the reviewer's copies against
the frozen evidence rather than as full copies of the harness; the report
describes them as the reviewer ran them, as copies of the harness.
Reviewer and grader are identified by role and model only.
