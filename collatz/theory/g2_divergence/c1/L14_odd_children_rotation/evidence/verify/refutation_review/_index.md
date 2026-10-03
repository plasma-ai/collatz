---
name: theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review
desc: |
  Independent refutation-charge whole-claim review of L14 as of
  2026-09-18T14:25:53Z from a frozen extraction: the reviewer's report
  (verdict refutation-failed; four findings, none load-bearing) with an
  independent leg, a cross-check of the author's shape routine and twelve
  planted controls, and the separate grader's grade (PASS; tier 1
  asserted, the acceptance L14's tier 1 cites; tier 2 not asserted); both
  by fresh-context sessions named by role and model, the legs' outputs
  captured at filing.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-10-03T01:58:43Z
---

# theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/_index|..]]

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review/crosscheck_author_shape.out|crosscheck_author_shape.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review/crosscheck_author_shape.py|crosscheck_author_shape.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review/grade|grade]]: Grade of the L14 refutation-charge whole-claim review as of
2026-09-18T14:25:53Z by a separately spawned fresh-context session
(Claude Fable 5.1): contract and independence checks with the content
test, the grader's own re-derivation of the two load-bearing steps,
reruns of the author evidence, both reviewer legs and six planted
controls, a spot-check program of its own, and a ruling on the D = 1
coverage finding; grade PASS, tier 1 asserted with five filing
conditions; tier 2 not asserted.

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review/independent_leg.out|independent_leg.out]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review/independent_leg.py|independent_leg.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review/mutants/_index|mutants/]]: L14's twelve planted controls: copies of the frozen evidence main.py as
of 2026-09-18, each with one line changed, with the reviewer's
quick-mode transcript -- child formula shifted, exponent parity swapped,
cycle multiplier 10 and 2, J(D) one level off each way, O-test residue
2, valuation identity off by one, rotation constant 3, equidistribution
window doubled, conjugation sign flipped, even v accepted by brute
force; ten caught (exit 1), two uncaught (exit 0) for reasons the report
proves.

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L14 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): ten attacks on clauses
(0)-(4), the u = 1 convention and the depth-D rigidity clause (R), with
an independent leg (forward orbits, cycle tracing, the valuation
identity, direct C-inversion trees with minimality witnesses at every
D = 1..9), a cross-check of the author's shape routine and twelve
planted controls; four findings, none load-bearing; verdict
refutation-failed.

***

