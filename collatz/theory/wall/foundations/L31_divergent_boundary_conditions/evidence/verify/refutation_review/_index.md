---
name: theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review
desc: |
  Independent refutation-charge whole-claim review of L31 as of
  2026-09-18T14:25:53Z: the reviewer's report (verdict refutation-failed;
  five findings, none a counterexample or a defect in a load-bearing step)
  with a standard-library leg and eleven mutants of the author evidence, and
  the separate grader's grade (PASS; tier 1 asserted under its premise
  condition on L29 and L30, the acceptance L31's tier 1 cites); both by
  fresh-context sessions named by role and model.
tags: []
sources: []
created: 2026-09-18T21:10:00Z
updated: 2026-10-03T02:29:25Z
---

# theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/_index|..]]

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review/author_full.log|author_full.log]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review/author_quick.log|author_quick.log]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review/grade|grade]]: Grade of the L31 refutation-charge whole-claim review as of
2026-09-18T14:25:53Z by a separately spawned fresh-context session (Claude
Fable 5.1): contract and independence checks with the content test, the
grader's own re-derivation of the floor, the window and the
empirical-measure packaging, reruns of the author evidence and the
reviewer's leg, its own reproduction of Findings 1 and 2; grade PASS, tier
1 asserted conditional on L29 and L30 at tier at least 1 at filing.

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review/independent_leg.out|independent_leg.out]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review/independent_leg.py|independent_leg.py]]: ...

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review/mutants/_index|mutants/]]: The eleven mutants of the L31 review: copies of the frozen
evidence/main.py as of 2026-09-18, each with one deliberate edit (the
ceiling, a certificate digit, the period-18 odd count, the envelope
constant, the floor constant 8 to 5, 6 and 7, the 7-chain past arrival,
the gap bound, the tail band, the 0-run symbol), run in --quick mode:
eight caught (exit 1), the floor mutants 6 and 7 surviving in quick and
full mode (Finding 1), the gap mutant surviving as the sharp bound
predicts.

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L31 as of 2026-09-18
by a fresh-context session (Claude Fable 5.1): eleven attacks on clauses
(i) to (vi) with a standard-library leg in exact arithmetic (the floor
chain at and past arrival at 1, the enumeration of positive 3n-1 cycles,
the recoding by substitution), eleven mutants and two planted map defects
on the author evidence; five findings, none a counterexample or a defect
in a load-bearing step; verdict refutation-failed.

***

