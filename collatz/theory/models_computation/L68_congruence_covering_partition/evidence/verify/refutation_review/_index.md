---
name: theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review
desc: |
  Independent refutation-charge whole-claim review of L68 as of
  2026-09-18T14:25:53Z: the reviewer's report with its runnable legs,
  saved outputs and nine mutation probes filed as diffs, and the separate
  grader's grade (PASS, no tier asserted) with its recount and rerun
  transcript, both by fresh-context sessions identified by role and model;
  the reviewed text is this record's subject; the clause was repaired
  after this review and reviewed afresh at refutation_review_2/
  (tier 1).
tags: []
sources: []
created: 2026-09-18T21:10:00Z
updated: 2026-10-03T02:23:58Z
---

# theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/_index|..]]

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/affine_check.py|affine_check.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/affine_check_out.txt|affine_check_out.txt]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/brute.py|brute.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/brute_out.txt|brute_out.txt]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/dp40.py|dp40.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/dp40_out.txt|dp40_out.txt]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/full_run.txt|full_run.txt]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/full_run_grader.txt|full_run_grader.txt]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/grade|grade]]: Grade of the L68 refutation-charge review of 2026-09-18T14:25:53Z by a
separately spawned fresh-context session: contract and independence
checks, the extraction byte-compared with the frozen revision, reruns
of the author evidence, the grader's own recount of the piece inventory
by direct orbit simulation with the witness confirmed, spot checks of
the surviving clauses.

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/layer2.py|layer2.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/layer2_out.txt|layer2_out.txt]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut/_index|mut/]]: The nine mutation probes of the L68 review as unified diffs against the
frozen evidence/util/ndk.py as of 2026-09-18, each changing one line --
the rho recurrence's sign, the dead sink dropped, the step's sign, the
ray start off by one, the DP drift test made non-strict, the
hash-consing default, the affine sibling offset doubled, the piece
bound U off by one, and first-dip levels relabeled in classify_residue
-- with the runner that reconstructs and runs them.

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mutations_out.txt|mutations_out.txt]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/pieces_bruteforce_members.py|pieces_bruteforce_members.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/pieces_bruteforce_members_out.txt|pieces_bruteforce_members_out.txt]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/pieces_members.py|pieces_members.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/pieces_members_out.txt|pieces_members_out.txt]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/pieces_probe.py|pieces_probe.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/pieces_probe_out.txt|pieces_probe_out.txt]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/recount.py|recount.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L68 as of 2026-09-18 by a
fresh-context session: twelve attacks with runnable exact-arithmetic
legs; verdict refuted-as-stated on the (3, -1) piece-inventory clause
with the exact witness level 3, class 5 mod 8, U = 4, every other clause
surviving; seven findings.

***

