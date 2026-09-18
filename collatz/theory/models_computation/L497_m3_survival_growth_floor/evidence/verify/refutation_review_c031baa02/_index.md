---
name: theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02
desc: |
  Independent refutation-charge whole-claim review of L497 at c031baa02
  from a frozen extraction: the reviewer's report (verdict
  refutation-failed; five findings, none a counterexample or an unproved
  load-bearing step) with eight scripts, a planted-controls runner and
  eighteen mutants (fifteen trip the author evidence, three equivalent
  edits stay green), and the separate grader's grade (PASS; tier 1 once
  L47 and L498 stand at tier 1, met at this landing in the order L47, L48,
  L498, L497).
tags: []
sources: []
created: 2026-09-18T07:10:00Z
updated: 2026-09-18T07:10:00Z
---

# theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/_index|..]]

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/clause_iv_and_word.py|clause_iv_and_word.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/discontinuity_check.py|discontinuity_check.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/display_precision.py|display_precision.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/grade|grade]]: Grade of the L497 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence
checks (the disclosed exposure to card-body prose ruled no breach),
the grader's own re-derivation of the partition coverage and the
chaining step with a third-route check, reruns of the author evidence,
the reviewer's legs and the planted controls; grade PASS, tier 1
asserted for L497 at c031baa02 once L47 and L498 stand at tier 1.

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/grader_check.py|grader_check.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/indep_blocks.out|indep_blocks.out]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/indep_blocks.py|indep_blocks.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/indep_colsums.py|indep_colsums.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/indep_counts.py|indep_counts.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutant_probe.py|mutant_probe.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/_index|mutants/]]: The eighteen planted controls of the L497 refutation-charge review at
c031baa02, filed as unified diffs against the frozen evidence/main.py:
fifteen one-edit mutants that each trip at least one leg of the author
evidence in quick mode, and three equivalent edits (right_endpoint_rule,
ge_rule, probe_ge) that stay green by design; each is reconstructed with
patch and run with --quick.

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/planted_controls.sh|planted_controls.sh]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/report|report]]: Refutation-charge whole-claim review of L497 at revision c031baa02 by a
fresh-context session (Claude Fable 5.1): the breakpoint partition, the
block rule, shift monotonicity, the chaining step and the exponent
algebra re-derived; blocks, certificate constants and floors to k = 720
recomputed by structurally different routes; fifteen planted controls;
verdict refutation-failed, five findings, none a counterexample or an
unproved load-bearing step.

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/terras_check.py|terras_check.py]]: ...

***

