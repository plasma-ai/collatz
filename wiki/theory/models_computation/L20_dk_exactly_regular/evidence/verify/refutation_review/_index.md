---
name: theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L20 as of 2026-09-18: the
  reviewer's report (verdict refutation-failed; eight findings, none a
  counterexample or an unproved load-bearing step) with two runnable legs
  and seven planted controls, and the separate grader's grade (PASS; the
  tier-1 acceptance, no premise condition) with the grader's own check,
  both by fresh-context sessions identified by role and model; tier 1 for
  the statement before its 2026-10-07 repair only.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-10-07T22:04:42Z
---

# theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/_index|..]]

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/author_full.log|author_full.log]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/author_quick.log|author_quick.log]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/extras.log|extras.log]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/extras.py|extras.py]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/grade|grade]]: Grade of the L20 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence
checks, hand re-derivations of the threshold form, the per-class collapse
and the tail residuals, the nine minimal counts recomputed by an own
machine with a pairwise distinguishability certificate, reruns of the
author evidence, the reviewer's legs and the retained harness; grade PASS,
tier 1 for L20 as of 2026-09-18, no premise condition, no tier 2.

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/grader_check.log|grader_check.log]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/grader_check.py|grader_check.py]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/independent.log|independent.log]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/l20_independent.py|l20_independent.py]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/planted/_index|planted/]]: The seven planted controls of the L20 review as unified diffs against the
frozen evidence as of 2026-09-18 (main.py and util/dk_dfa.py), each with
its recorded quick-mode output: a wrong table entry, floor for ceil in
M_c, a non-strict orbit oracle, N_p off by one, a flipped comparator
saturation bit, and trie and tail acceptance without canonicity -- every
one caught, exit 1.

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L20 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): ten attacks, runnable
exact-arithmetic legs (own thresholds and census, the collapse against
the orbit oracle, a value-tracking DFA, four minimization routes, a
product walk proving language equivalence with the author's machine) and
seven planted controls; verdict refutation-failed, eight findings none a
counterexample or an unproved load-bearing step, part (e) vacuous.

***

**Subject.** L20 as of 2026-09-18, read from a frozen extraction
of these paths: the `statement:` field of
`wiki/theory/models_computation/L20_dk_exactly_regular/_index.md` with the
card's Conventions and Scope paragraphs (the card itself was not opened);
`_proof.md`; `evidence/_index.md` less its one paragraph linking
`evidence/verify/`, which the preparer removed as excluded material;
`evidence/main.py` and `evidence/util/dk_dfa.py`; the L20 row of
`wiki/standing.md` as of 2026-09-18 (`standing_rows.md`); and, as required
input, `tools/` at the same revision (`__init__.py`, `core/maps.py`,
`core/orbits.py`, `core/words.py`, `core/harness.py` and the import lines of
`cli/*.py`), with `docs/verification.md` and the Tiers section of
`docs/anatomy.md` as the contract. The reviewer checked `_proof.md`,
`evidence/main.py` and `evidence/util/dk_dfa.py` byte-identical to those
paths as they stood on 2026-09-18 and left `evidence/_index.md` undiffed to
avoid the excluded paragraph; the grader repeated the comparison, found
`evidence/_index.md` to differ by exactly that paragraph, and found the
statement field and the two paragraphs verbatim the card's text of that
date. The extraction is not retained, the subject being the named paths as
they stood on 2026-09-18 (no copy of that date is retained); the preparer's
note in it described only the extraction's construction and carried no
mathematical content.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) returned **refutation-failed** after ten attacks. Every proof
step was re-derived by hand before any code ran (Steps 0 to 3 and the
construction), and the k = 2 machine was found by a hand Myhill-Nerode
computation (D_2 = evens u {n = 1 mod 4, n >= 5}; five residuals L_2, B, 0B,
A and the empty one). The author evidence ran verbatim (quick 22 checks, full
44 checks, exit 0). The reviewer's own legs rebuilt the claim by routes
sharing no primitive with the page: an own orbit oracle, own class words
(Terras tested directly by two representatives per class), an own affine
recursion and N_c, M_c, with M_c equal to the least member found by direct
orbit scan for every class at every even k <= 18 and the census exactly
{0, 1} (leg A); the per-class collapse against the oracle exhaustively to
n <= 2^20 per k, at 24 fixed high parts up to 65537 for every class, on
20000 fixed-seed pseudo-random n < 2^64 per k, with the affine and threshold
identities re-derived on n <= 2^13 and sigma(1) undefined to 10^4 steps
(leg B); a structurally different DFA, a depth-k trie followed by a
value-tracking tail instead of the page's relation comparator, agreeing with
the oracle on the same ranges and rejecting the empty word and every
non-canonical word tested (leg C); the nine minimal counts by Hopcroft's
algorithm, the reviewer's own Moore refinement, Brzozowski's double reversal
for k <= 10, and a direct Myhill-Nerode residual census that builds no
automaton, all giving 5, 7, 10, 25, 38, 75, 118, 352, 645 (leg D); and a
breadth-first product walk proving the reviewer's DFA and the author's
`build_dfa(k)` recognize the same language for all words at every even
k <= 18, with each side's minimizer on the other's machine giving the claimed
counts and the proof table's constructed column reproduced (leg E). Seven
planted controls on the author harness each exited 1 (attack 9). Eight
findings, none a counterexample, an unproved load-bearing step or a
checklist failure: the proof's Step 0 Terras sentence says v_0 where v_j is
meant and calls 3^a 2^j odd, the argument being correct as re-derived (F1);
the card's Scope paragraph places the threshold trichotomy in "step 2" where
it is Step 1 of `_proof.md` (F2); the statement's "every class c, M_c is 0 or
1" is defined only for classes with a dip level, the forced reading, and
"dip level" and N_c are defined only in the proof (F3); the class description
admits n = 0 for c = 0, which M_0 = 1 excludes (F4); the DFA-vs-oracle legs
feed only canonical words, so canonicity is checked only through the count
table and not at k = 2, and the two M_c = 1 thresholds are exercised only by
the census leg, both properties holding for the frozen bytes (F5); at every
even k <= 18 the M_c = 1 classes are exactly c = 0 and c = 1, data not
claimed (F6); the `stopping_time(1, max_steps=1000) is None` check reads a
step cap as "undefined" for a trivial fact (F7); and full-mode runtime
8.4 s against the docstring's "~13 s", with the check counts 22 and 44 as
printed (F8). The grader (separately spawned fresh-context session, Claude
Fable 5.1; `grade.md`) found every contract part present and independence
established, re-derived by hand the threshold form and the per-class collapse
(Steps 1 and 3), the tail residuals that give the count decomposition, and
the k = 2 machine, recomputed the nine counts by its own machine (a boolean
geq/last tail) and its own partition refinement with a backward-BFS
distinguishability certificate for every pair of minimized states
(`grader_check.py`), read the reviewer's census, ray and product-walk code
for faithfulness, reran the author evidence from an extraction of the tree as
it stood on 2026-09-18 (quick 22/22, full 44/44, exit 0), the reviewer's legs
(161 `[ok]` lines, exit 0) and the retained harness `evidence/verify/run.py`
(six legs, exit 0), checked each finding against the frozen bytes, and graded
the report **PASS**: the verdict refutation-failed is warranted. The grade
asserts **tier 1 for L20 as of 2026-09-18**; no tier 2, no Lean declaration
existing for L20.