**Subject.** L68 as of 2026-09-18T14:25:53Z, read from a frozen extraction
of these paths: the `statement:` field of
`collatz/theory/models_computation/L68_congruence_covering_partition/_index.md`
with the card's Conventions paragraph (no Scope paragraph exists; the card
body, its front-matter tier and its Standing, Roadmap and other prose were
not supplied), `_proof.md`, `evidence/_index.md` (with its `evidence/verify/`
link paragraph omitted by the preparer), `evidence/main.py`,
`evidence/util/dfa.py` and `evidence/util/ndk.py`; the `statement:` fields of
L20 and L21 (the declared premises) with their tiers; and the L20 and L21
rows of `collatz/standing.md`; all as of 2026-09-18T14:25:53Z. The reviewer
also read, in a read-only worktree at that revision, `tools/__init__.py`,
`tools/core/__init__.py`, `tools/core/harness.py` and `tools/core/maps.py`
(the modules the evidence imports), `wiki/verification.md` and the Tiers
section of `wiki/anatomy.md`. The grader read the report, the extraction,
the reviewer's scripts and saved outputs, the two law pages, the frozen card
and its tree as of 2026-09-18T14:25:53Z, read from the history (to confirm the
extraction and to identify consumers), and the live `collatz/standing.md` as
of 2026-09-18T19:46:23Z, and byte-compared the extraction with the frozen
paths: `_proof.md` and the four evidence files identical to the files as they
stood on that date, `evidence/_index.md` differing only by the omitted
`evidence/verify/` paragraph.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) ran twelve attacks and returned **refuted-as-stated**: "The
frozen statement's clause 'For (3, -1) ray covering FAILS on finite pieces
(levels j with 2^j < m^{a_j} and rho_j < 0, where exactly the members
1 <= n <= U dip): the inventory is exactly 1,755 level-(j <= 12) piece
entries' is false as a description of what it counts: 1,707 of the 1,755
entries have no member of their class in [1, U], so no member dips there and
ray covering does not fail (exact witness: level 3, class 5 mod 8, U = 4).
The count that matches the statement's words is 48 (entries with a dipping
member), and the count under the literal parenthetical without any U
qualifier is 1,767; 1,755 is the count of the unstated predicate U >= 1,
which the proof mislabels as nonemptiness. This is a defect of the statement
and of the proof sentence 'Nonempty pieces (U >= 1) are exactly the
ray-covering failures', not merely of the proof: the number and its gloss
are in the statement." The witness: the class 5 mod 8 under (3, -1) has
parity word 1, 1, 0, a_3 = 2, d = 8 - 9 = -1, rho_3 = 8 * 5 - 9 * 5 = -5 and
U = 4 >= 1, so it is among the 1,755, while its members 5, 13, 21, 29, ...
have T^3 = 5, 14, 23, 32, ...: none dips. Everything else survived: the
affine identity and rho recurrence on Z, P1-P4 at every stated horizon, all
22 survivor counts and 22 automaton sizes, N3(40), the staircases, the
b = +1 layer 2 (rho >= 0, rays, lo <= 1 with max 1 attained exactly by the
fixed-point classes for m = 3 to k <= 18 and m = 5 to k <= 12), the first
witness (level 3, class 2 mod 8, U = 9), the 401 / 1,755 counts under the
U >= 1 predicate, the DC1 numeric identity (in fact to k = 22 and, by the
conjugacy T_{3,-1}(n) = -T_{3,+1}(-n), for all k), the ND_2 languages and the
2 / 4 / 2048 diff counts (in fact 2^{k-1} for every k). The reviewer's route
is structurally disjoint from the author's: per-residue direct-orbit
classification of every residue (`brute.py`; no trie, no affine bookkeeping,
no hash-consing) with minimal-automaton sizes by Nerode residual sets,
against the evidence's trie expansion with affine bookkeeping and hash-consed
minimization; a parity-word DP written from the definition (`dp40.py`); and
the piece inventory recounted under every reading its words admit. The
grader (separately spawned fresh-context session, Claude Fable 5.1;
`grade.md`) found every contract part present, established independence,
reran the author evidence (`--quick` exit 0, 38 checks; full exit 0, 39
checks; transcript `full_run_grader.txt`), recounted the inventory with its
own direct-orbit script (`recount.py`: 1,767 pairs with d < 0 and rho_j < 0;
1,755 with U >= 1, 401 of them at j <= 10; 48 whose class has a positive
member in [1, U], per level {3: 1, 4: 1, 5: 1, 6: 3, 7: 3, 8: 3, 9: 5,
10: 5, 11: 18, 12: 8}; a member-side brute force over n < 2^16 giving the
same 48, none in a class never-dipped through its level, every such member
dipping at a drift-dip level <= 12), confirmed the witness and the first
witness, spot checked the surviving clauses, and graded the report **PASS**:
"The exact witness (3, 5 mod 8, U = 4) is a counterexample to the proof
sentence and to the statement's description of what it counts, so this is a
disproof of the clause, not merely a defective proof of a true statement;
under the grading law that is refuted-as-stated." Tier asserted: "**none**.
A PASS on a refuted-as-stated verdict is not a tier-1 acceptance; the frozen
statement as of 2026-09-18T14:25:53Z does not survive. The claim keeps tier 0
and its standing should record the exact defect below. A repaired statement
is a new frozen subject and needs its own review before any tier." Tier 2 is
not in question: L68 has no Lean declaration.