**Subject.** L14 as of 2026-09-18T14:25:53Z, read from a frozen extraction
of these paths, so that the card body was not read: the `statement:` field
of `collatz/theory/g2_divergence/c1/L14_odd_children_rotation/_index.md`
together with the card's "Definition discipline (the u = 1 exception)"
paragraph, the convention on clause (1) at u = 1 (status proved, tier 0,
`depends_on: [L12, L13]`); `_proof.md`; `evidence/_index.md`;
`evidence/main.py`; the `statement:` fields of
`collatz/theory/g2_divergence/c1/L12_preimage_characterization/_index.md` and
`collatz/theory/g2_divergence/c1/L13_ancestry_graph_structure/_index.md` (as
`premises/L12_statement.md` and `premises/L13_statement.md`); and the L12 and
L13 rows of `collatz/standing.md` (as `standing_rows.md`). Beyond the
extraction the reviewer read `wiki/verification.md` in full, the heading list
and the Tiers section of `wiki/anatomy.md`, and, to run and audit the
evidence, `tools/__init__.py`, `tools/core/__init__.py`,
`tools/core/harness.py` and `tools/core/dyadic.py` with a name listing of
`tools/` and `tools/core/`, and nothing of the card beyond the statement
field and the convention paragraph; the card's path is inferred from the
sibling files' `name:` fields, not from opening the card. The scope is the
whole statement field under `[map: C]`: clauses (0)-(4) on the odd children
of an odd u (barrenness of 3-multiples, the closed-form parameterization
with its admissible exponents, the rotation sigma(x) = 4x + 1, the single
3^h-cycle on Z/3^h, zero-error equidistribution uniformly in u and t), the
u = 1 self-loop convention, and the depth-D rigidity clause (R) with its
scoping sentence (sufficiency proved for all D; minimality in the 2*3^j
scale not claimed in general and machine-witnessed for D <= 6). The grader
read the same subject paths from a read-only checkout of the repository as
it stood on 2026-09-18T14:25:53Z, diffed every extraction file against the
committed files of that date (all byte-identical), and read the same two
law pages. No `evidence/verify/` folder existed under L14 on that date
(checked at this filing). The extraction is not retained; the subject is
the named paths as they stood on 2026-09-18T14:25:53Z.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran ten attacks and returned **refutation-failed**:
"Clauses (0), (1), (2), (3), (4) and (R) survive re-derivation and
counterexample search; the convention at u = 1 is consistent with the
definition; the single consumed premise is used within its statement and
stands at tier 1 in the frozen rows; the evidence reruns green in both modes
and every leg fails on a planted input." By hand: the equivalence of the
equation form 3v + 1 = 2^k u with the orbit gloss, and v = u forcing u = 1,
k = 2 (attack 2); the parameterization from 2^k u == (-1)^k u (mod 3) with
the mod-6 oddness of every child (attack 3); the valuation identity
v_3(4^N - 1) = 1 + v_3(N) with the mod-9 case analysis of Q_M and the order
argument in both directions (attack 4); equidistribution from the single
cycle (attack 5); the invariant (i)-(iii) of (R) with the O-count bound
b(w) <= J - 1 checked for D even and odd, the level consumption of each
edge type, and hand tables for D = 1..4 (attack 6); the minimality caveat
(attack 7); the cousin remark as carrying no weight (attack 9); and the use
of L12 against L12's statement (attack 10). By machine (`independent_leg.py`,
standard library only, C defined locally): forward orbits of every odd
v <= 10^6 bucketed by parent against the closed form, with the self-loop,
the rotation and the exponent progression (A1-A7); cycle tracing to h = 12,
the order test by modular exponentiation to h = 19 and the mod-9 case
analysis (B1-B4); the valuation identity to N = 200000 by modular
exponentiation (C1); 200 random equidistribution windows to h = 6 (D1);
backward trees built by inverting C directly, never by the mod-6 rule, for
every m <= 30 * 2*3^{J(D)} at D <= 9, minimality witnesses at the coarser
modulus 2*3^{J-1} for every D = 1..9, the necessity of the factor 2, and
the O-rule against direct inversion for x < 10^5 (E1-E5); and
`crosscheck_author_shape.py`, which compares the author's `tree_shape`
with the direct-inversion shape as word sets for m <= 3000, D <= 8, attacks
sufficiency on 20000 random m < 10^12 at D <= 10, checks the author's k <= 20
brute-force bound and reproduces the author's witness search. The author
evidence was rerun verbatim from the frozen bytes with `tools` at the frozen
revision (`--quick` and full, 15 checks each, exit 0), and twelve one-line
controls were planted on copies of `main.py` (attack 8): ten caught (exit
1) and two passing for reasons the report proves (x -> 10x + 1 is also a
single 3^h-cycle; no admissible k yields an even v). Four findings, none
load-bearing: the statement's "machine-witnessed for D <= 6" is
over-inclusive at D = 1 for the author program, whose witness loop is
`range(2, 7)`, while the D = 1 fact is true and trivial and the reviewer's
leg E2 witnesses D = 1..9 (Finding 1, minor); L13 is declared in
`depends_on` and consumed by no statement sentence or proof step (Finding 2,
informational); for m in {1, 2, 4} the backward "tree" as a set of integers
contains the cycle 4 -> 1 -> 2 -> 4, and the proof and evidence define the
shape as the set of typed path words, a tree for every m (Finding 3,
informational); under a wrong J the author witness leg raises `TypeError`
instead of printing FAIL, with a nonzero exit either way (Finding 4,
informational). Part (e): `standing_rows.md` as of 2026-09-18T14:25:53Z read
L12 proved, tier 1, no stale mark, consumed in (R) only; L13 proved, tier 1,
declared and not consumed; no batch-internal or tier-0 load-bearing citation.
The grader (separately spawned fresh-context session, Claude Fable 5.1;
`grade.md`) found every contract part present, confirmed the consumed-row list
from the frozen proof (L12 the one row cited, for the O-edge admissibility rule
in (R); L13 absent), ruled on the disclosed assignment text (below), reran the
author evidence (15 checks, exit 0, both modes), `independent_leg.py` (all legs
pass, exit 0, E2's witness table matching the report) and
`crosscheck_author_shape.py` (four checks, exit 0), diffed six of the
controls (M1, M3, M5, M6, M10, M12) against the frozen `main.py` and reran
each to its recorded outcome, re-derived by hand the valuation identity with
the single-cycle conclusion and the O-count bound of (R), ran a spot-check
program of its own (the invariant and the bound on random congruent pairs
to D = 9, sufficiency over every class to D = 7, the cycle decomposition to
h = 8, the identity at high valuations, the forward-parent parity clause
for odd v <= 2*10^5, the D = 1 pair; exit 0; scratch only, not filed),
confirmed each finding and its severity, and recorded **PASS**. Tier
asserted: 1; in the grader's words, "this PASS is the tier-1 acceptance of
L14." No tier 2 is asserted: L14 has no Lean declaration.

**Independence.** The reviewer read the extraction, the two law pages and
the `tools/` files named above, and nothing else: not the card body, any
other card, research page, `evidence/verify/` folder, review or grade, L36
(named in the convention paragraph as a consumer) or the live ledger; no
tree search; no messages received or sent; no delegation; the frozen subject
stayed unchanged (the commit resolves, the checkout HEAD was that commit
with a clean tree before and after, nothing under the checkout or the
extraction created, edited or deleted). The reviewer disclosed one exposure:
the commissioning assignment listed attack surfaces, named the premises and
stated the expected rerun outcome ("exit 0, 15 checks"). The grader ruled it
**immaterial** by the content test: attack surfaces are the refutation
charge the contract requires and premise naming is contract item 2; the
15-check count and the exit protocol are derivable from the frozen bytes
(eleven `checker.check` sites, two inside functions called twice; the
docstring and `evidence/_index.md` state exit 0 iff all pass); no attack
direction in the report follows anything the frozen bytes do not themselves
motivate, and the charge was pressed harder than the assignment required
(D = 1..9 witnesses, twelve controls, the forward-orbit route). The grader's
content test on the report as a whole found nothing that could only have
come from the card's Standing, Status, History or Roadmap text, research
pages, other cards, `evidence/verify/` or prior reviews and grades.
Independence is met. Interpreter: `python3` (Python 3.13) with `PYTHONPATH`
set to the frozen checkout so `tools` resolved to the frozen copy, for
reviewer and grader alike.

**Dependency rows.** `depends_on: [L12, L13]`; the proof cites L12 in (R) only,
at two sites (the O-edge admissibility rule in (R)'s statement and the "odd
nodes never branch" step of the O-extension), for one rule (x has an O-preimage
iff x == 4 (mod 6), that preimage odd and positive, and odd nodes never
branch), which is L12's main sentence and consequence (A); the report's
"exactly one ledger row" and the grade's "cited once" count that row and that
rule; clauses (0)-(4) cite nothing; no statement sentence or proof step
consumes L13; the convention paragraph names L36 as a downstream consumer, not
a premise. As read by the report (`standing_rows.md` as of
2026-09-18T14:25:53Z): L12 proved, tier 1, no stale mark; L13 proved, tier 1,
no stale mark. As read by the grader in the live ledger as of
2026-09-18T19:46:23Z: L12 proved, tier 1, no stale mark. As read at this
filing, the live ledger as of 2026-09-18T20:53:20Z: L12 proved, tier
1, no stale mark, its record retained at
`collatz/theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review/`;
L13 proved, tier 1, no stale mark, its record retained at
`collatz/theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/verify/refutation_review/`;
L12 consumes nothing (`depends_on: []`) and L13 consumes L12 only, so there
is no cycle. The grade's first condition, L12 at proved, tier 1, no stale
mark when the acceptance is filed, is met, and a single reading applies;
nothing is pending. This filing sets L14's row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L14
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no tier
of its own, and this filing supplies none. The acceptance rests on L12 at
tier 1 with no stale mark, and the grade is written conditional on that
tier. Under the standing rules, if L12 later falls to tier 0 for want of a
retained record rather than by refutation, the acceptance stays in force and
the card discloses L12's live standing, the grade being governed by its
condition; a refutation of L12 would make L14 stale. L13's standing does not
bear on the acceptance. The acceptance is recorded here at filing by the
integrator, distinct from the author, the reviewer and the grader, against
the ledger regenerated at this landing; the author records nothing. The
grade's five conditions are met as follows: L12's live row reads proved,
tier 1, no stale mark at this filing, the ledger as of 2026-09-18T20:53:20Z
(condition 1); the report, the grade, both reviewer legs and the twelve
controls with their transcripts are filed here, identified by date
(2026-09-18T14:25:53Z) and repository-relative paths, with the path
maintenance the Filing edits paragraph discloses and no launch command or
name of a session or seat (condition 2); Finding 1 is reconciled by option
(a), the reviewed bytes kept, as the Reviewed bytes paragraph states
(condition 3); the card's Standing and Roadmap are reconciled in the same
change, the earlier unrecorded review's description superseded, the
retained-record Roadmap item discharged, reviewer and grader named by role
and model, and no tier asserted beyond citing the grade (condition 4);
`collatz/lemmas.md` and `collatz/standing.md` are regenerated at this
landing, never hand-edited (condition 5).

**Reviewed bytes.** The `statement:` field with its convention paragraph,
`_proof.md`, `evidence/_index.md` and `evidence/main.py` are the reviewed
bytes: before this filing the folder
`collatz/theory/g2_divergence/c1/L14_odd_children_rotation` was unchanged
since 2026-09-18T14:25:53Z. This filing changes the card's `tier:` line,
`updated:` stamp and body (Standing and Roadmap), adds the `evidence/verify/`
pages and this folder, and adds the `verify/` index row and a new `updated:`
stamp to `evidence/_index.md`; no mathematical text changed, and the
statement field, `_proof.md`, `evidence/_index.md` and `evidence/main.py`
are byte-identical to their text of 2026-09-18T14:25:53Z (on 2026-10-03 the
statement field, `_proof.md` and `evidence/main.py` were still that text,
and `evidence/_index.md` differed from it only by its `verify/` row and
`updated:` stamp). Finding 1 is reconciled by the grade's
third condition, option (a): the reviewed bytes are kept, and the statement's
"machine-witnessed for D <= 6" is true of the card's retained evidence,
`main.py`'s own witness loop covering D = 2..6 (as `evidence/_index.md` and
the proof's caveat say) and the filed `independent_leg.py` witnessing
D = 1..9 by check E2, the D = 1 pair being m = 2 and m = 4 with depth-1
shapes {E} and {E, O}. The one-token repair the report offers (statement
"2 <= D <= 6", or `range(1, 7)` in `main.py`) is not made; the wording the
review notes under Findings 2, 3 and 4 is not applied; each is an edit to a
reviewed byte and, when made, is disclosed on the card's standing line and,
for the evidence, in `evidence/_index.md`; a statement edit refreezes the
statement and needs its own review.

**Legs.** `independent_leg.py` is the reviewer's independent leg: standard
library only, no repository import, C defined locally, routes A-F as its
docstring lists them (forward orbits, cycle tracing and modular
exponentiation, the valuation identity without big integers, seeded random
windows, direct C-inversion trees with witnesses, hand tables for D = 1..4).
`crosscheck_author_shape.py` imports the frozen author program
(`evidence/main.py`, byte-identical to the extraction) and `tools`, both
located from its own path, and `independent_leg.py` beside it. Neither reads
or writes a file. From the repository root, with `E` the evidence folder and
`W` this folder:

```sh
E=collatz/theory/g2_divergence/c1/L14_odd_children_rotation/evidence
W=$E/verify/refutation_review
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $E/main.py --quick
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $E/main.py
python3 $W/independent_leg.py
PYTHONDONTWRITEBYTECODE=1 python3 $W/crosscheck_author_shape.py
```

The author evidence ends `ALL CHECKS PASS (15 checks)`, exit 0, in both
modes, each under a second. `independent_leg.py` prints 18 `[ok]` lines
(A1-A7, B1-B4, C1, D1, E1-E5), the E2 witness table
{1: (2, 4), 2: (2, 4), 3: (10, 16), 4: (2, 8), 5: (34, 52), 6: (8, 26),
7: (106, 160), 8: (26, 80), 9: (322, 484)}, the D = 1..4 hand tables of leg
F, and ends `ALL INDEPENDENT CHECKS PASS`, exit 0, in about 1 s; a failed
check prints `[FAIL]` and the leg exits 1. `crosscheck_author_shape.py`
prints four `[ ok ]` lines and two informational lines (the author witness
loop range 2..6 and the D = 1 hand witness), exit 0. At this filing every
line above ran as written, the author evidence and both legs under the
system Python 3.13 and under the repository's `.venv` (Python 3.12, through
`uv run --no-sync python`), with these results and identical output across
interpreters. `independent_leg.out` and `crosscheck_author_shape.out` are the
outputs captured at this filing from those runs; the reviewer recorded no
output file for either leg, and the grader captured none; the report and the
grade record the same counts, witnesses and exit codes; the captures show
what the legs print and carry no weight of their own. The grader's
spot-check program is not filed; nothing of the grader's is retained beyond
`grade.md`.