**Independence.** Fresh context on both sides: the reviewer was given only the
assignment, the extraction, the two law pages and `tools/`, had not built on,
helped construct or previously reviewed L20, received no messages, used no
delegation, ran no tree search and edited nothing under the review worktree
or the main checkout; the grader was spawned separately with only its
assignment. The preparer's removals from the reviewer's subject are the
card body beyond the statement field and its Conventions and Scope
paragraphs (Significance, Area frame, How to verify, Standing, Roadmap, Next,
Research and the front-matter tier) and the `evidence/_index.md` paragraph
linking `evidence/verify/`; the retained harness under `evidence/verify/`
and the earlier round's narrative were not read. Exposure: none disclosed,
none found by the grader's content test (the card's Standing prose, the
harness's "third comparator semantics", the Shallit-Wilson anchor and the
research doors are absent from the report; the reviewer's tail construction
differs from both the author's comparator and the harness's boolean flag). No
materiality ruling was needed.

**Dependency rows.** `depends_on` is empty. From the frozen proof and
statement no claim is consumed as a premise: L22 appears once in the proof's
closing "data, not claims" paragraph and in the Conventions paragraph as a
cluster page; L129 is a scoping pointer to a separate claim; L21 and L69 are
convention cross-references. The report read `standing_rows.md` as of
2026-09-18 (L20 `proved`, tier 0, no stale mark) and the grader the live
ledger at the same revision, whose L20 row reads the same; no premise row
exists to read, so part (e) is vacuous under the frozen and the live reading
alike. This filing sets L20's row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L20 stands
at tier 1 citing `grade.md` and `report.md`; the card asserts no tier of its
own, and this filing supplies none. The proof consumes no claim as a
premise, so no premise's later standing can make this acceptance stale under
the standing rules. On 2026-10-07 the `statement:` field was repaired (the
census clause, F3), so this acceptance warrants no tier for the current
statement; L20's tier 1 now cites the review of the statement as frozen on
2026-10-07, filed at
[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/_index|refutation_review_2/]].

**Reviewed bytes.** The acceptance covers the `statement:` field, the
Conventions and Scope paragraphs, `_proof.md`, `evidence/_index.md` less its
`verify/` row, `evidence/main.py` and `evidence/util/dk_dfa.py` of L20
exactly as they stood on 2026-09-18: the L20 folder was byte-identical to its
text of that date when this filing began, and this filing changes the card's
`tier:` line, `updated:` stamp and body, the description and rows of the
`verify/` index page and the `verify/` row of `evidence/_index.md`, and adds
this folder; no reviewed byte changed, so the reviewed text is the current
text (on 2026-10-02 `_proof.md` differs from it only by the leaf-page
delimiter carried into it on 2026-10-01). The wording repairs the review
recommends (F1 in `_proof.md`, F2 in the card's Scope paragraph, F3 in the
`statement:` field) are not made here; each is an edit to a reviewed byte,
and when one is made the card's standing line must say that the current text
differs from the reviewed text and by exactly what.