**Standing at this filing.** The statement as of 2026-09-18T14:25:53Z is
recorded as refuted-as-stated on the (3, -1) piece-inventory clause, and the
proof sentence "Nonempty pieces (U >= 1) are exactly the ray-covering
failures" as false; the card keeps tier 0, and the surviving clauses confer
no tier on the frozen statement. No repair is made at this filing. The
grade's repair (its section 6, "for the author, outside this grade") is a
sketch: define a piece entry as a pair with d < 0, rho_j < 0 and a member of
the class in [1, U] and report 48, optionally with 1,755 for U >= 1 and 1,767
for the bare sign conditions; record that none of the 48 lies in a
never-dipped class and that every dipping member is ray-covered at some level
<= 12 (verified for n < 2^16); fix the wording of Findings 2, 3 and 7; and
change the card `desc` and the generated chapter index line with it. Its
wording is author judgment beyond the grade's words, and the evidence leg
that pins 1,755 (`layer2_sweep` in `evidence/util/ndk.py`) counts the U >= 1
predicate, so a repaired count needs an evidence change the grade does not
specify. The reviewed statement and proof therefore stand as the current
text, the card's Standing carries the refutation in full words, and the
card's Roadmap carries the repair sketch and the fresh review a repaired
statement will need.

**Standing since this filing.** The repair the grade sketched was made after
this filing, on 2026-09-19, as the card's Standing records: a new frozen
statement, author-recorded at tier 0 until its own fresh review, which is
filed beside this folder at `refutation_review_2/` (verdict
refutation-failed; grade PASS with tier 1 asserted). This record's subject
remains the text as of 2026-09-18T14:25:53Z, and nothing above changes.

**Findings.** Seven, as the report numbers them. (1) Major, load-bearing for
the (3, -1) layer-2 clause and the proof sentence quoted above: 1,755 counts
the (level, class) pairs with d < 0, rho_j < 0 and U = ceil(rho_j/d) - 1 >= 1;
only 48 of them contain a member of the class in [1, U]; for the other 1,707
the least positive member c exceeds U, so no member dips and ray covering
does not fail there; under the literal parenthetical the count is 1,767,
under the statement's words 48; the evidence leg checks the U >= 1 count and
never asks whether [1, U] meets the class. (2) Minor, not load-bearing: the
proof says of the first witness "the members {2} dip while the class survives
layer 1"; the class 2 mod 8 is even, lies in the level-1 first-dip family
0 mod 2, and its member 2 is already ray-covered at level 1 (T(2) = 1); what
is true is that at level 3 the class is not drift-dipped while T^3(2) < 2.
(3) Minor, not load-bearing: the statement's parenthetical "residue 1 mod 4
... never dips through k = 12 under (3, -1)" is ill-typed for a level-2
class and false under the set reading (798 of the 1,024 residues congruent to
1 mod 4 mod 4096 first-dip at a level <= 12, the smallest 9 at level 5); it
is true for the residue 1 itself, a fixed point of T_{3,-1}, which is what
the proof says; the evidence pins the witness only at k = 2. (4) Minor, not
load-bearing: the proof attributes the class/parity-word bijection for
(3, -1) to L21, whose frozen statement is scoped to (3, +1) with the remark
that the DP depends only on the multiplier; the proof's section 1 supplies
the bijection for every odd (m, b) through an unwritten injectivity step
(the least i with c != c' mod 2^i gives an odd offset t m^{a_{i-1}} and
opposite parities). (5) Observation: the P2 leg is tautological for the
expansion algorithm and guards bookkeeping only, as the proof says; the DC2
diff-count leg compares first-dip levels by inequality only, so a consistent
relabeling of levels in `classify_residue` (mutation M9) passes all 39
checks; the exhaustive oracle runs at the single level k = 10, lower levels
covered indirectly. (6) Observation, a strengthening: by
T_{3,-1}(n) = -T_{3,+1}(-n), ND_k^{(3,-1)} = -ND_k^{(3,+1)} mod 2^k, and
negation on odd residues fixes bit 0 and complements bits 1..k-1, so
|ND_k|min agrees for every k (data equal to k = 22); for odd c the one-step
values differ by 1, so exactly one sign first-dips at level 2 and the
per-residue classifications differ on every odd residue: the diff count is
2^{k-1} for all k >= 2. (7) Minor, not load-bearing: the statement fixes no
domain for T; the ray sentence holds on Z, but "exactly the members
1 <= n <= U dip" holds for positive members only (every negative member of a
piece class dips); the positive domain should be stated. Findings 2, 3, 4 and
7 are wording defects left as reviewed; the grade confirms 2 and 3, finds
4's injectivity argument sound and 6 a correct strengthening.

