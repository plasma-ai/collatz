---
name: theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3
desc: |
  Third refutation-charge whole-claim review of L115 as of 2026-09-18: the
  reviewer's report (verdict refutation-failed; seven findings, none a
  counterexample or an unsupported load-bearing step) with eight runnable
  legs and eight planted controls, and the separate grader's grade (PASS;
  tier 1 once L47, L497 and L498 stand at tier 1, promoted before L115),
  both by fresh-context sessions; the condition met at this landing in the
  order L47, L48, L498, L497, L115; the record L115's tier 1 cites.
tags: []
sources: []
created: 2026-09-18T07:10:00Z
updated: 2026-10-03T02:23:58Z
---

# theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/_index|..]]

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a1_blocks.out|a1_blocks.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a1_blocks.py|a1_blocks.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a2_colsums.json|a2_colsums.json]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a2_colsums_matrix.out|a2_colsums_matrix.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a2_colsums_matrix.py|a2_colsums_matrix.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a3_dp_anchor.out|a3_dp_anchor.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a3_dp_anchor.py|a3_dp_anchor.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a4_semantic.out|a4_semantic.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a4_semantic.py|a4_semantic.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a5_crossing.out|a5_crossing.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a5_crossing.py|a5_crossing.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a5b_deep_ledger.out|a5b_deep_ledger.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a5b_deep_ledger.py|a5b_deep_ledger.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a6_actual_word.out|a6_actual_word.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a6_actual_word.py|a6_actual_word.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/grade|grade]]: Grade of the third L115 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence checks
(the extraction exposure ruled immaterial), exact re-derivations of the
chaining step, the crossing, the share collapse and all sixteen cells,
reruns of the author evidence and the reviewer legs; grade PASS, tier 1
for L115 as of 2026-09-18T04:19:12Z effective only once L47, L497 and L498
stand at tier 1 with no stale mark, promoted before L115.

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/grader_spot.py|grader_spot.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/indep.py|indep.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/planted/_index|planted/]]: The eight planted controls of the third L115 review as unified diffs
against the frozen evidence as of 2026-09-18 (main.py and
util/fragments.py), each with its recorded full-mode and quick-mode
output: a wrong recorded certificate, a flipped block boundary, a moved
crossing, a ceiling bug at E >= 5 and a swapped ladder, each caught in
full mode, and three value-preserving mutations (letter order,
jump/non-jump swap, row sums) that pass by the reversal symmetry.

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/report|report]]: Third refutation-charge whole-claim review of L115 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): nine attacks, eight runnable
exact-arithmetic legs (the block family from the two-sided mechanical
word, all sixteen cells by dense matrix products, the (iii) existence
clause instantiated at J1, eight planted controls); verdict
refutation-failed, seven findings none a counterexample or an unsupported
load-bearing step, part (e) under both the frozen and the pending standing.

***