**Subject.** L31 as of 2026-09-18T14:25:53Z, read from a frozen extraction
taken from a read-only worktree that held the repository as it stood on
that date, so that the card body was not read. Paths: the `statement:` field
of
`collatz/theory/wall/foundations/L31_divergent_boundary_conditions/_index.md`
with the card's Conventions and Scope paragraphs (nothing else of the card),
`_proof.md`, `evidence/_index.md` and `evidence/main.py` in that folder; the
statement fields of
`collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md` and
`collatz/theory/wall/foundations/L30_golden_mean_conjugacy/_index.md` (the
premises, in the extraction's `premises/`); the L29 and L30 rows of
`collatz/standing.md` at that revision; the required input `tools/` at the
same revision (the reviewer read `tools/__init__.py`, `tools/core/maps.py`
and `tools/core/harness.py` with a name listing of `tools/`, incorporated
into the subject by the statement's own convention that the shared package
fixes the maps); `wiki/verification.md` in full and the Tiers section of
`wiki/anatomy.md`, with the exposure recorded below. The scope is the whole
statement field, clauses (i) through (vi): the exact orbit algebra, the log
accounting, the odd-density trichotomy with its graded refinement, growth
envelope, cycle densities and T-side recoding, the empirical-measure
packaging with the rigidity room 2^60 > 6^23, the two caveats, and the
cousin displays, under the Conventions paragraph (C and T from the tools
package; pi, Sigma_GM, Q and mu_M from L30; K and Lambda from L29; every
logarithmic comparison an integer-power inequality) and the Scope paragraph
(pointwise throughout; (iv) rigorous empirical measures; the 2^{-72} clause
conditional on its named external input). The grader read the same subject
paths, the two premise statement fields and the two standing rows from a
read-only worktree of that state, checked the extraction byte-identical to
the committed files of 2026-09-18T14:25:53Z for every file, and did not
receive the reviewer's assignment text. The extraction is not retained; the
subject is the named paths as they stood on 2026-09-18T14:25:53Z.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran eleven attacks and returned **refutation-failed**: "No
clause of the frozen statement is false and no load-bearing step of the
proof is missing or unsupported." By hand: the ceiling (iii)(a) from the
absence of 11; the floor (iii)(b) with the exact constant collapse
3 · 2 · (4/3) = 8 and the substitution direction; the graded refinement of
(iii)(c) by a subsequence along which (log n_k)/k converges, with the
envelope's equality 16 = 16 at (n_0, k) = (1, 1); the cycle clauses (iii)(d)
with the 20/3 collapse, the equality analysis delta = 1/3 iff every odd
cycle value is 1, and the 2^{-72} chain from a/p < 1/2 and ln 6 > 1; the
recoding (iii)(e) with the exact interpolation gap (K - a(K))/(K(K + 1)),
whose sharp bound is 1/k against the proof's valid 2/k; the weak-*
compactness, invariance, support in X_s, upper edge mu[1] <= 1/2 through
the empty cylinder [11] and vanishing-step connectedness of (iv), with
2^60 > 6^23 reduced to 2^37 > 3^23; the 0-run/valuation identity of (v)(a)
and each link of the (v)(b) chain, the last being L29(iv); the 5n+1 floor
8 < 10 and the 3n-1 sign reversal of (vi); and the sorting of every clause
by its quantifier. By machine (`independent_leg.py`, standard library only,
exact integers and Fractions, the maps re-implemented, no `tools` import;
ten checks): the algebra (i) with rho from the closed form at every step,
the multiplicative form of (ii), the ceiling, the floor chain and the
envelope on every n_0 < 2^12 for 60 steps without stopping at 1 and on 40
seeded 64-bit starters for 300 steps; the floor chain at and three laps
past arrival at 1 for every n_0 < 3000, tight at n_0 = 2^m, k = m and at
n_0 = 1, k = 3 where the constant 7 fails; the enumeration of every
positive 3n-1 cycle with minimum element at most 2 x 10^5 (exactly three:
through 1, 5 and 17) with rho_p < 0, 3^a > 2^e and 6^a > 2^p on each; the
recoding through the substitution 0 -> 0, 1 -> 10 on 609 starters for 80
T-steps; the 0-run identity and the finite (v)(b) link; the certificates,
the collapses, the threshold identity u/(1 + u), the 2^{-72} chain, the
stationarity of (2/3, 1/3), e < 3 and the 5n+1 algebra; the ceiling witness
2^30 - 1; and the convergent tail. The author evidence was rerun in both
modes (exit 0, 7 checks) and eleven mutants were planted on it, eight
caught and three surviving, two of them (the floor constant 8 to 7 and to
6) the witness of Finding 1 and the third (the gap 2/k to 1/k) consistent
with the sharp bound; two map defects were planted on scratch copies of
the shared package (not filed): the charter-map defect made the cycles
and tightness legs fail and then hung the tail leg (Finding 5), and the
shortcut-map defect made the recoding leg fail with exit 1. Five findings,
none a counterexample or a defect in a load-bearing step: `sweep_orbit` in
`evidence/main.py` breaks on arrival at 1 before evaluating that step's
checks, so the floor chain n_0 8^{a(k)} >= 2^k is never checked where it is
tight, the constant 8 can be replaced by 7 or 6 with all 7 checks passing
in quick and full mode, the separate tightness leg
`all((2**m) * 8**0 == 2**m ...)` reads no orbit, and the evidence index's
"at every C-step" holds only for the steps strictly before arrival; the
mathematics is unaffected (Finding 1, medium, evidence contract); the
descriptor "the two known positive 3n-1 cycles" in statement (vi)
miscounts, three being known (through 1, 5 and 17), with the omitted
trivial cycle (1, 2) also complying (p = 2, a = 1, 6 > 4,
delta = 1/2 > log2/log6), and the two named cycles satisfying the stated
inequalities (Finding 2, low, wording); the graded refinement in (iii)(c)
does not restate "for a divergent orbit", without which it is false on the
trivial cycle (c = 0, alpha_k -> 1/3), the clause context and the proof
carrying the restriction (Finding 3, low); the Conventions paragraph's
"every logarithmic comparison reduces to an integer-power inequality,
carried inline in the proofs" is overbroad, the 2^{-72} clause using
ln 6 > 1 (e < 6) and the "sharper" comparison log2/log(20/3) > 1/3 having
its integer form 24 > 20 in the evidence but not in the proof text
(Finding 4, low); and `check_convergent_tail` iterates `while n != 1` with
no step cap, so a planted map defect hangs the program without an exit
code (Finding 5, low). Part (e): L29 and L30 with role, status, tier and
stale mark from the frozen rows (below); no other claim is cited. The
grader (separately spawned fresh-context session, Claude Fable 5.1;
`grade.md`) found every contract part present and the independence record
clean, confirmed the extraction byte-identical to the subject as of
2026-09-18T14:25:53Z, re-derived the floor and window from the log
accounting, the graded form, the empirical-measure packaging with the upper
edge, support and connectedness, the rigidity certificate and the remaining
clauses, reran the author evidence in both modes (exit 0, 7 checks) and the
reviewer's leg (exit 0, ten checks), reproduced Finding 1 by its own
instrumentation of `sweep_orbit` and its own sweep including arrival and
six steps beyond (the 8-chain holds for every n_0 <= 5000, the 7-chain
fails for 79 of them, first at n_0 = 1, k = 3), reproduced Finding 2 by
its own enumeration, ruled Finding 2 a descriptor error and not a false
clause, and recorded **PASS**. Tier asserted: 1, in the grader's words:
"Under the tier law and the verification contract, a PASS grade on a
refutation-charge whole-claim review whose verdict is refutation-failed is
the tier-1 acceptance. This PASS is the tier-1 acceptance for L31 as of
2026-09-18T14:25:53Z." Tier 2 is not in question: no Lean declaration is
involved.

**Independence.** Fresh context on both sides: the reviewer read the
extraction, the two law pages and the three `tools/` files with a name
listing of `tools/`, and nothing else: not the L31 card file, any other
card, research page, `evidence/verify/` folder, review or grade, the live
ledger or the live standing table; it made no search of the tree outside
`tools/`, received no messages, delegated nothing, and wrote only under a
scratch folder outside the repository; the frozen subject stayed unchanged
(the worktree at the full hash with a clean status; the extraction's seven
files unmodified at the end). One read-set exposure is on record: a
`grep -n -i tier` over `wiki/anatomy.md` printed twenty one-line fragments
from outside the Tiers section (field names, generated-view sentences).
The reviewer disclosed it in the report's Subject and Independence
sections; the grader ruled it **immaterial** by the content test (corpus-law
text with no mathematics and nothing about L31; nothing in the report could
only have come from those fragments, and no attack direction followed
them). The grader was given only its grading assignment and read the card's
Standing, Status, History and Roadmap text only for the non-blind checks
the contract assigns to it; its content test against that text, which
described an earlier unrecorded review, found the report's overlapping
content (three positive 3n-1 cycles through 1, 5, 17; the 8-to-7 constant
mutation) derived in the reviewer's own retained code, and on the 8-to-7
mutation a different, more specific result than the card text (the author
harness does not catch it; the reviewer's leg does). Independence is met.

**Dependency rows.** `depends_on: [L29, L30]`, and the frozen statement,
proof, evidence index and evidence program consume no other claim: L29(i)
(dichotomy and distinctness) is load-bearing in (ii), (iii)(c) and the
setting, L29(ii) K and L29(iii) Lambda are definitional, and L29(iv) is
load-bearing as the last link of (v)(b); L30(iii) (the conjugacy, no-11,
the block substitution, pi a homeomorphism with pi o C = sigma o pi) is
load-bearing in (iii)(a), (iii)(e) and (iv), L30(v) for the comparison
mu_M[1] = 1/3, and Q is definitional; the report confirmed that nothing
beyond the premise statements is consumed and that the definitional
material is well defined without tier-0 input, and the grader re-read the
frozen statement and proof and found the two citations to match
`depends_on`, no consumed row omitted. The report read the L29 and L30 rows
of `collatz/standing.md` as of 2026-09-18T14:25:53Z from the extraction:
L29 proved, tier 1; L30 proved, tier 1; no stale mark on either. The grader
read the same frozen rows and the live `collatz/lemmas.md` and
`collatz/standing.md` as of 2026-09-18T19:46:23Z: the same readings. At
this filing the two rows read the same as of 2026-09-18T20:53:20Z, the
revision this landing builds on, and in the ledger regenerated at this
landing (this landing changes neither), so the grade's first condition is
met and part (e) is satisfied under the frozen and the live reading alike.
Neither premise consumes a claim (`depends_on: []` on both), so there is no
cycle; each was accepted before this claim on its own filed record, L29 on
the review of 2026-09-18T02:57:59Z under its card's
`evidence/verify/refutation_review/` and L30 on the review of
2026-09-18T12:20:51Z under its card's `evidence/verify/refutation_review/`;
the order is L29, L30, then L31. This filing sets L31's row to tier 1 on
this record; the ledger regenerated at this landing reads the row so.

**Standing and condition.** The grade's acceptance is in force from this
landing: L31 stands at tier 1 citing `grade.md` and `report.md` and asserts
no tier of its own; the acceptance is recorded here at filing by the
integrator, distinct from the author, the reviewer and the grader, and the
author records nothing. The grade's first condition governs
(`wiki/verification.md`: an accepted review is read at its filing, and a
grade written conditional on a premise's tier is governed by its
condition): it requires
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]] and
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] to stand
at tier at least 1 with no stale mark in the live ledger at filing, and
they do, as the rows above record. Should either later fall to tier 0 for
want of a retained record rather than by refutation, this acceptance stays
in force and the card discloses the premise's live standing; should either
be refuted or return to open, L31 becomes stale under the standing rules,
and the card says so. The grade's remaining conditions are met as this page
and the card record: the report and the reviewer's leg are filed here by
revision and repository-relative paths with the machine-local paths
replaced and roles by model only (condition 2); the descriptor miscount of
Finding 2 is reconciled by leaving the frozen statement and disclosing the
miscount in the card's Standing paragraph, the first of the two courses the
grade offers, so the reviewed text is the current text (condition 3); the
card discloses that the evidence sweep does not check the arrival step at 1
and that the floor-chain tightness leg reads no orbit, and the recommended
repair of `evidence/main.py` stands on the card's Roadmap, not made
(condition 4); Findings 3 to 5 are recommended edits, recorded on the
card's Roadmap and not made (condition 5).