**Independence.** The reviewer read only the frozen extraction, the four
`tools` modules and the two law pages; opened no card body, research page,
`evidence/verify/` folder, review or grade; ran no tree search; received no
messages and delegated nothing; the worktree held the repository as it stood
on 2026-09-18T14:25:53Z and the extraction files were what was read. The
preparer's removals were these: the card body (its Significance, Standing,
Roadmap and other prose) and the front-matter tier were not supplied, the
statement field and the Conventions paragraph alone traveling as
`statement.md`; the `evidence/verify/` link paragraph of
`evidence/_index.md`, which describes the earlier retained
harness, was removed; `evidence/verify/` itself was excluded from the
subject; nothing else was cut, and the grader verified the cut against the
frozen bytes. No exposure was disclosed, and the grader's content test found
none: "Nothing in the report could only have come from excluded material";
the `verify/` folder as of 2026-09-18T14:25:53Z "contains neither 48 nor
1,767 anywhere". The grader was distinct from the author and the reviewer,
was given only the grading assignment, and edited nothing under either
checkout.

**Dependency rows.** As read on 2026-09-18T14:25:53Z: L20 proved, tier 1; L21
proved, tier 1; no stale mark on either. The report derived the consumed rows
from the frozen bytes: L20 is declared and not cited in the proof, context
only (its M_c in {0, 1} datum concerns canonical encodings of D_k, a
different object), not load-bearing; L21 is load-bearing for one proof
sentence (the per-level class/parity-word bijection behind the numeric
invariance), is the source of the recorded survivor values the evidence pins
(N3(20) = 27,328 and N3(40) = 6,402,835,000 in its statement field), and is
definitional for "never-dipped" and the Beatty levels; the proof's use of the
bijection for (3, -1) sits slightly beyond L21's (3, +1) scope, which L21's
own scope sentence covers for the count claim at m = 3 and the proof's
section 1 carries for every odd (m, b) (Finding 4). No undeclared row is
cited (L67 is named only by contrast in the Conventions paragraph). The
reviewer's reading was the frozen rows, the live ledger being outside its
read set (disclosed as a limitation); the grade applied the live reading as
of 2026-09-18T19:46:23Z, identical to the frozen rows. As live at this
filing: L20 proved, tier 1, and L21 proved, tier 1, neither with a stale
mark; `depends_on` stays `[L20, L21]`. Consumers: no claim declares L68 in
`depends_on`. The grade names L21, L67, L70 and L496 as mentioning L68 in
prose and asks the integrator to confirm that none consumes the piece count:
none does (L67 and L70 cite the layer split and the layer-2 dichotomy, L496
the pinned-table precedent, L21 the growth-law door, and L496's own card
already notes that "a fresh piece can be a memberless bound"). At this filing
L129 (dk machine rederivation), which the grade does not name, was found to
carry the 1,755 census in its statement field as "nonempty finite pieces
(1,755 class-level pieces -- trichotomy cases whose interval [1,
ceil(rho_p/d_p) - 1] is nonempty ...)", that is, under the U >= 1 predicate
stated explicitly, with its card already recording that exactly 48 of those
pieces contain a member of their own class; whether its "nonempty finite
pieces" gloss needs the same repair is outside this record. The card's `desc`
and the generated chapter index line carried the 1,755 figure as present
standing; the `desc` changes at this filing.

