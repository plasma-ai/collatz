---
name: theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02
desc: |
  Independent refutation-charge whole-claim review of L47 at subject
  revision c031baa02: the reviewer's report (verdict refutation-failed on
  the whole statement) and the separate grader's grade (PASS; the tier-1
  acceptance, first in the order L47, L48, L498, L497, L115), both by
  fresh-context sessions identified by role and model, with the reviewer's
  three legs and planted-control harness, the grader's check and the
  recorded outputs; the record L47's tier 1 cites.
tags: []
sources: []
created: 2026-09-18T07:10:00Z
updated: 2026-09-18T07:10:00Z
---

# theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/_index|..]]

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/N_3.txt|N_3.txt]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/N_5.txt|N_5.txt]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/N_7.txt|N_7.txt]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/attack_classes.log|attack_classes.log]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/attack_classes.py|attack_classes.py]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/attack_nu.log|attack_nu.log]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/attack_nu.py|attack_nu.py]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/attack_words.log|attack_words.log]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/attack_words.py|attack_words.py]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/g_3.txt|g_3.txt]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/g_5.txt|g_5.txt]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/g_7.txt|g_7.txt]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/grade|grade]]: Grade of the L47 refutation-charge whole-claim review at subject revision
c031baa02 by a separately spawned fresh-context session (Claude Fable 5.1):
contract and independence checks, hand re-derivations of the encoding
bridge and of the M_0/M_1 case analysis, reruns of the author evidence and
of the reviewer's four legs, and the grader's own from-definitions checks
on Z; grade PASS, verdict refutation-failed confirmed, tier 1 accepted with
filing conditions.

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/grader_check.log|grader_check.log]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/grader_check.py|grader_check.py]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/make_and_run.py|make_and_run.py]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/mutants.log|mutants.log]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/report|report]]: Refutation-charge whole-claim review of L47 at revision c031baa02 by a
fresh-context session (Claude Fable 5.1): the encoding bridge and the jump
characterization re-derived by hand, nu_m and the Sturmian word recomputed
for every odd m <= 101, the cocycle recomputed by three routes, a
from-definitions class sweep on Z with negative and shifted representatives
in twelve rigs, twelve planted controls; verdict refutation-failed, six
findings, none a counterexample or an unproved step.

***