**Subject.** L497 at revision `c031baa02`
(`c031baa02d081bfea059f8ada763a69f98a3db02`), read from a frozen
extraction of these paths, so that the card file was not opened: the
`statement:` field of
`collatz/theory/models_computation/L497_m3_survival_growth_floor/_index.md`
(card lines 14 to 44; status proved, tier 0,
`depends_on: [L47, L48, L498]`) with the card's Conventions and Scope
paragraphs (lines 87 to 126), `_proof.md`, `evidence/_index.md` and
`evidence/main.py`; the `statement:` fields of the premises
`collatz/theory/models_computation/L47_survival_sturmian_cocycle/_index.md`,
`collatz/theory/models_computation/L48_b_blindness_theorem/_index.md` and
`collatz/theory/models_computation/L498_m3_survival_upper_bound/_index.md`;
the rows of L47, L48, L497 and L498 in `collatz/standing.md` at that
revision; `wiki/verification.md` in full, the Evidence and Tiers sections
of `wiki/anatomy.md`, the parts of `tools/` the author evidence imports,
and the word and map helpers (`class_word`, `t_step`) used in one probe
of the class reading. Excluded from the read set and not opened:
`evidence/verify/` (the earlier second-route checker filed beside this
record), every other card, research pages, reviews and grades, and the
live ledger. The grader read the same subject from a read-only worktree
at `c031baa02`, the reviewer's scripts, the frozen extraction, the grade
and tier lines and the dependency-reading and conditions sections of the
sibling grades for L47, L48 and L498, and the live ledger rows at the
main checkout.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) returned **refutation-failed** on the whole statement:
clauses (i) to (iv) survived every attack. The left-endpoint block rule,
the discontinuity bookkeeping and the interiority of (i) were re-derived
(the pulled-back arc indicator is right-continuous, so the value on each
open cell is the value at its left breakpoint) and checked exactly
(adjacent-cell letter flips at four window lengths; no P(j), j <= 6000,
a breakpoint); the shift injection, saturation and strictness of (ii)
were re-derived and checked by dominance DP, explicit matrix products and
brute force at L <= 14; the transfer identity, the chaining, the
monotonicity of N_m and the exponent algebra of (iii) were re-derived and
checked to k = 720; (iv) was compared clause by clause with L498's
statement field and its r3 interval recomputed by integers. The strongest
attack targeted the wrap cell [max breakpoint, 1), the argmin cell of both
rigs: every cell's block was rebuilt as the window at the cell's first
visiting index, with cells located by bisection on the exact rationals
2^d / m^{f(d)} and no evaluation rule at all, and agreed with the author's
cell by cell (all cells visited by j <= 1054 and j <= 339), and five
mutants of the rule each tripped legs A, B or D. The reproduction leg is
structurally disjoint from the author's routes (visiting-index blocks
against the endpoint rule with a sign comparator; a dominance count over
the absolute ones-count against the excess DP and the backward covector;
the raw survival table against the word-driven recursion) and reproduced
B(3,512) (144 digits, bit length 477) and B(5,256) (77 digits, bit length
254), both threshold inequalities, both failing controls, and the
displayed floors exactly for k = 1..720. The author evidence reran from
the extraction in both modes (exit 0, `ALL CHECKS PASS (29 checks)`).
Five findings, none a counterexample or an unproved load-bearing step:
the proof's display conversion in (iii) is valid as written only for
k >= L, the k < L case closing by N_m(k) >= 1 (Finding 1); the
interiority argument of (i) covers the windows at j >= 1, the j = 0
window sitting at the breakpoint P(0) and equal to the block of cell 0 by
the same right-continuity (Finding 2); `word_prefix` in
`evidence/main.py` returns first letter 1 where the statement's s_1 = 0,
an index no check consumes (Finding 3); the Scope paragraph's display
"~1.907" for B(3,512)^(1/512) should read ~1.905, the root lying in
[2^(476/512), 2^(477/512)) (Finding 4); and L47 (ii),(iii) and L498
(b),(c) are consumed outright while reading tier 0 at `c031baa02`, L48
being a scope remark covered by L47 (iii) (Finding 5), so part (e) failed
under the frozen ledger and passes under the prospective one. The grader
(separately spawned fresh-context session, Claude Fable 5.1; `grade.md`)
found every contract part present, resolved the exposure disclosed below,
recomputed the frozen-subject check, reran the author evidence (exit 0,
29 checks in both modes), re-derived the partition coverage and the
chaining step, recomputed the blocks, column sums, certificate constants,
thresholds and floors by a third route (`grader_check.py`), reran every
reviewer leg and all eighteen mutants with exactly the counts the report
lists, confirmed all five findings, and graded the report **PASS**, with
**tier 1 asserted for L497 at `c031baa02`, effective if and only if L47
and L498 stand at tier at least 1 with no stale mark in the live ledger
at filing, promoted first**; under the live ledger at grading (all three
consumed rows at tier 0) no tier was conferred.