**Reviewed bytes.** The L68 folder was byte-identical to its text of
2026-09-18T14:25:53Z before this filing. At this filing the `statement:`
field, `_proof.md`, `evidence/_index.md` (apart from its generated
`verify/` link paragraph, which was outside the reviewed subject and is
regenerated from the changed `verify/` desc), `evidence/main.py`,
`evidence/util/dfa.py` and `evidence/util/ndk.py` are the reviewed bytes:
no statement or proof repair is made (Standing at this filing, above). This
filing changes the card's `desc`, Standing and Roadmap and
`evidence/verify/_index.md`, and adds this folder; the card's `tier:` line
stays 0 and its `status:`, `lean:` and `depends_on:` lines are unchanged.

**Legs.** The reviewer's legs are filed flat in this folder, unchanged
(standard library only, except numpy for `brute.py`; exact integer
arithmetic in every verdict; none reads a repository file), each with the
reviewer's saved output beside it as `<leg>_out.txt`:

- `brute.py --minus22`: per-residue direct-orbit classification of all 2^22
  residues (m = 3, both signs) and 2^12 (m = 5); N(k), g(j), P2, P3, ND_k
  sets, minimal-DFA sizes by Nerode residual sets, DC1/DC2 to k = 22, the
  conjugacy check, the 1 mod 4 probe (Attacks 2, 3, 9 and 10).
- `dp40.py`: parity-word DP to k = 40 from the definition; N3(40), the
  k = 40 identity, the staircase to j = 40, N5 to k = 12 (Attack 4).
- `layer2.py`: first-dip lo sweep by direct orbit (m = 3 to k = 18, m = 5 to
  k = 12), attainers against fixed points, ray semantics on members, the
  all-class rho sign, the 80 mod 128 example, the (3, -1) pieces (1,755 /
  401 / first witness), piece semantics, negative members (Attacks 7 and 8).
- `pieces_probe.py`, `pieces_members.py`, `pieces_bruteforce_members.py`:
  what the inventory counts (1,767 / 1,755 / 48 / 0) and the member-side
  brute force over n < 2^16 (Attack 8, Finding 1).
- `affine_check.py`: the affine identity and rho recurrence on Z against
  direct orbits, 20,000 seeded trials over five (m, b) pairs, and the
  witness's members (Attack 5).

`recount.py` is the grader's independent rerunnable certificate, filed
unchanged: the three counts by direct orbit simulation of a positive
representative, the witness and the first witness, the member-side brute
force with the never-dipped and ray-covered facts, the 1 mod 4 probe, N3(k)
to k = 12 under both signs and the 2 / 4 / 2048 diff counts. `full_run.txt`
is the reviewer's full-mode transcript of the author evidence and
`full_run_grader.txt` the grader's. Each leg runs from anywhere and writes
nothing into the tree; from the repository root:

```sh
R=collatz/theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review
python3 $R/brute.py --minus22
python3 $R/dp40.py
python3 $R/layer2.py
python3 $R/pieces_probe.py
python3 $R/pieces_members.py
python3 $R/pieces_bruteforce_members.py
python3 $R/affine_check.py
python3 $R/recount.py
```

