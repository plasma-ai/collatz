---
name: theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77
desc: |
  Independent refutation-charge whole-claim review of L330 at subject
  revision c4f6a0b77: the reviewer's report (verdict refutation-failed; six
  findings, none a disproof, one a precision defect in the (e) display)
  with its checks and seven planted controls, and the separate grader's
  grade (PASS; tier 1 for L330 as frozen, conditional on the display
  repair, made at that filing) with its spot-check, both by fresh-context
  sessions; the repaired statement's own review is
  refutation_review_4b32b39b7/.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-09-18T21:00:00Z
---

# theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/_index|..]]

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/grade|grade]]: Grade of the L330 refutation-charge review at c4f6a0b77 by a separately
spawned fresh-context session (Claude Fable 5.1): contract and
independence checks, the disclosed exposure ruled immaterial, reruns of
the author evidence, the reviewer's checks and seven planted controls, a
third-route re-derivation of clauses (a) to (e), an exact sizing of the
(e) display defect, the ruling on the undeclared L327 citation; grade
PASS, tier 1 on the filing conditions in the last section.

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/grader_check.py|grader_check.py]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/_index|planted/]]: The seven planted controls of the L330 review: unified diffs against the
frozen evidence/main.py at c4f6a0b77, each changing one line -- the
source-band floor raised by 4, the bottom band narrowed, the supply
constant 4 lowered to 1, never-skip tightened to a false bound, the
certificate's 79 changed to 78, the parity residue 1 changed to 2, and
the right bracket scaled by 3/4 -- with the recorded quick-mode output of
each reconstructed copy, every one failing exactly its leg with exit 1.

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/report|report]]: Refutation-charge whole-claim review of L330 at revision c4f6a0b77 by a
fresh-context session (Claude Fable 5.1): twelve attacks with runnable
exact-arithmetic checks (the bracket regrouped by block counts, the
up-entry lemma by landing-set construction, the crossing calculus by run
detection on every odd seed below 20000, the mod-3 congruence for all
v <= 64, the (e) display range, seven planted controls); verdict
refutation-failed, six findings, none a disproof.

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/reviewer_checks.py|reviewer_checks.py]]: ...

***

**Subject.** L330 at revision `c4f6a0b77`
(`c4f6a0b771395d71e2b878808c0170387a44842f`), read from a frozen extraction
of these paths: the `statement:` field of
`collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index.md`
(clauses (a) to (e) with the bracketed map convention; the card body, its
front-matter tier and its Standing, Roadmap and other prose were not
supplied), `_proof.md`, `evidence/_index.md` (with its `evidence/verify/`
link paragraph omitted by the preparer) and `evidence/main.py`; the
`statement:` fields of L325 and L329 (the declared premises) and of L327
(proof-cited, not declared; supplied by the preparer as a supplement to the
assignment's premise list); the L325, L329, L330 and L327 rows of
`collatz/standing.md`; `tools/__init__.py`, `tools/core/harness.py`,
`tools/core/maps.py` and `tools/core/dyadic.py`, all at `c4f6a0b77`;
`wiki/verification.md` and the Tiers section of `wiki/anatomy.md`. The grader
read the report, the reviewer's checks and planted controls, the same subject
from a read-only worktree at `c4f6a0b77` (clean before and after every
rerun), the two law pages, and the card body only for the
verifier-quotation check, and byte-compared the extraction with the frozen
paths: `_proof.md` and `evidence/main.py` identical to
`git show c4f6a0b77:<path>`, `evidence/_index.md` differing only by the
omitted nine-line `evidence/verify/` paragraph, the statement field equal to
the card's field (whitespace-normalized), the standing rows equal to the
frozen table, the premise files carrying the three statement fields.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) ran twelve attacks and returned **refutation-failed**: "No
counterexample, disproof, unproved load-bearing step or checklist failure
survives against any clause's conclusion. The six findings are wording and
precision defects in the statement (1, 3, 5, 6), the proof text (2), and the
dependency declaration (4); Finding 6 is the one literal display in the
statement that the proof does not establish as written, and it should be
corrected in place to the proof's j >= j_1 form." The reviewer's route is
structurally distinct from the author's: the bracket regrouped by block
counts and checked on every prefix against the author's four whole-orbit
sums, landing-set construction against forward band tests, entries-from-below
by run detection against the crossing loop, the congruence over all v <= 64
and all residues against v = 2..10 on B_2..B_8, and planted controls of every
evidence leg. The grader (separately spawned fresh-context session, Claude
Fable 5.1; `grade.md`) found every contract part present, verified the
extraction against the frozen bytes, reran the author evidence (both modes
exit 0, 9 checks), the reviewer's checks (exit 0) and the seven planted
copies (each differing from the frozen `main.py` by the one line the report
names, each exiting 1), re-derived the (b) corollary and the (c) crossing
calculus, sized the (e) display gap exactly with its own third-route
spot-check (`grader_check.py`), and graded the report **PASS**: "No clause
was refuted and no load-bearing step is unproved: (a) to (d) and the
conclusion of (e) survived the reviewer's attacks and my own. The one
sentence the proof does not establish as written, the (e) display's
unrestricted sum, is an intermediate bound stronger than the proof's, which
cannot be refuted and whose correct form is the reviewed proof's display.
That is a statement-precision defect recorded as a finding and repaired at
filing, not 'proof defective; statement unresolved' for the claim.
refutation-failed is warranted." The grade asserts **tier 1** "for L330 as
frozen at `c4f6a0b77`, with the (e) display read in the reviewed proof's
form", effective at filing on its condition 1 (the display repaired in place
and disclosed, or else the record filed without the tier-1 mark) and its
condition 6 (L325 and L329 at tier at least 1 with no stale mark in the live
ledger). Tier 2 is not in question: L330 has no Lean declaration.