**Independence.** The reviewer disclosed two exposures: the extraction's
`statement.md` carried, beyond the statement field and the Conventions
and Scope paragraphs, the card's Area frame, How to verify, Standing,
Roadmap and Research paragraphs, and `evidence/_index.md` describes the
excluded `verify/` folder in a seven-line paragraph; both describe, in
prose, the earlier checker's routes (own breakpoint comparator, wrap-aware
arc membership, collapse-optimized column-sum DP, certificate constants
recomputed, floors checked against DP counts to k <= 600/700) and its
outcome. The grader ruled the exposure no breach: the prose is committed
content of the frozen subject page, not private plans, a sibling verdict
or motivating narrative under the contract's Exclusions; the checklist
item "Verifier quotations are claims" requires a whole-claim reviewer to
read exactly such sentences; the reviewer used none of the routes named
there (its blocks come from visiting indices with no comparator and no
arc-membership test, its column sums from a dominance count, its counts
from the raw table); and the exposure carried no mathematics beyond the
claim page. **Independence stands.** The cause was a defect in the
commissioning extraction, which carried more of the card body than the
statement field and the Conventions paragraph; the extraction has since
been repaired and now ends at the Conventions paragraph. Nothing was
delegated, sent or received; the frozen subject stayed unchanged (the
commit resolves; the extraction's `_proof.md`, `evidence/_index.md` and
`evidence/main.py` are byte-identical to `git show c031baa02:<path>`, and
its statement body equals card lines 14 to 44 after whitespace
normalization), as both the report and the grade recomputed.

**Dependency rows.** The report read `collatz/standing.md` at
`c031baa02`: L47 proved, tier 0; L48 proved, tier 0; L498 proved, tier 0;
L497 proved, tier 0; no stale mark on any row. The grader read the live
ledger at grading, the main checkout then at `c031baa02`, and found the
same rows. Consumption, from the frozen bytes: L47 (ii), the transfer
matrices and the base vector, and L47 (iii), the class reading in the
statement field, are load-bearing; L498 (b),(c) is load-bearing for
clause (iv) alone; L48 is the cited home of b-blindness, classified by
the reviewer and the grader as a scope remark whose content L47 (iii)
already carries (every object in the statement is defined without b), so
its tier does not gate L497. At this filing the three rows move on filed
graded refutation-charge records at the same subject revision, promoted
in the order L47, L48, L498, then L497: L47 on
`collatz/theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/`
(grade PASS, tier 1 outright); L48 on
`collatz/theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/`
(grade PASS, tier 1 behind L47); L498 on
`collatz/theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review_c031baa02/`
(grade PASS, tier 1 behind L47). No row carries a stale mark. The ledger
regenerated at this landing reads all four rows at tier 1.

**Conversion and standing.** The grade's first condition is met at this
landing and governs (`wiki/verification.md`: a grade written conditional
on a premise's tier is governed by its condition, and separate reports
accepted together promote the cited claim first and record the order on
both cards). `git diff c031baa02 HEAD -- collatz/theory/models_computation/L497_m3_survival_growth_floor`
was empty before this filing, so the statement field, `_proof.md`,
`evidence/_index.md` and `evidence/main.py` are the reviewed bytes, and
the report's mathematical content is unchanged (its filing edits are
disclosed below). The conversion is recorded here at filing by the
integrator, distinct from the author, the reviewer and the grader,
against the ledger regenerated at this landing; the author records
nothing. The card records tier 1 citing `grade.md` under that condition,
fourth in the order L47, L48, L498, L497, recorded on this page and on
the card; the card asserts no tier of its own, and this filing supplies
none. Should L47 or L498 be refuted or return to open, L497 becomes stale
under the standing rules; should either later fall to tier 0 only for
want of a retained record, the acceptance stays in force and the card
discloses the premise's live standing.