**Reviewed bytes and the findings.** The acceptance applies to the
`statement:` field with its Conventions and Scope paragraphs, `_proof.md`,
`evidence/_index.md` and `evidence/main.py` as they stood on
2026-09-18T14:25:53Z, which are the current text: before this filing the
folder `collatz/theory/wall/foundations/L31_divergent_boundary_conditions`
was unchanged since 2026-09-18T14:25:53Z, and this filing changes the card's
`tier:` line, `updated:` stamp and body from its Standing paragraph onward,
adds `evidence/verify/_index.md` and this folder, and changes
`evidence/_index.md` only in its `evidence/verify/` link row (the verify
page's description) and its `updated:` stamp; no reviewed byte changed, so
the reviewed text is the current text. None of the findings is applied.
Finding 2's repair (the descriptor "the two known positive 3n-1 cycles" made
"the two known nontrivial positive 3n-1 cycles", or all three cycles named,
in statement (vi), the proof's matching sentence, the Scope paragraph's "both
known positive cycles", and the evidence program's docstring and index) and
Finding 3's restatement "for a divergent orbit" in the graded refinement
are edits to reviewed bytes, the first two of them to the statement field,
and each refreezes the statement and needs its own review; Finding 1's and
Finding 5's repairs of `evidence/main.py` (check the chain at and past
arrival; run the orbit of 2^m in the tightness leg; cap
`check_convergent_tail`) and Finding 4's tightening of the Conventions
paragraph (ln 6 > 1 named as the one comparison that is not between
integer powers; 24 > 20 written into the proof) are edits to reviewed bytes
that the grade recommends and does not condition the tier on. Each is an
open Roadmap item on the card, disclosed on the card's standing line when
made.