**Standing at this filing.** The (e) display is repaired in the statement
field exactly as the grade's condition 1 specifies, the branch of that
condition the grade recommends. The card nevertheless stays author-recorded
(tier 0): under the rule applied on L115's first record, a repaired statement
is a new frozen statement that the record of the reviewed text does not by
itself warrant at any tier, and the statement field now differs from the
reviewed bytes. This record is the graded review of the reviewed text; the
grade's tier-1 assertion is recorded here and is not adopted by the card,
which asserts no tier and owes a fresh blind refutation-charge review of the
repaired statement, its Roadmap's first item. The grade's condition 6 is met
in fact: the live `collatz/standing.md` at this filing reads L325 proved,
tier 1, Lean `Collatz.L325.claim`, and L329 proved, tier 1, neither with a
stale mark, as at `c4f6a0b77`.

**Findings.** Six, as the report numbers them. (1) Low, statement
convention, not load-bearing: (a)'s strict left inequality read in the
extended reals is false on any positive orbit whose reciprocal sum diverges
(every orbit reaching 1 has odd points eventually 1, 1, 1, ..., and both
sides are +infinity); the termwise and every-partial-sum brackets are strict
and the "iff" holds in every case; the suggested fix ("for every partial
sum", or "strict when the sums are finite") is not applied at this filing.
(2) Low, proof text, not load-bearing: the proof called the bottom band "an
interval of (2^j + 1)/2 integers", not an integer; the band has exactly
2^{j-1} + 1 integers (j >= 1); the intermediate bound (2^j + 1)/6 + 2 and the
final U_j <= 2^{j-1}/3 + 4 remain true with slack at least 7/3; repaired at
this filing. (3) Low, wording: "density about 1/6 of block odds against block
capacity about 1/3" mixes normalizations (2^{j-1}/3 is 1/6 of the block's
2^j integers and 1/3 of its 2^{j-1} odd integers); the ratio 1/2 and "at
most half" are correct in either; the true share is about a quarter, since
every entry-from-below is == 2 (mod 3); repaired in the proof at this filing,
the statement's comparison sentence being as reviewed. (4) Low as
mathematics, a declaration defect: L327(b), tier 0 and absent from
`depends_on`, was cited in the proof as the only support for the comparison
sentence's "capacity about 1/3"; load-bearing for that gloss only, not for
the U_j bound; the count is elementary, and the reviewer's attack 5 and the
grader's spot-check both prove it; resolved at this filing by deriving the
count inline and dropping the citation, the grade's recommended disposition.
(5) Low, statement typo, not load-bearing: (c) writes "the next odd point is
< (3x+1)/2" where equality holds at v(x) = 1 (x = 3, j = 2: next odd point
5); the proof has "<="; the chain's conclusion < 2^{j+1} is unaffected; not
applied at this filing. (6) Medium, statement precision, not load-bearing
for the clause's conclusion: (e)'s display summed over all j while the dwell
cap is hypothesized only for j >= j_1; the proof's display sums over
j >= j_1 and adds a finite prefix, and nothing bounds that prefix by the
displayed terms (L329(e) does not bound an individual hover dwell); the grade
sized the gap exactly (for beta = 7/10 the displayed block term first falls
below 1/2 at j = 194 and below 1/3 at j = 223; the all-j display from j = 2
is implied by the premises through the trivial per-block cap for every
j_1 < 1032 and not from j_1 = 1032 on; the report's "roughly 200" reasons
block by block where the display is a total); no counterexample exists, the
clause concerning divergent orbits; repaired at this filing to the proof's
form.