**Subject.** L115 as of 2026-09-18T04:19:12Z, the statement as repaired at
the second record's filing, read from a frozen extraction of these paths:
the `statement:` field of
`collatz/theory/models_computation/L115_bounded_excess_fragments/_index.md`
(lines 15 to 98, parts (i) to (v)) with the card's Conventions paragraph
(lines 147 to 166); `_proof.md`, `evidence/_index.md`, `evidence/main.py` and
`evidence/util/fragments.py`; the `statement:` fields of
`collatz/theory/models_computation/L47_survival_sturmian_cocycle/_index.md`,
`collatz/theory/models_computation/L497_m3_survival_growth_floor/_index.md`
and
`collatz/theory/models_computation/L498_m3_survival_upper_bound/_index.md`
at the same revision; the L47, L115, L497 and L498 rows of
`collatz/standing.md` as of 2026-09-18T04:19:12Z; `tools/__init__.py` and
`tools/core/harness.py`; `wiki/verification.md` and the Tiers section of
`wiki/anatomy.md`. The grader read the same subject as frozen bytes (the
paths as they stood on that date, read from the history), the extraction
folder and the reviewer's legs, byte-compared the extraction's `_proof.md`,
`evidence/_index.md`, `evidence/main.py` and `evidence/util/fragments.py`
with the frozen paths (identical) and its statement and Conventions sections
with the card's lines 15 to 98 and 147 to 166 (equal after the YAML dedent),
and found the L115 folder byte-identical between 2026-09-18T04:19:12Z and
2026-09-18T05:42:56Z.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) returned **refutation-failed**: every clause of the statement as
repaired survived nine attacks, each argued structurally disjoint from the
fourteen of the first cycle and the seventeen of the second. The block
family was derived from the two-sided lower mechanical word with no sorting
or factor scan (513 and 257 blocks, equal as sets to the evidence's, hit
exactly by the actual windows to j = 300,000); all sixteen certificate cells
were recomputed by explicit dense matrix products over that family and each
recorded pair shown to be the extreme passing member of the frozen threshold
ladder, the certified set {2, 4, 5, 6} and the crossing E0 = 12 recovered
from the reviewer's own column sums; the reviewer's own truncation was
anchored against brute force at k <= 16, E <= 10 and against the evidence's
tables at k <= 400; the class-level semantics were recounted from raw orbits
in all four rigs to k = 22 (m = 3) and k = 20 (m = 5), the first-dip census
included; the crossing J1 = 18409 was found by an upward scan and the
E0 = 12 incompatibility exhibited as an all-k contradiction first at
k = 431,883; the (iii) existence clause was instantiated exactly at J = J1
from the untruncated cocycle to level 36,818 (11,615 jump levels, the
telescoped ledger exact, the witnessed jump j* = 18411 exceeding the
pigeonhole bound by about 10^273, the four certified shares below their
stated bounds); both (ii) conclusions, the bracket and the window identity
were tested on the actual word to k = 6000; and eight planted mutations were
run against the author evidence, every value-changing one caught in full
mode. Seven findings, none a counterexample or an unsupported load-bearing
step: the frozen evidence has no leg comparing clause (ii)'s conclusions with
S_E(k), and clause (ii) still reads "an exact superset" (true), against an
assignment description of a pre-freeze pass that never landed (Finding 1);
clause (iii)'s "Nothing is asserted for E in {7,...,11}" is literally
contradicted by clause (ii)'s E = 7 and E = 8 cells and means that no
anti-coverage is asserted there (Finding 2); the proof's m = 5 paragraph
asserts positive limiting survivor mass without proof, in support of a
non-claim (Finding 3); the symbol R in clause (iii) is L498's constant and is
not defined inside the statement field (Finding 4); the share bound of (iii)
exceeds 1 at J1 for E in {4, 5, 6} (Finding 5); quick mode cannot see a
ceiling bug at E >= 5 for m = 3 (Finding 6); reversal and transposition leave
every certificate unchanged, which is why three planted mutations pass
(Finding 7). Part (e) was reported under both readings: failing under the
frozen standing (L47, L497 and L498 at tier 0) and passing under the pending
one, the grader to identify the applicable reading. The grader (separately
spawned fresh-context session, Claude Fable 5.1; `grade.md`) found every
contract part present, reran the author evidence from an extraction of the
tree as it stood on 2026-09-18T04:19:12Z (quick 20/20, full 37/37, exit 0),
re-derived by its own exact arithmetic (`grader_spot.py`) the (ii) chaining
step with the pre-repair failure at num/den = 3, the crossing and the share
collapse, the block family and all sixteen cells by a third route, and
clauses (i) and (iv) at small horizons, reran the reviewer's fast legs and
matched `a2_colsums.json` digit for digit at six cells, verified each finding
against the frozen bytes, and graded the report **PASS**: the verdict
refutation-failed is warranted. The grade asserts **tier 1 for L115 as of
2026-09-18T04:19:12Z, effective only under its ordering condition**: L47,
L497 and L498 each at tier at least 1 with no stale mark in the live ledger
at the moment this record is filed, each promoted before L115, the order
recorded on L115's card and on the three premise cards; at grading the
current reading applied and L115 stayed at tier 0. No tier 2: no Lean
declaration exists for L115.