The legs print their figures and carry no exit discipline of their own
(exit 0 unless Python fails). At this filing all eight ran from the
repository root under Python 3.13 with numpy 2.5.1 and exited 0 (`brute.py`
in about 5 s, the others in under 1 s each), the seven reviewer outputs
byte-identical to the filed `*_out.txt` and `recount.py` printing the figures
the grade quotes. The author evidence, run from the repository root with
`PYTHONPATH=.` and the repository's `.venv` (Python 3.12), exited 0 in both
modes at this filing (38 and 39 checks), as on 2026-09-18T14:25:53Z. The nine
mutation probes are filed under
[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut/_index|mut/]]
as unified diffs against the frozen `evidence/util/ndk.py`, with the runner;
`mutations_out.txt` beside this page is the reviewer's recorded output of the
runner (seven probes caught with exit 1; M5 and M9 uncaught with exit 0, as
Attack 11 and Finding 5 state). A copy is reconstructed from the three frozen
evidence files as they stood on 2026-09-18T14:25:53Z, retained under
`evidence/assets/frozen_subject/` at their repository paths (`main.py` and
`util/ndk.py` were repaired on 2026-09-19), in a scratch folder and `patch`
with the diff, as that page shows; at this filing every reconstructed copy was byte-identical to the
mutated copy the reviewer ran, and the filed runner, reconstructing the
frozen evidence from git, reproduced `mutations_out.txt` apart from the
temporary folder and the Python-version caret formatting in the M7 traceback.
The earlier harness in the parent folder (`run.py` over `l68.py`, `l68d.py`
and `aut.py`) is a leg without a report and is not part of this record; at
this filing it ran to exit 0 (`4 legs, 0 failed`).

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as of 2026-09-18T14:25:53Z
under the full report contract: restatement, a checklist with every mode and
pattern (the Collatz-specific 2-adic item included) given a verdict, three
re-derived weakest steps (the affine identity with the proof's garbled
sentence reconstructed, P3 necessity with the j = 1 equality case, the
layer-2 identities), the strongest attack (the piece inventory recounted
under every reading of its words, which established the disproof), the
dependency reading, and twelve attacks with runnable legs and nine mutation
probes. The grade's PASS on a verdict of refuted-as-stated is the acceptance
of the refutation, not of the statement: it confers no tier, and the
surviving clauses are recorded as survivors of this review, not as verified.
It does not review L20 or L21; its computational horizons are as the report's
Limitations state (the member-side ray-covering fact verified for n < 2^16;
the 48 count and the never-dipped fact complete, since any nonempty piece
has its least member c < 2^12); and it asserts no tier 2.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report's Subject
block, the review worktree is named neutrally ("a read-only worktree at that
revision"), the extraction folder is described ("a frozen extraction folder
in scratch, not filed") instead of located, the reviewer code item names this
folder in place of the reviewer's scratch work folder and says the mutation
probes are filed under `mut/` as unified diffs with the runner, the author
rerun line's `PYTHONPATH` names the repository root generically, and the
transcript name drops its `work/` prefix; the closing Independence facts say
the reviewer's files lived in a scratch folder at review time and are filed
here. Inside the grade, the read-set sentence and the Filing condition
describe the extraction and the reviewer's work folder instead of locating
them, the Report graded item names `report.md` in this folder, and the
grader's script is named `recount.py` here in place of its scratch
subfolder. In `mutations_out.txt` the scratch folder in the M7 traceback is
written `<work folder>`. In `mut/run_mutations.py` the machine-local
worktree put on `PYTHONPATH` is replaced by the repository root found from
the file's own location, the frozen evidence is copied into a temporary
folder when no source folder is given (at filing fetched from the history as
its text of 2026-09-18T14:25:53Z; since 2026-10-03 copied from the retained
`evidence/assets/frozen_subject/`, as the `mut/` page says), and the mutated
copies are written to that folder instead of beside the script, with a comment saying so; the
mutation list and the run-and-report logic are unchanged. No mathematical
sentence, count, finding, verdict or condition changed. The reviewer's legs
and `recount.py` are filed unchanged; the mutated copies the reviewer ran are
filed as the unified diffs that reconstruct them. Not retained: the
extraction folder (the subject is the named paths as they stood on
2026-09-18T14:25:53Z; of these, the three evidence programs are retained under
`evidence/assets/frozen_subject/`, the statement field, `_proof.md` and
`evidence/_index.md` of that date are not) and the mutated copies. Reviewer
and grader are identified by role and model only.