**Independence.** The reviewer read only the frozen extraction, the four
`tools` files and the two law pages; opened no card body, research page,
`evidence/verify/` folder, review or grade; ran no tree-wide search (two
`grep` calls confined to `tools/`); received no messages and delegated
nothing; the commit resolves and the extraction bytes match it. The
preparer's redactions and removals were these: the card body (its
Significance, Standing, Roadmap and other prose) and the front-matter tier
were not supplied, the statement field alone traveling as `statement.md`;
the `evidence/verify/` link paragraph of `evidence/_index.md`, which
describes the earlier retained harness, was removed; the L327 statement field
was added to the premise files because the assignment's declared premise
list (L325, L329) omitted the proof-cited row, an assignment defect the
reviewer disclosed and the grade resolves (below); nothing else was cut, and
the grader verified the cut against the frozen bytes. **Exposure and
ruling.** After every attack had been designed, coded and run, the reviewer
diffed the extraction's `evidence/_index.md` against the frozen file and saw
the nine removed lines of the `evidence/verify/` paragraph: a description of
an earlier fresh-context review's second-route harness (run detection on 60
random seeds to 2^44, a band-boundary probe to j <= 22, "Exit 0 = all
attacks survived"), with no verdict, grade, finding or argument. The report
discloses the content and the timing. The grade ruled the exposure
**immaterial** by the content test: "nothing in the report could only have
come from that paragraph"; the reviewer's run-detection route for (c) is the
natural alternative to the author's crossing loop, which `main.py` itself
names in a comment, and the statement's own (c) equates the two counts; its
j = 0..22 band sweep is an ordinary exhaustive-loop cutoff; its seed family
(all odd seeds below 20000, thresholds to the orbit maximum) differs from the
exposed leg's; its six findings are of a kind the paragraph does not hint
at; the reviewer's code predates the report, consistent with the disclosed
timing; "Neither the direction of any attack nor the strength of the
refutation charge followed the exposed text." The grader was distinct from
the author and the reviewer, was given only the grading assignment, received
no messages, delegated nothing and edited nothing.

**Dependency rows.** As read at `c4f6a0b77`: L325 proved, tier 1, Lean
`Collatz.L325.claim`; L329 proved, tier 1; L327 proved, tier 0; L343 proved,
tier 0; no stale mark on any. The report derived the consumed rows from the
frozen bytes: L325 is load-bearing through clause (b) (at most one odd point
of a positive orbit is a multiple of 3), consumed exactly as stated in (b)'s
corollary and (d), with clause (c) named only for the floor's definition in
(a), which the proof re-derives; L329 is load-bearing through clause (e)
(H_j < 6 2^{(7/25)(j+1)}), consumed for j >= j_1 >= 2, and supplies the
setting as definitions well defined without any unproved assertion, clause
(f) cited only in the fence sentence; both pass part (e) at tier 1. L327(b)
was cited for the block's coprime-3 odd capacity behind (b)'s comparison
sentence only; the grade ruled the citation a declaration defect and not a
proof defect, the fact being an elementary count proved by the reviewer
(attack 5) and re-derived by the grader (`grader_check.py`, exact for
j = 2..22), following the corpus's treatment of a cited elementary fact
discharged by the reviewer's own proof; the grade is not conditional on
L327's tier, and at this filing the count is derived inline in `_proof.md`
(b) and the citation dropped, so L327 is not declared. L343 is named only as
consumed nowhere. As live at this filing: L325 and L329 read as at
`c4f6a0b77` (tier 1, no stale mark), meeting the grade's condition 6;
`depends_on` stays `[L325, L329]`.