**Subject.** L47 at revision `c031baa02`
(`c031baa02d081bfea059f8ada763a69f98a3db02`), read from a read-only worktree
of that revision. Paths read:
`collatz/theory/models_computation/L47_survival_sturmian_cocycle/_index.md`
(the `statement:` field, lines 15-46, is the subject; the card has no
Conventions paragraph, the statement carrying its own conventions; the
reviewer read nothing of the card beyond the statement field, and its one
grep over the header lines for `status`, `tier`, `depends_on`, `lean` and
`standing` fields matched nothing; the grader read the `status`, `tier` and
`depends_on` fields at lines 47-49 and the card body), `_proof.md`
(105 lines), `evidence/_index.md` and `evidence/main.py` (212 lines; run in
both modes); the `statement:` field of
`collatz/theory/models_computation/L21_fixed_level_obstruction/_index.md`;
the header and the L47 and L21 rows of `collatz/lemmas.md` and
`collatz/standing.md` at `c031baa02`; `wiki/verification.md`, the Tiers
section of `wiki/anatomy.md`, and the `tools` modules `main.py` imports
(`tools/__init__.py`, `tools/core/__init__.py`, `tools/core/harness.py`,
`tools/core/maps.py`). The reviewer read the subject through a frozen
extraction of those files, checked byte-identical (`_proof.md`,
`evidence/_index.md`, `evidence/main.py`) or whitespace-identical (the
statement field) to `git show c031baa02:<path>` by the reviewer and again by
the grader; the extraction is not retained, the subject being
`git show c031baa02:<path>`.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran thirteen attacks (attack 12 being twelve planted controls)
and returned **refutation-failed** on the whole statement. Clause (i): nu_m
recomputed by binary search on the literal big-integer predicate for every
odd m in [3, 101] to j <= 200, the jump dichotomy with the unique power
identified as m^{nu_m(j)}, and the Sturmian identification
nu_m(j) = floor(j log_m 2) + 1 with s_{j+1} the characteristic word's j-th
letter. Clauses (ii) and (iv): a deficit-state cocycle and a no-nu literal
DP to k = 40 for m in {3, 5, 7}, raw enumeration of all 2^j words under the
literal predicate to j = 18, N_3(1..14), N_3(20) = 27328,
N_3(40) = 6402835000 and N_5(40) = 215787786144 recomputed, and g_j(0)
listed at every jump level j <= 39 with the sum identity checked at each.
Clause (iii): from an own T_{m,b} on all of Z, every class mod 2^18 in the
four rigs (3, +1), (3, -1), (5, +1), (5, -1) from the negative
representative s - 2^18 and from s + 3 * 2^18 (class function, 2^18 distinct
words, never-dipped counts N_m(j) 2^{18-j} at every level), and every class
mod 2^13 in twelve rigs spanning m in {3, 5, 7, 9, 11} and
b in {+1, -1, +3, -3, -5, +7} from five representatives each, two of them
random multiples of 2^13 of either sign; this is the leg the author
evidence lacks, since `t_step` refuses n <= 0. By hand: the exact-remainder
lift, the level-by-level injectivity and the jump characterization. The
author evidence rerun verbatim in both modes (exit 0, 20 checks). Twelve
planted controls on a copy of `evidence/main.py`: six real bugs detected
(exit 1), two provable no-ops and two benign changes passing, and two real
bugs in the semantic sweep (M5, the predicate applied to the complemented
word; M11, the wrong multiplier in the iterated map) passing all twenty
checks, which bounds leg D of the author evidence to a census check. Six
findings, none a counterexample or an unproved load-bearing step: the
Sturmian designation in clause (i) consumes the irrationality of log_m 2,
which holds, although the proof's closing Remark says irrationality is
unused (Finding 1); leg D certifies the census N_m(j) 2^{k-j}, not the
bijection of (iii), so "against the actual maps" in `evidence/_index.md`
and the `main.py` docstring overstate what it discriminates (Finding 2);
`evidence/_index.md` lists the legs in an order the program does not run
them in, and the docstring names Python 3.13 (Finding 3);
`depends_on: [L21]` declares a dependency the proof consumes only as
terminology (Finding 4); Step 4's injectivity leaves its induction
hypothesis implicit (Finding 5); the statement does not say which word a
class carries (Finding 6). The grader (separately spawned fresh-context
session, Claude Fable 5.1, distinct from author and reviewer; `grade.md`)
found every contract part present, re-did the byte comparison, re-derived
the M_0/M_1 case analysis and the encoding bridge on Z by hand with a spot
check of Step 1, reran the author evidence in both modes (exit 0), reread
and reran the reviewer's four legs from a grader copy (data files
byte-identical, mutant detection pattern identical), ran its own
from-definitions checks (`grader_check.py`: the lift identity
T^j(n + 2^j t) = T^j(n) + m^{a_j} t on 3000 random tuples with n of either
sign up to 10^30, which neither author nor reviewer had tested by machine;
the recursion against a brute census for m in {3, 5, 7, 9, 11, 13} to
j <= 13; clause (iii) on Z in four rigs the reviewer did not run, (7, -5),
(13, +1), (3, +5), (15, -7), at k = 12; clause (i) at m = 3 and m = 1001 to
j <= 400), ruled L21 terminology (section 4), and graded the report
**PASS**, verdict **refutation-failed** confirmed: the tier-1 acceptance of
L47, applying to the statement field, `_proof.md` and `evidence/main.py` as
they stand at `c031baa02`. The grade discloses a false alarm in the grader's
first run of its check 3, a grader-side comparison error corrected before
the recorded run.