**Reviewed bytes and the findings.** This filing changes the card's
`tier:` line and body (Standing, the Roadmap's tier item, and in the
Scope paragraph the tier sentence and the display),
`evidence/verify/_index.md` (desc and body), adds this folder, and lets
the wiki regenerate the `verify/` row of `evidence/_index.md` from the
verify page's desc; the statement field, `_proof.md` and
`evidence/main.py` are byte-identical to `c031baa02`. Of the grade's
fifth condition only the Scope display is repaired ("~1.907" to
"~1.905", the root placed between 2^(476/512) and 2^(477/512);
Finding 4), a card-body sentence outside the reviewed bytes.
The proof's k < L case split and j = 0 remark (Findings 1 and 2) and
`word_prefix`'s first letter (Finding 3) are recorded on the card's
standing line and not made, so the proof and evidence bytes stay the
reviewed ones; any later edit to them is disclosed on the card's standing
line.

**Legs.** The reviewer's eight Python scripts, its planted-controls
runner and the grader's check are filed as written apart from the path
maintenance below; every decision is an exact integer or `Fraction`
comparison (the two float prints in `display_precision.py` are marked
display only). `indep_blocks.py` (leg 1) rebuilds every interval block
as the window at each cell's first visiting index, cells located by
bisection on the exact rationals 2^d / m^{f(d)}, and checks interiority
to j = 6000, cell-by-cell agreement with the author's blocks, the j = 0
window, Sturmian balance and, at L <= 64, equality with the distinct
factors of a long prefix. `indep_colsums.py` (leg 2) computes column
sums by a dominance count over the absolute ones-count, cross-validated
by explicit matrix products and brute force at L <= 14, and recomputes
B(3,512), B(5,256), both thresholds and both failing controls.
`indep_counts.py` (leg 3) builds N_m(k) from the raw survival table with
no word and no excess and checks the exact floors and the chaining to
k = 720, the transfer identity to j = 60 and the uniform (iii) for
L = 1..24 to k = 400. `planted_controls.sh` (leg 4) regenerates twelve
of the eighteen planted mutants from the frozen program in a temporary
directory and runs each in quick mode; `mutants/` holds all eighteen as
unified diffs with the reconstruction line, and `mutant_probe.py` shows
why `right_endpoint_rule` stays green (the same block set rotated by
one) when given a reconstructed copy's path. `clause_iv_and_word.py`
(leg 5) checks clause (iv)'s r3 interval by integers and that no check
of the author evidence consumes `word[0]`; `terras_check.py` checks the
class reading in all four rigs to k = 12 with the reviewer's own parity
words and `tools.class_word`; `discontinuity_check.py` checks which
letters flip between adjacent cells; `display_precision.py` brackets
B^(1/L) to six decimals (Finding 4); `grader_check.py` is the grader's
third route (a plain excess walk for the column sums, the raw table for
the counts). The scripts that import the author's program resolve
`evidence/` from their own location and need the repository's `.venv`
for `tools`; legs 3 and 5, `terras_check.py` and `discontinuity_check.py`
import their siblings by file name, which Python resolves from the
script's own folder, so each runs from anywhere by path. From the
repository root:

```sh
uv run --no-sync python collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/indep_blocks.py
uv run --no-sync python collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/indep_colsums.py
uv run --no-sync python collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/indep_counts.py
uv run --no-sync sh collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/planted_controls.sh
uv run --no-sync python collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/clause_iv_and_word.py
uv run --no-sync python collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/terras_check.py
uv run --no-sync python collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/discontinuity_check.py
uv run --no-sync python collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/display_precision.py
uv run --no-sync python collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/grader_check.py
uv run --no-sync python collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutant_probe.py <scratch>/right_endpoint_rule.py
```