**Reviewed bytes and the repairs.** The L330 folder was byte-identical to
`c4f6a0b77` before this filing
(`git diff c4f6a0b77 HEAD -- collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger`
was empty). At this filing the `statement:` field differs from the reviewed
text by exactly one edit, the grade's condition 1: clause (e)'s display,
which read "the total hover mass sum_{hover runs} dwell 2^{-j} <= sum_j
6 2^{(7/25)(j+1)} 2^{beta j} 2^{-j} < infinity", now states that the hover
mass of the blocks j >= j_1 is at most
sum_{j >= j_1} 6 2^{(7/25)(j+1)} 2^{beta j} 2^{-j} < infinity, that the
finitely many blocks j < j_1 contribute finitely, and so that the total
hover mass is finite, the form the reviewed proof proves and the report
(Finding 6, part (c) item 3) and the grade verified; the exponent
parenthetical and the fence sentence are unchanged. `_proof.md` differs from
the reviewed text by exactly the corrections the grade names in its
conditions 4 and 5, all in section (b)'s corollary: the band count
"(2^j + 1)/2 integers" reads "2^{j-1} + 1 integers" (Finding 2); the citation
of L327(b) for the block's coprime-3 odd capacity is replaced by the inline
derivation (B_j has 2^{j-1} odd integers, every third a multiple of 3, so its
odd integers coprime to 3 number within 2/3 of 2^j/3) and dropped (Finding 4,
condition 4's recommended disposition); and the comparison sentence states
both fractions against the block's 2^j integers (Finding 3). The reviewed
mathematics is unchanged; the intermediate bound (2^j + 1)/6 + 2 and the
final bound are as reviewed. The statement repairs the grade allows but does
not require (Findings 1 and 5) are not applied; the `main.py` docstring
runtime line the grade's condition 5 would soften is as reviewed; the
optional card note on U_j <= 2^j/12 + 1 is not added (unclaimed).
`evidence/_index.md` and `evidence/main.py` are the reviewed bytes. This
filing also changes the card's Standing paragraph, its statement notes (a
third declared repair) and its Roadmap, and `evidence/verify/_index.md`, and
adds this folder; the card's `tier:` line stays 0.

**Legs.** `reviewer_checks.py` is the reviewer's independent check, filed
unchanged (standard library only; exact integers and Fractions in every
verdict): (a) the bracket regrouped by block counts against the run mass on
nine seeds with strict-left on every prefix, and the termwise dyadic bracket
for all odd x < 2^16; (b) the up-entry lemma by landing-set construction for
j = 0..22, the landing set as the odd x_1 == 2 (mod 3) of the bottom band,
the corollary's integer bracketing with the band's true count 2^{j-1} + 1,
and the block's coprime-3 odd count within 2/3 of 2^j/3 for j = 1..25 (the
L327(b) discharge); (c) U_j by run detection against the threshold-crossing
count, never-skip, and the alternation and excursion identities on every odd
seed 3..19999 at every threshold to the orbit maximum (165360 (orbit, j)
pairs), and a block-skipping descent; (d) the congruence for v = 1..64 and
all residues, realized on seeds 3..4999; (e) the exponent arithmetic as exact
rationals with the 2 78^50 planted control and (79/80)^50 > 1/2.
`grader_check.py` is the grader's third-route spot-check, filed unchanged
from its scratch copy (standard library only): odd points from the map
3x + 1, x/2 rather than `syr_step` or v_2 shifts; U_j against 2^{j-1}/3 + 4
and the unclaimed 2^j/12 + 2 on 150 random 48- to 60-bit odd seeds plus
2^k +- 1 for k = 20..40, with every entry-from-below at v = 1, in the bottom
band and == 2 (mod 3); the band and block counts by closed form against
brute force; the telescoping, never-skip and excursion identities on the
same family; the (d) reverse construction for j = 2..12 and v = 1..12; the
(e) rationals and the exact sizing of Finding 6 by scaled-integer lower
bounds. Neither reads a repository file, so no path maintenance was needed;
each runs from anywhere:

```sh
python3 collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/reviewer_checks.py
python3 collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/grader_check.py
```

`reviewer_checks.py` ends `ALL REVIEWER CHECKS PASS (0 failures)` and exits 0
iff every check passes; `grader_check.py` ends `ALL GRADER CHECKS PASS` and
exits 0 iff every check passes. At this filing both ran from the repository
root under Python 3.13 and exited 0 (about 5 s and under 1 s), printing the
figures the report and the grade quote (worst corollary slack 8/3 at j = 2;
165360 pairs; landing sets {}, {5}, {11}, {17, 23} for j = 1..4; the
displayed (e) term first below 1/2 at j = 194 and below 1/3 at j = 223; the
all-j display implied for every j_1 < 1032; the all-j right side at most
514.7). The author evidence, run from the repository root with
`PYTHONPATH=.`, exited 0 in both modes at this filing (9 checks each), as at
`c4f6a0b77`. The seven planted controls are filed under
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/_index|planted/]]
as unified diffs against the frozen `evidence/main.py` with the recorded
quick-mode output of each reconstructed copy; a copy is reconstructed by
`git show c4f6a0b77:<path of evidence/main.py>` into a scratch file and
`patch` with the diff, as that page shows; at this filing every
reconstructed copy was byte-identical to the copy the reviewer ran and reran
to exit 1 with output identical to its filed `.out`. The earlier harness in
the parent folder (`evidence/verify/main.py`) is a leg without a report and
is not part of this record; at this filing it ran to exit 0
(`seeds=60, fails=0`).

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence at `c4f6a0b77` under the
full report contract: restatement, a checklist with every mode and pattern
given a verdict, three re-derived weakest steps, the strongest attack (the
(e) all-j display, which established a statement-precision defect and not a
disproof), the dependency reading, and twelve attacks with runnable checks
and planted controls. The grade's PASS on a verdict of refutation-failed is
the tier-1 acceptance of the statement field as reviewed, clauses (a) to (e)
with the bracketed map convention, read with the (e) display in the proof's
form; the card does not take that tier for the repaired statement (Standing
at this filing, above). It does not review L325, L329 or L327; its
computational horizons are as the report's Limitations state, the all-j
content resting on the re-derived proofs; and it asserts no tier 2.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended (the grade already carried its
own, kept as written). Inside the report's Subject block, the review worktree
is named neutrally ("a read-only worktree at that revision"), the extraction
folder is described ("a frozen extraction folder in scratch, not filed")
instead of located, and the author rerun line's `PYTHONPATH` names the
worktree root generically; the reviewer code item is rewritten, not only
re-pathed: it names `reviewer_checks.py` in this folder in place of the
reviewer's scratch path and says the planted controls are filed under
`planted/` as unified diffs against the frozen `evidence/main.py` with their
recorded outputs, a filing fact placed in the reviewer's item, while the
reviewer's own rerun parenthetical (each copy run with `PYTHONPATH=<worktree>
python3 pN_*.py --quick`, each exiting 1) is as written; the reviewer ran
seven full copies, and the reconstruction from the diffs is this filing's,
described on the `planted/` page. Inside the grade, the Report graded item is
likewise rewritten: it names `report.md`, `reviewer_checks.py` and the planted
controls in this folder, says the controls are filed as unified diffs with
their outputs, and drops the grader's sentence anticipating that the report's
repository-relative path would replace its scratch path at filing; the Subject
item names the review worktree neutrally, and the grader's code item names
`grader_check.py` here in place of its scratch subfolder. No mathematical
sentence, count, finding, verdict or condition changed. `reviewer_checks.py`
and `grader_check.py` are filed unchanged; the planted copies the reviewer ran
are filed as the unified diffs that reconstruct them, with their outputs. Not
retained: the extraction folder (the subject is `git show c4f6a0b77:<path>`)
and the full planted copies. Reviewer and grader are identified by role and
model only.