**Legs.** `independent_leg.py` is the reviewer's leg (standard library
only: `math`, `random`, `re`, `sys`, `fractions`; the maps re-implemented,
no `tools` import; it reads no files; the 64-bit starters come from a fixed
seed): ten checks as listed above, one `[ok]` line each, ending `ALL PASS`,
exit 0. The eleven mutants under `mutants/` are copies of the frozen
`evidence/main.py` with one deliberate edit each (two of them touch that
edit at two lines: the ceiling check appears twice, and the certificate
digit sits in the docstring and the check), run in `--quick` mode with
`tools` importable; each edit is described on
[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review/mutants/_index|the
mutants/ page]], and the output captured at this filing is the `.py.out`
file beside each copy, with `.py.full.out` beside the two floor mutants
that also ran in full mode. The reviewer's two planted map defects on
copies of the shared package (`shim2/tools`, `shim3/tools` in the report)
were not delivered for filing; the report records what each did (the
charter map's odd branch made 3n + 3 prints two FAIL lines and then hangs
in `check_convergent_tail`; the shortcut map's odd branch offset by one
makes the recoding leg fail with exit 1). The grader's checks (section 3
of the grade: its instrumentation of `sweep_orbit`, its sweep to
n_0 <= 5000 including arrival and six steps beyond, its enumeration of
3n-1 cycles) were run from the grader's own code, which was not delivered
for filing; the grade records what it checked and observed. From the
repository root, with `W` this folder:

```sh
W=collatz/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review
uv run --no-sync python $W/independent_leg.py
for m in $W/mutants/*.py; do
  uv run --no-sync python $m --quick; echo "$(basename $m) exit $?"
done
uv run --no-sync python collatz/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/main.py --quick
uv run --no-sync python collatz/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/main.py
```