Each Python leg prints one `[ok]` line per check and ends `ALL OK`,
exit 0 (`indep_blocks.py` 78 lines, `indep_colsums.py` 47 lines plus
one `[MISMATCH] FINDING PROBE` line that is Finding 4 and not
exit-determining, `indep_counts.py` 21, `clause_iv_and_word.py` 14,
`terras_check.py` 4, `discontinuity_check.py` 6, `grader_check.py` 25);
a failed check prints `[FAIL]` and the leg exits 1.
`display_precision.py` prints the brackets
`B^(1/L) in [1905251, 1905252) / 10^6` (m = 3) and
`[1986490, 1986491) / 10^6` (m = 5) with the argmin cells and has no
exit-determining check. `planted_controls.sh` prints an `[ok]` line
with the failing-check count for ten red mutants,
`[BAD] mutant right_endpoint_rule exit 0 (stayed green)`,
`[ok] probe_ge stayed green`, ends `SOME MUTANT STAYED GREEN` and exits
1 by design. `mutant_probe.py` takes the path of a copy reconstructed
from `mutants/right_endpoint_rule.patch` by the `mutants/` page's line
(`<scratch>` above stands for that scratch folder), prints four lines
ending `mutant is original rotated by one: True` and exits 0; its
default, `mutants/right_endpoint_rule.py` beside it, exists only once
the copy is reconstructed there, since the tree holds the diff alone. At
this filing every leg ran from the repository root with Python 3.12 and
exited so: `indep_blocks.py` in about six minutes, `indep_counts.py` in
61 s, `indep_colsums.py` in 14 s, `discontinuity_check.py` in 12 s,
`grader_check.py` in 3 s, `display_precision.py` in 3 s, the others in
under a second; all eighteen reconstructed mutants ran in quick mode
with the exit codes and failing-check counts the `mutants/` page lists;
`mutant_probe.py` printed `mutant is original rotated by one: True` for
all four rigs; and the author evidence ran in both modes and ended
`ALL CHECKS PASS (29 checks)`, exit 0. `indep_blocks.out` is the
grader's recorded output of leg 1, ending in an `exit=0` line that the
capture appended and the script does not print.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence at `c031baa02` under
the full contract, on a read set that excluded the card body, research
pages, every prior report and grade and `evidence/verify/`: the earlier
second-route checker `iv_l437.py` filed beside this record was not
opened, so the card's description of it and the Conventions sentence "No
floats appear anywhere in this folder" were checked only as far as
`main.py`. It does not review L47's, L48's or L498's proofs: L47 (ii)
was re-derived from the survival definition and L47 (iii) checked to
k = 12 by the reviewer's own parity words, L498's r3 interval was
recomputed, and none of that lifts those tiers, which rest on their own
records. The Scope sentence that L493's bound is strictly stronger
asymptotically was outside the read set and is unchecked. Tier 2 is not
in reach: no Lean declaration exists for L497.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report, the
review worktree and the extraction folder are named neutrally ("a
read-only worktree of that revision", "the frozen extraction of L497 at
`c031baa02`"), the code-location bullet names this folder in place of
the scratch work folder it named at review time (its sentences calling
the code scratch to be preserved describe that time), the rerun bullet
gives the filed rerun form in place of the scratch one (re-wrapped,
whitespace only beyond that), and the independence section names the
main checkout in place of its path. Inside the grade, the subject line's
worktree placeholder is reworded, the read set names the reviewer's
scripts beside the report and the frozen extraction in place of scratch
folders, and the grader's script and the mutants are named without their
staging-folder prefixes. No mathematical sentence, count, finding or
verdict changed. In the seven scripts that import the author's program
(all but `indep_counts.py` and `terras_check.py`), the `sys.path` insert
that named the extraction or a review checkout now resolves `evidence/`
from the script's own location (the repository root as `parents[7]`) and
imports `Path`; `mutant_probe.py` takes the mutant's path as its
argument in place of a path relative to the working directory, its
default being `mutants/right_endpoint_rule.py` beside it, which exists
only once the copy is reconstructed there; `planted_controls.sh` takes
the frozen program from `../../main.py`, writes its copies to a
temporary directory and puts the repository root on `PYTHONPATH`, all
computed from its own location. No check changed. The mutants are filed
as diffs rather than as copies of the author's program; the reviewer's
and grader's bytecode caches are not filed. Reviewer and grader are
identified by role and model only.