**Independence.** The reviewer disclosed that the extraction's
`statement.md`, described as the statement field and its Conventions
paragraph, also carried the card body's Area frame, How to verify, Standing,
Roadmap and Research sections, read in one pass before the excess was
apparent: a defect in the commissioning extraction, not a reviewer action,
since repaired (the extraction now ends at the Conventions paragraph, the
grade's fourth condition). The grader confirmed the exposure in the
extraction folder (`statement.md`, 285 lines: the statement at lines 5 to
89, Conventions at 91 to 112, then the five card-body sections) and ruled it
**immaterial** to independence, accepting the report: the review-history
part of the exposed Standing prose is what a third-cycle assignment must
convey anyway (the contract's prior-cycle exception), and its exact cycle-1
witness is also written in the frozen `_proof.md`; the dependency-standing
narrative duplicates `standing_rows.md`, which was in the read set; the one
excluded-class item, the author's description of an unfiled verification
pass, restates what the frozen evidence program computes plus an L = 1024
probe of the zone E in {7, ..., 11}, where the statement asserts nothing and
which no attack, finding or derivation touches; nothing in the report could
only have come from the exposed sections, every attack being traceable to
the statement, proof, evidence and premise statements; and the report is
adversarial in substance, not a countersign. The grade records the ruling so
that a later reader need not re-litigate it, and says that a future reviewer
who receives such a file is contaminated in the contract's sense unless a
grader can make this materiality finding, which should not be relied on.
Other independence facts: fresh context; no authorship or collaboration on
L115 or its premises; no messages, no delegation, no tree search; nothing
under the review worktree or the main checkout edited; the frozen commit
resolves and the four compared subject files are byte-identical to it. The
reviewer also disclosed that the assignment described a pre-freeze surface
pass absent from the frozen bytes and reviewed the bytes as frozen; Finding 1
records the consequence.

**Dependency rows.** The report read `standing_rows.md` as of
2026-09-18T04:19:12Z, and the grader the live ledger as of
2026-09-18T05:42:56Z and the frozen table alike: L47, L497 and L498 all
`proved`, tier 0, no stale mark. Load-bearing consumption,
from the frozen proof and checked by both against the premise statement
fields: L47(iii), the local Terras bijection, for the class-level clause of
(i) and the realization clause of (iv), and L47(iv), the jump-level identity,
for the telescoping in (iii); L497(i), the block superset, for every (ii)
certificate; L497(iii), the floor, and L498(b) with (c), the decay bound, for
(iii); the proof uses no more than the premise statements state. At this
filing the three rows move to tier 1 in this same landing, each on a filed
graded refutation-charge record as of 2026-09-18T04:19:12Z, promoted in
the order L47 (outright), L48 (after L47), L498 (after L47), L497 (after L47
and L498, its grade's scope remark naming L48 as well), then L115:
`collatz/theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review/`,
`collatz/theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review/`,
`collatz/theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review/`
and
`collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review/`.
The ledger regenerated at this landing reads L47, L497 and L498 at tier 1
with no stale mark.

**Standing.** The grade's ordering condition is met at this landing and
governs (`wiki/verification.md`: a grade written conditional on a premise's
tier is governed by its condition): L47, L497 and L498 stand at tier 1 with
no stale mark, each promoted before L115, and the L115 subject paths are
byte-identical to their text of 2026-09-18T04:19:12Z (the L115 folder was
byte-identical to its text of that date before this filing; this filing
changes the card's `tier:` line and body and adds this record and its row in
the `verify/` index, no reviewed byte). The acceptance is therefore in force
from this landing: L115 stands at tier 1 citing `grade.md` and `report.md`,
fifth in the order L47, L48, L498, L497, L115, recorded on this page and on
the card; the card asserts no tier of its own, and this filing supplies none.
Should L47, L497 or L498 be refuted or return to open, L115 becomes stale
under the standing rules; should any of them later fall to tier 0 only for
want of a retained record, the acceptance stays in force and the card
discloses the premise's live standing.

**Scope of the acceptance.** The acceptance covers the `statement:` field,
the Conventions paragraph, `_proof.md`, `evidence/_index.md`,
`evidence/main.py` and `evidence/util/fragments.py` of L115 exactly as they
stood on 2026-09-18T04:19:12Z; all six are unchanged at this filing (on
2026-10-02 `evidence/_index.md` differs from that text only by its generated
`verify/` row and `updated:` stamp). The report's wording
suggestions (Findings 2 and 4), the proof's m = 5 remark (Finding 3) and the
evidence leg Finding 1 recommends (both (ii) conclusions against S_E(k) at
every certified cell, with a card sentence that `--quick` recomputes no
window certificates) are not acted on here; each is an edit to a reviewed
byte, and when one is made the card's standing line must say that the
current text differs from the reviewed text and by exactly what.

**Legs.** Every leg of the review is retained. `indep.py` is the reviewer's
own constructions, written from the frozen statement text and not from
`util/fragments.py`: the exact floor of d log_m 2 for any integer d, nu, the
two-sided mechanical letter, the driving word, the L + 1 two-sided windows,
the untruncated cocycle, the ceiling-E truncation and the (E+1)x(E+1) step
matrices. `a1_blocks.py` (attack A1) derives the block family from the
two-sided word and compares it as a set with the evidence's
`interval_blocks`, then scans the actual windows to j = 300,000.
`a2_colsums_matrix.py` (A2) computes all sixteen cells by dense matrix
products over that family, tests each recorded pair as single integer
inequalities and as the ladder's extreme passing member, and writes the
exact column-sum extremes to `a2_colsums.json`. `a3_dp_anchor.py` (A3)
anchors the reviewer's truncation against its own brute force at k <= 16,
E <= 10 and against the evidence's `truncated_levels` and `full_levels` at
k <= 400, with the ledger, monotonicity, gate and death-ledger checks and
the level-1 convention. `a4_semantic.py` (A4) recounts confined classes,
never-dipped classes, first dips and the balanced ray from raw T-orbits,
vectorized over all residues, in all four rigs. `a5_crossing.py` (A5) checks
the two forms of P(J), finds J1 by an upward scan, verifies the constants
and the share algebra, and exhibits the E0 = 12 all-k contradiction.
`a5b_deep_ledger.py` (A5b) instantiates the (iii) existence clause exactly at
J = J1 and eight smaller J from the cocycle to level 36,818, with the floor
at every 512 <= k <= 36,818 and the L498 bound at sampled k.
`a6_actual_word.py` (A6) tests the window identity, the bracket, both (ii)
conclusions and the proof's raw chaining bounds on the actual word to
k = 6000 in every cell, reading `a2_colsums.json`. `grader_spot.py` is the
grader's spot-check, written from the statement and proof text without
importing the evidence builders. The `.out` files are the reviewer's
recorded outputs. `indep.py` imports numpy at module level, so every leg that
imports it — `a1_blocks.py`, `a2_colsums_matrix.py`, `a3_dp_anchor.py`,
`a4_semantic.py`, `a5b_deep_ledger.py` and `a6_actual_word.py` — needs
numpy, which is not among the repository's declared dependencies
(`pyproject.toml` lists `plasma-wiki` and `typer` only as of
2026-09-18T04:19:12Z), so these run under a Python that has numpy, not the
repository's `.venv`; `a5_crossing.py` and `grader_spot.py` are standard
library only. `a1_blocks.py` and `a3_dp_anchor.py` import the author's
`util.fragments` from the live evidence folder (unchanged since
2026-09-18T04:19:12Z) for comparison only. Each leg resolves what it needs
from its own location, so it runs from anywhere; from the repository root,
`a2_colsums_matrix.py` before `a6_actual_word.py`:

```sh
python3 collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a1_blocks.py
python3 collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a3_dp_anchor.py
python3 collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a5_crossing.py
python3 collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a2_colsums_matrix.py
python3 collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a4_semantic.py
python3 collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a6_actual_word.py
python3 collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/a5b_deep_ledger.py
python3 collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/grader_spot.py
```

`a5_crossing.py` and `grader_spot.py` check with `assert` and exit 1 on a
failure; `grader_spot.py` ends `GRADER SPOT-CHECK: ALL OK`. The other legs
print `True` or `False` per check and end `ALL OK` or `SOME CHECK FAILED`
(`a1_blocks.py` prints its three per-rig facts; `a2_colsums_matrix.py` ends
`ALL SIXTEEN CELLS MATCH AND ARE LADDER-EXTREME` or `MISMATCH FOUND`) and
exit 0 whenever they run to completion, so their verdict is the final line,
not the exit code. `a5b_deep_ledger.py` ran about six minutes for the
reviewer and about fourteen minutes at this filing under concurrent load;
the rest run under twenty seconds each. At this filing all eight ran from
the repository root with Python 3.13 and numpy 2.5.1 and exited 0 with their
verdict lines; each output is identical to its recorded file apart from
timings
(`a2_colsums_matrix.py`'s per-cell lines arrive in the order its worker pool
finishes them), and the rerun rewrote `a2_colsums.json` byte-identical to the
filed file. The planted controls and their reconstruction are described on
[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/planted/_index|the
planted/ page]].

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as of
2026-09-18T04:19:12Z under the full report contract: restatement, a
checklist with every mode and pattern given a verdict, three re-derived
weakest steps, the strongest attack (the sixteen cells by a new primitive
over a newly constructed family, with the exact instantiation of (iii) at
J1), the dependency reading under both standings, and nine attacks with
runnable legs and planted controls. The grade's PASS is the tier-1
acceptance of the whole statement, in force under its ordering condition as
recorded above. It does not review L47, L497 or L498, whose statement fields
were read as stated and whose inequalities were instantiated as data only at
the levels the argument uses; it does not check the proof's m = 5 side
remark beyond a numerical probe (Finding 3); its computational horizons are
as the report's Limitations state, the infinite-k content resting on the
re-derived proofs; and it asserts no tier 2.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the grader's
texts with wiki front matter prepended. Inside the report's Subject block, the
review worktree is named neutrally ("a read-only worktree of that revision"),
the extraction folder is described ("a frozen extraction folder in scratch, not
filed") instead of located, and the code-location item names this folder in
place of the reviewer's scratch location, runs the legs from it, describes the
planted controls in their filed form (patches, with the reconstruction on the
`planted/` page) and says the code is retained here where it said the code lived
in scratch pending filing; three lists in the report that opened directly under
a paragraph line (the A7 controls, the canonical failure modes and the named
patterns) are opened after a blank line (whitespace only). Inside the grade, the
Report graded line names `report.md` in this folder, the Subject line names the
review worktree neutrally, the section 3 parenthetical on `grader_spot.py` drops
"in scratch for the integrator", the section 4 ledger line drops the main
checkout's path, and the closing Subject facts line places `grader_spot.py` in
this folder. No mathematical sentence, count, finding, verdict or condition
changed; the report's Limitations sentence that its code "lives in scratch"
describes the review time, and the A7 heading's "eight mutated copies under
`planted/`" names the form the reviewer ran, the filed form being the patches
described on the `planted/` page. In the six legs that put scratch folders on
`sys.path`, the evidence folder is resolved from the file's own location with
`pathlib` (the repository root as `parents[7]`) and the record folder as the
file's own folder, `Path` is imported, and `a2_colsums_matrix.py` writes and
`a6_actual_word.py` reads `a2_colsums.json` beside themselves; no check changed.
In `planted/p7_ladder.full.out`, the scratch prefix of the mutated copy's path
in the three traceback lines is replaced by `planted/p7_ladder/`, the path the
reconstruction produces. `indep.py`, `a5_crossing.py`, `grader_spot.py`, the
other outputs and `a2_colsums.json` are filed unchanged. Not retained: the
extraction folder (the subject is the named paths as they stood on
2026-09-18T04:19:12Z; no copy of that date is retained) and the mutated copies
themselves (reconstructible from the patches). Reviewer and grader are
identified by role and model only.