**Planted controls.** The twelve controls of attack 8 are filed on
[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review/mutants/_index|the
mutants/ page]] as full copies of the frozen `evidence/main.py` as of
2026-09-18T14:25:53Z, each with one line changed
(`diff $E/main.py $W/mutants/<name>.py` shows the change), beside the
reviewer's quick-mode transcript of each (`<name>.out`). Each takes
`--quick` like the author evidence and imports `tools`:

```sh
for f in $W/mutants/*.py; do
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $f --quick; echo "$f exit $?"
done
```

At this filing all twelve ran from the repository root under Python 3.13
with the exit codes the report states (m3 and m12 exit 0, the other ten
exit 1) and transcripts byte-identical to the filed ones, except that
`m5_J_minus_1.out`'s traceback names the script by the path it ran from;
the filed transcript writes that path as
`<record folder>/mutants/m5_J_minus_1.py`.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, its u = 1 convention paragraph, the proof and the
author evidence as of 2026-09-18T14:25:53Z under the full contract, on a
read set that excluded the card body, every research page, every prior
report and grade and every `evidence/verify/` folder (this card had none).
L14 has no Lean declaration; no fidelity judgment exists and tier 2 is not
asserted. The computations are finite (the author evidence's sweeps to u <=
4999, N <= 6561, D <= 8, h <= 7; the leg's v <= 10^6, h <= 12 and 19,
N <= 200000, D <= 9 exhaustive over 30 periods and D <= 10 random to
10^12); the general clauses rest on the re-derived proofs, not on these
ranges. Minimality of the modulus in (R) is not claimed in general and this
record does not establish it; it is witnessed for D = 1..9. The findings
with the reviewer's one-token repair for Finding 1 are recorded on the
card's Roadmap and not applied; any edit to the statement field moves the
bytes off this reviewed subject and is a new subject needing its own
review.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended, each `title` its own heading.
Inside the report, paths outside the repository change and nothing else: the
frozen-subject item of the Subject block names the review checkout neutrally
("a read-only checkout of that revision") in place of its path; the extraction
item describes the extraction folder ("a frozen extraction folder in scratch,
not filed") in place of its path; the code-location item names this folder in
place of the reviewer's scratch `work/` folder, says how
`crosscheck_author_shape.py` located its imports at review time and locates
them as filed, and gives the author rerun line from the repository root with
`PYTHONPATH=.` in place of the extraction folder and the review checkout's
path, saying how it ran at review time; and the last Limitations bullet says
the code was written in a scratch folder outside the repository in place of
naming that folder. Inside the grade, the report-graded item names the filed
`report.md` and the legs beside it by this folder's repository path in place of
the reviewer's scratch paths (at grading time the grader read the reviewer's
scratch copies, since filed here with the path maintenance this paragraph
discloses), the subject item names the review checkout neutrally, the section 3
sentence on the grader's spot-check program says "scratch only, not filed" in
place of its scratch path, and the third condition is re-wrapped so that no
line break falls inside the hyphenated word "machine-witnessed" (whitespace
only). The report's attack 8 names the controls' folder as `work/mutants/`, the
reviewer's scratch sub-folder at review time; the files sit in `mutants/` here.
The grade's second condition, which says the report's rerun lines and the
cross-check's import point at scratch and checkout paths, describes the record
before filing and is met as this page describes. No mathematical sentence,
count, finding, verdict or condition changed, and the reviewer's and the
grader's spellings are kept. In `crosscheck_author_shape.py` the three absolute
paths (the extraction's `main.py`, the review checkout for `tools`, the scratch
`work/` folder for `independent_leg.py`) are replaced by paths computed from
the file's own location, its docstring says so, and no check changed;
`independent_leg.py` and the twelve control copies contained no machine-local
path and are filed byte-identical to the reviewed and graded copies; eleven
transcripts are filed byte-identical, and `m5_J_minus_1.out` has the scratch
prefix of its three traceback lines written as `<record folder>`.
`independent_leg.out` and `crosscheck_author_shape.out` are the reruns at this
filing, as the Legs paragraph says. These edits were made at filing by an
integrator who is neither the reviewer nor the grader, after the grade was
written. The machine-local paths removed carried a home-directory user name,
the name of the review checkout and a scratch prefix holding a temporary root
and its folder identifier; no other name of a person, seat, session or harness
was present to remove. The extraction folder is not retained (the subject is
the named paths as they stood on 2026-09-18T14:25:53Z). Reviewer and grader
are identified by role and model only.