**Dependency rows.** The report read `collatz/lemmas.md` and
`collatz/standing.md` at `c031baa02`, the commissioning revision and the
review worktree's HEAD: L47 proved, tier 0; L21 proved, tier 0; no stale
mark on either. L21 is the sole `depends_on` entry and the sole claim the
proof cites as a source (L48 is named in Step 4 as the theorem that sharpens
the b-independence observation, a consumer, not a premise); the proof uses
L21 once, in Step 4, as the source of the term never-dipped, which the
statement defines inline and which the reviewer confirmed is L21's own
definition specialized to (3, +1); no theorem clause of L21 is consumed, the
nonemptiness, all-ones and first-dip facts being re-proved inside L47 for
general m. The grader ruled L21 terminology and definitional material, not a
part (e) citation, so part (e) passes whatever L21's tier. At this filing
(`ed04172cd`) the live ledger read L21 proved, tier 0, no stale mark, its
card unchanged since `c031baa02`; the `depends_on: [L21]` declaration is kept
as a lineage declaration, and the card's Standing says L21 is cited as
terminology only.
This filing sets L47's row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L47
stands at tier 1 citing `grade.md` and `report.md`, first in the order L47,
L48, L498, L497, L115; the four cards filed after it in the same landing
record their places, each of their acceptances being conditioned on this
claim standing at tier 1; the card asserts no tier of its own. The proof
consumes no claim as a premise, so no premise's later standing can make
this acceptance stale under the standing rules.

**Reviewed bytes.** The `statement:` field, `_proof.md`, `evidence/_index.md`
and `evidence/main.py` are the reviewed bytes:
`git diff c031baa02 HEAD -- collatz/theory/models_computation/L47_survival_sturmian_cocycle`
was empty before this filing. This filing changes the card's `tier:` line,
`updated:` stamp and body, adds the `evidence/verify/` pages and this
folder, and adds the `verify/` index row and a new `updated:` stamp to
`evidence/_index.md`; no mathematical text changed, and the statement
field, `_proof.md` and `evidence/main.py` are byte-identical to
`c031baa02`. The wording repairs the review recommends (Findings 1, 2, 3, 5
and 6) and the `per L21` wording of Step 4 (Finding 4) are not made here;
each is an edit to a reviewed byte and, when made, is disclosed on the
card's standing line.

**Legs.** `attack_nu.py` is the reviewer's leg 1 (standard library only):
nu_m by binary search on the literal predicate m^a > 2^j for every odd m in
[3, 101] to j <= 200, the jump dichotomy and the floor identification, the
cocycle carried in a deficit coordinate as a dict to k = 40 for
m in {3, 5, 7} with the support, top-entry and sum identities at every
level, and the recomputation of the given N_3 data; it writes `N_3.txt`,
`N_5.txt`, `N_7.txt` (N_m(1..40)) and `g_3.txt`, `g_5.txt`, `g_7.txt` (the
excess vectors g_1, ..., g_40), which the other two legs read.
`attack_words.py` is leg 2: raw enumeration of all 2^j words under the
literal predicate with no nu to j = 18 and a second no-nu DP to k = 40,
both against leg 1's vectors. `attack_classes.py` is leg 3: the
from-definitions class sweep on Z described above, with a seeded random
choice of lift multipliers. `make_and_run.py` is the reviewer's
planted-control harness: twelve one-edit mutants of the committed
`evidence/main.py`, each named with its class (real bug, provable no-op,
benign), each run in `--quick` mode with `tools` importable from the
repository root, and each reported with its exit code and failing checks.
`grader_check.py` is the grader's check (standard library only; a different
bit order and a different survival-count primitive from both the author's
and the reviewer's code). `attack_nu.log`, `attack_words.log`,
`attack_classes.log` and `mutants.log` are the reviewer's recorded outputs
and `grader_check.log` the grader's. Leg 1 takes the folder holding the data
files as its only argument; legs 2 and 3 take that folder and the level;
`grader_check.py` takes none and reads nothing; `make_and_run.py` takes none
and resolves the repository root from its own location. From the repository
root, with `W` this folder:

```sh
W=collatz/theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02
python3 $W/attack_nu.py $W
python3 $W/attack_words.py $W 18
python3 $W/attack_classes.py $W 18
python3 $W/grader_check.py
uv run --no-sync python $W/make_and_run.py
```

`attack_nu.py` prints 10 `[ok]` lines with the N_3 and N_5 sequences and
the jump-level tables, ends `ALL OK`, exit 0, in about 1.3 s, and rewrites
the six data files byte-identical; `attack_words.py` prints 6 `[ok]` lines
and ends `ALL OK`, exit 0, under 1 s; `attack_classes.py` prints 24 `[ok]`
lines and ends `ALL OK`, exit 0, in about 5 s; `grader_check.py` prints 13
`[ok]` lines and ends `GRADER CHECKS ALL OK`, exit 0, under 1 s;
`make_and_run.py` prints one block per mutant, exit 1 with the failing
checks named for M1, M2, M3, M4, M6 and M7 and exit 0 with
`ALL CHECKS PASS (20 checks)` for M5, M8, M9, M10, M11 and M12, and itself
exits 0 in about 1.4 s. At this filing all five ran with Python 3.12 and
exited 0, the first four outputs identical to the recorded logs and the
mutant run identical to `mutants.log` line for line; the author evidence
ran from the repository root in both modes and ended
`ALL CHECKS PASS (20 checks)`, exit 0.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as written at
`c031baa02`, under the full report contract: restatement, a checklist with
every mode and pattern given a verdict, three re-derived weakest steps, the
strongest attack (the Z-scope of clause (iii), where the author evidence
has no coverage, attacked by hand and by the from-definitions sweep with
negative and random lifts), the dependency reading, and thirteen attacks
with runnable legs. The grade's PASS is the tier-1 acceptance of the whole
statement. It does not review L21, of which it consumes nothing; it reads
no research or door page. All machine legs are finite (the ranges above);
the all-m, all-b, all-k content rests on the proof, re-derived by hand in
the report's part (c) and the grade's section 3.2. Tier 2 is not in reach:
no Lean declaration exists for L47.

**Filing edits.** `report.md` is the reviewer's text with wiki front matter
prepended; `grade.md` carries the front matter the grader wrote, whose
`name` is already the filed path. Inside the texts, paths outside the
repository are replaced or dropped: the report's Subject block names the
frozen extraction and the review worktree neutrally instead of by path, its
rerun block runs the legs from this folder, the mutant harness without
arguments and the author evidence from the committed `evidence/main.py`
instead of a scratch copy, and names the mutant log by its filed flat name;
its Independence section's closing bullet names the review worktree and the
main checkout neutrally; the grade's three references to its scratch
folders (the author-evidence log location, the check script's location and
the reviewer-legs copy) say "at grading time" or "beside this grade". No
other text changed. The report's `author_evidence/run_quick.log` and
`run_full.log` were the reviewer's captures of the author evidence's own
output at review time and are not retained, the committed `evidence/main.py`
being byte-identical to the copy run; the report's and grade's `work/`,
`mutants/`, `author_evidence/`, `grader_work/` and `reviewer_legs_copy/`
were the reviewer's and the grader's scratch sub-folders at review and
grading time, whose filed files sit flat in this folder
(`mutants/make_and_run.py` and `mutants/mutants.log` are `make_and_run.py`
and `mutants.log` here). In `make_and_run.py` two paths are maintained
mechanically and no check changed: the author evidence it mutates is read
from the committed `evidence/main.py`, with the repository root resolved
from the file's own location instead of taken from the command line, and
the mutant is written to the system temporary directory instead of a
`mutants/` sub-folder. The reviewer's three legs and the grader's check are
byte-identical to the reviewed and graded copies. Reviewer and grader are
identified by role and model only.