`independent_leg.py` ends `ALL PASS`, exit 0; eight mutants exit 1 and end
with a `FAILURES (<n> of 7 checks): ...` line naming the failing check or
checks, and three (`m_floor6`, `m_floor7`, `m_gap1`) end
`ALL CHECKS PASS (7 checks)`, exit 0; the author evidence ends
`ALL CHECKS PASS (7 checks)`, exit 0, in both modes. At this filing every
line above ran as written from the repository root with the repository's
`.venv` (Python 3.12, `tools` resolved to the repository,
`PYTHONDONTWRITEBYTECODE=1`) and gave these codes and lines: the leg in
about 25 s of wall time through `uv run`, the author evidence in about
1.4 s quick and 5.3 s full, each mutant in about a second in quick mode and
the two floor mutants in about 4 to 5 s in full mode, both still exit 0.
`independent_leg.out`, `author_quick.log`, `author_full.log` and the
`mutants/*.out` files are the outputs captured at this filing from those
runs; the reviewer recorded no output file and the grader delivered none;
the report records the leg in about 12 s and the author evidence in 0.56 s
quick and 2.7 s full, the grade the leg in about 10.5 s user and the author
evidence in 0.6 s quick and 3.4 s full user, all with the same counts and
exit codes; the captures show what the legs print and carry no weight of
their own.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as written on
2026-09-18T14:25:53Z, under the full report contract: restatement of all
six clauses, a checklist with every canonical mode, named pattern and the
Collatz-specific item given a verdict, three re-derived weakest steps (the
(iii)(b) substitution, the (iii)(c) graded refinement, the (iv)
connectedness), the strongest attack (the tight points of the floor chain,
which held; against the evidence, the surviving 7- and 6-mutants of
Finding 1), the dependency reading, and eleven attacks with a runnable leg.
The grade's PASS is the tier-1 acceptance of the whole statement, in force
under its premise condition as stated above. The machine legs are finite
(the ranges above); the asymptotic clauses over divergent orbits ((ii)'s
o(k), (iii)(c), (iii)(e), (iv)) have no computational instance, no
divergent orbit being available, and rest on the re-derivations in the
report's parts (a) to (d) and the grade's section 3, as the report's
Limitations say. The 2^{-72} clause of (iii)(d) is accepted as the
conditional it states, its external computational input named and not
verified here. The evidence index's "quoted five-digit decimal
truncations" are certified by the evidence, with no such decimals in the
statement, proof or index (a limitation the report records). No Lean
declaration is involved.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended, each `title` its own
heading. Inside the report, paths outside the repository change and nothing
else: the frozen-subject item of the Subject block names the review
worktree neutrally ("a read-only worktree of that revision") in place of
its path; the extraction item describes the extraction folder ("a scratch
folder, not filed (the subject is the paths below as they stood on
2026-09-18)") in place of its path; and the code-location item names this
folder in place of the reviewer's scratch `work/` folder, says the two shim
copies are not filed, and writes the repository root by role in the
author-evidence rerun line in place of the review worktree's path, its
lead-in saying so in place of "exactly as commissioned". Inside the grade,
the subject item names the review worktree neutrally and the report-graded
item names the filed `report.md` by repository path;
`PYTHONPATH=<worktree>` in the grader's rerun note already named the
worktree by role. The grade's independence section and the report's
Limitations name the leg as `work/independent_leg.py` and the mutants as
`work/mutants/`, the reviewer's scratch sub-folder at review and grading
time; the leg sits flat in this folder under its own name and the mutants
under `mutants/`. The grade's second condition, which says the report's
paths are machine-local scratch and worktree paths, describes the report
before filing and is met as this page describes. No mathematical sentence,
count, finding, verdict or condition changed, and the reviewer's and the
grader's spellings are kept (the report's "each a one-line change" is the
reviewer's description; the two mutants that touch two lines are noted
under Legs). `independent_leg.py` and the eleven mutant copies contained no
machine-local path and are filed as delivered. The outputs filed beside
them are the reruns at this filing, as the Legs paragraph says. These edits
were made at filing by an integrator who is neither the reviewer nor the
grader, after the grade was written. The machine-local paths removed
carried a home-directory user name and a scratch prefix holding the
harness's temporary root and its session folder; no other name of a person,
seat, session or harness was present to remove. Not retained: the
extraction folder (the subject is the named paths as they stood on
2026-09-18T14:25:53Z), the two shim copies of the shared package, and any
grader script. Reviewer and grader are identified by role and model only.