**Legs.** `l20_independent.py` is the reviewer's legs A to E, written from the
statement and `_proof.md` only; leg E alone imports the author's
`util.dk_dfa`, to prove language equivalence, and the script takes the
evidence folder and the repository root as its two arguments for that
import. `extras.py` is the reviewer's aside: the author's constructed-state
counts (the proof table's "constructed" column), the M_c = 1 classes at
each even k (F6), and the odd-k census and minimal sizes for k = 1..17 (not
claimed); it imports `l20_independent.py` beside itself and the author's
`build_dfa`. `grader_check.py` is the grader's check, standard library only,
importing nothing from the subject or the reviewer. `independent.log`,
`extras.log`, `author_quick.log` and `author_full.log` are the reviewer's
recorded outputs (the last two of the author evidence, with the shell's
timing and exit lines the capture appended) and `grader_check.log` the
grader's. The seven planted controls are filed as unified diffs on
[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/planted/_index|the
planted/ page]] with their recorded quick-mode outputs. From the repository
root, with an interpreter that imports `typer` (the repository's `.venv`
does):

```sh
E=wiki/theory/models_computation/L20_dk_exactly_regular/evidence
W=$E/verify/refutation_review
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $E/main.py --quick
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $E/main.py
PYTHONDONTWRITEBYTECODE=1 python3 $W/l20_independent.py $E .
PYTHONDONTWRITEBYTECODE=1 python3 $W/extras.py
PYTHONDONTWRITEBYTECODE=1 python3 $W/grader_check.py
```

The author evidence ends `ALL CHECKS PASS (22 checks)` in quick mode and
`ALL CHECKS PASS (44 checks)` in full mode, exit 0; `l20_independent.py`
prints 161 `[ok]` lines and ends `ALL REVIEWER CHECKS PASS`, exit 0, in
about 30 s; `extras.py` prints its three tables and exits 0; `grader_check.py`
prints 77 `[ok]` lines and ends `ALL GRADER CHECKS PASS`, exit 0, in about
2 s. At this filing all five ran from the repository root with Python 3.12
and exited 0, each output identical to its recorded file apart from the
timing lines (full mode 7.0 s, the reviewer's legs 27 s); the retained
harness `evidence/verify/run.py` ended `L20 independent checker: ALL PASS`,
exit 0; and every planted control, reconstructed by the lines on the
`planted/` page, exited 1 with output identical to its recorded log.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as of 2026-09-18 under the
full report contract: restatement, a checklist with every mode and pattern
(the Collatz-specific 2-adic item included) given a verdict, three
re-derived weakest steps, the strongest attack (the nine exact minimal counts
rebuilt by routes sharing no construction or minimization primitive with the
author's, and the "EXACTLY" clause attacked at the two degenerate classes
c = 0 and c = 1), the dependency reading, and ten attacks with runnable legs
and planted controls. The grade's PASS is the tier-1 acceptance of the whole
statement. Its finite checks stop where the report's Limitations say
(exhaustive agreement to n <= 2^20 per k plus structured and pseudo-random
large n); exactness for all n rests on the re-derived proof, and the counts
on the residual census built from that proof and the automaton routes, which
agree. Odd-k and cousin-data facts computed as asides are data only, not
part of the subject. It asserts no tier 2.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report's Subject
block, the extraction folder is described ("a frozen extraction folder in
scratch, not filed") instead of located, the review worktree is named
neutrally ("the read-only worktree of that revision"), the code-location
item names this folder in place of the reviewer's scratch location and
describes the planted controls in their filed form (patches with recorded
logs), and the rerun item gives the two lines with repository-relative paths
in place of the extraction and worktree paths; attack 9's parenthetical
names `planted/` in place of the scratch sub-folder. Inside the grade, the
Report graded line names `report.md` in this folder, the Subject line names
the review worktree neutrally, and the grader work-files sentence places
`grader_check.py` and `grader_check.log` in this folder and says the
extracted copies and the reviewer-legs rerun were scratch at grading time and
are not filed. No mathematical sentence, count, finding, verdict or condition
changed. In `extras.py` the two scratch folders put on `sys.path` are
resolved from the file's own location with `pathlib` (the repository root as
`parents[6]`, the evidence folder as `parents[1]`); no check changed.
`l20_independent.py`, `grader_check.py` and every log are filed unchanged.
The planted controls the reviewer ran as seven mutated copies of the frozen
evidence are filed as the unified diff of each copy against
`<path>` as it stood on 2026-09-18, produced at filing, each a one-line
change, and each reconstruction reproduces its recorded `quick.log` byte for
byte. Not retained: the extraction folder and the mutated copies. Reviewer
and grader are identified by role and model only.
