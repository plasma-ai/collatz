---
name: theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0
desc: |
  Independent refutation-charge whole-claim review of L25 at subject
  revision 01e88d5a0: the reviewer's report (verdict refutation-failed;
  six findings, none load-bearing) with its independent leg, planted
  controls and logs, and the separate grader's grade (PASS; tier 1 in
  force only while L24 stands at tier at least 1, L24 promoted first)
  with its spot-check, both by fresh-context sessions identified by role
  and model; the condition met at this landing; the record L25's tier 1
  cites.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0

[[theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/_index|..]]

[[theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0/grade|grade]]: Grade of the L25 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence
checks, the grader's own re-derivation of the micro-claim and the odd
case of (i)=>(ii) with a symbolic 2-adic spot-check, reruns of the
author evidence and both reviewer legs; grade PASS, tier 1 asserted for
L25 at 01e88d5a0, in force only while L24 stands at tier at least 1
with no stale mark and L24's acceptance is filed first, with filing
conditions.

[[theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0/independent_leg.py|independent_leg.py]]: ...

[[theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0/independent_leg_1e6.log|independent_leg_1e6.log]]: ...

[[theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0/planted_controls.log|planted_controls.log]]: ...

[[theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0/planted_controls.py|planted_controls.py]]: ...

[[theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0/report|report]]: Refutation-charge whole-claim review of L25 at revision 01e88d5a0 by a
fresh-context session (Claude Fable 5.1): the step-fusing identities,
both strong inductions and the micro-claim v(n) <= k re-derived, the
corollary's two L24 instantiations attacked, a counterexample search to
10^6 by a structurally different route and six planted controls against
the author evidence; verdict refutation-failed, six findings, none
load-bearing, part (e) under both readings of L24.

[[theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0/spot_check.py|spot_check.py]]: ...

***

**Subject.** L25 at revision `01e88d5a0`
(`01e88d5a0095d98557da460abc3b43cf79eda510`), read by the reviewer from a
frozen extraction of these paths, so that the card file was not opened: the
`statement:` field of
`collatz/theory/spine_potential/L25_reaching_one_equivalence/_index.md`
(card lines 11 to 20; status proved, tier 0, `depends_on: [L24]`; the
card's body and front-matter tier were not supplied), `_proof.md`,
`evidence/_index.md` and `evidence/main.py`; the `statement:` field of the
premise `collatz/theory/spine_potential/L24_windowed_descent_schema/_index.md`;
the L24 and L25 rows of `collatz/standing.md` at that revision;
`wiki/verification.md` in full and the `## Tiers` section of
`wiki/anatomy.md` (lines 280 to 322), read in a read-only worktree of the
revision. `tools/` was not opened, the evidence importing only `sys`.
Excluded from the read set and not opened: this card's body, L24's card and
proof, every other card, research page, `evidence/verify/` folder, review
and grade, and the live ledger. The grader read the same subject from a
read-only worktree at `01e88d5a0`, the report, the reviewer's two legs with
their logs, the two law pages and the `Collatz.L25.claim` row of
`lean/Manifest.json` at that revision. The reviewer confirmed that the
extraction's three committed files match the commit's blobs, and the grader
confirmed that its statement and premise cuts equal the two `statement:`
fields verbatim and its standing rows equal the two rows of
`collatz/standing.md` at `01e88d5a0`; subject defect: none.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) returned **refutation-failed** on the whole statement
field: "No counterexample, no unproved load-bearing step, and no checklist
failure was found in the frozen statement field or its proof." Ten attacks
ran: the step-fusing identities re-derived; both strong inductions checked
for a presupposed termination (none: each appeal to the hypothesis is at
k - 1, k - 2 or k - v with v >= 1, all strictly below k, with the start in
Z_{>=1}); the micro-claim v(n) <= k re-derived by two routes and probed at
its sharp boundary i = v (controls E and F); the odd(n) normalization on
even n checked to 10^6; the Syr-invariance of odd Z_{>=1} and L24's typing
hypotheses re-derived; the corollary's quantifier matched against L24's
conclusion at both instantiations; the k >= 0 against k >= 1 reading of
"contains 1" shown immaterial; a counterexample search to 10^6 by a route
structurally different from the author's (`independent_leg.py`: explicit
orbit lists, the two set inclusions, the index map T^j(n) = C^{i_j}(n), the
step-count arithmetic, the micro-claim through the minimal step count); the
author evidence rerun verbatim in both modes with six planted controls
(`planted_controls.py`); and the checklist item by item, every canonical
mode and named pattern carrying a verdict. Six findings: (1) no
mathematical defect in the statement field or the proof, severity none;
(2) the reach-1 witness leg `check_agreement` verifies that each of C, T
and Syr reaches 1 but never tests the orbit inclusions or the step-count
relations the proof asserts, so under correct maps it has no failing input
inside the verified range -- minor, not load-bearing, `check_fusing` and
`check_microclaim` testing the proof's identities exhaustively to the
bound; (3) Remark 2 of `_proof.md` states the micro-claim with both guards
`odd n != 1` and `k >= 1` and says the guard is needed, where either alone
excludes the false instance n = 1, k = 0 -- cosmetic, the proof body
correct; (4) the corollary's parenthetical "noting Syr(1) = 1 keeps the
space invariant" under-justifies an invariance that holds by construction,
Syr(n) being odd and at least 1 for every odd n -- cosmetic; (5) the
`main.py` link row of `evidence/_index.md` ends in a literal `...`
placeholder -- cosmetic; (6) L24 reads tier 0 in the frozen rows and is
load-bearing for the corollary alone, so part (e) fails for the corollary
under the frozen reading and passes for the whole statement field under the
prospective one. The grader (separately spawned fresh-context session,
Claude Fable 5.1; `grade.md`) found every contract part present and
identifiable, checked the assignment (no consumed row omitted; the
extraction matches the commit), made the content test against excluded
material, re-mapped the restatement against the statement field, re-derived
the two load-bearing steps (the micro-claim in (ii)=>(iii) and the odd case
of (i)=>(ii)) and the corollary's typing, reran the author evidence, both
reviewer legs and a spot-check of its own (`spot_check.py`), confirmed
Findings 2 to 5 as stated and not load-bearing, and graded the report
**PASS**, asserting **tier 1 for the whole statement field of L25 at
`01e88d5a0`, in force only while L24 stands at tier at least 1 with no
stale mark in the live ledger, L24's acceptance filed and its tier recorded
first**: "If L24 does not reach tier 1 (its grade is not PASS, or its
acceptance is not filed first), the current reading governs: the
corollary's load-bearing citation is tier 0, part (e) fails for the
statement field as a whole, and L25 stays at tier 0 with this grade on file
and its card disclosing that the acceptance awaits L24. The three
equivalences carry no premise, but the statement field is one claim and
takes no partial tier."

**Independence.** From the report's own independence section: the reviewer
is a fresh-context session given only its assignment, with no part in
writing, editing or discussing L25, L24, their proofs or evidence; it read
the six extraction files and the two law pages and nothing else; no
messages were received or sent, nothing was delegated, no search over the
tree was run; the frozen subject stayed unchanged (the commit resolves and
the three committed files match its blobs); the extraction was left as
supplied, apart from a transient `__pycache__` that the import-based
planted-control driver created inside the extraction's `evidence/` and that
was removed. One item reached the reviewer beyond the extraction: the
assignment said that L24 was under review at the same time with a pending
grade. The reviewer disclosed it; the grader ruled it immaterial -- it
carries no mathematical content and is exactly the dependency-standing
instruction the contract's assignment item 6 requires. The grader's content
test found nothing in the report that could only have come from excluded
material: the card's then Standing text (its account of an earlier
unretained review, the Lean declaration and its named parts, the "folklore"
framing) appears nowhere in the report, and the report's mentions of
`evidence/verify/` are the law page's term. The grader is distinct from the
author and from the reviewer and was given only its grading assignment.
**Independence stands.**

**Dependency rows.** The report read the L24 and L25 rows of
`collatz/standing.md` at `01e88d5a0`: L24 proved, tier 0, no stale mark
shown; L25 proved, tier 0. `depends_on` is `[L24]` and the frozen proof
cites no other claim. Consumption, from the frozen bytes: L24 is
load-bearing for the certificate-transfer corollary alone; the three
equivalences are proved on the page from the map definitions and cite
nothing; the corollary's antecedent (a certificate satisfying L24's
hypothesis) is an explicit assumed hypothesis, and its derivation from
L24's statement is complete. Under the frozen reading the corollary fails
(e) as a tier-0 load-bearing citation; under the prospective reading (L24
at tier at least 1, no stale mark) the whole statement field passes (e).
The grader read the L24 row of the live ledger at grading, the ledger at
`01e88d5a0`: proved, tier 0, no stale mark, L24's grade not yet filed.
Before this landing the live table read L24 proved, tier 0, with no stale
mark (the table's stale rows are L302 and L303). At this landing L24 moves
to tier 1 on its own graded refutation-charge review at the same subject
revision, filed under
`collatz/theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/`
(grade PASS, tier 1 outright; `depends_on` empty), promoted before L25. The
ledger regenerated at this landing reads both rows at tier 1.

**Conversion and standing.** The grade's first condition is met at this
landing and governs (`wiki/verification.md`: an accepted review is read at
its filing; a grade written conditional on a premise's tier is governed by
its condition; separate reports accepted together promote the cited claim
first, then the consuming claim, and record the order on both cards).
`git diff 01e88d5a0 HEAD -- collatz/theory/spine_potential/L25_reaching_one_equivalence`
was empty before this filing, so the statement field, `_proof.md`,
`evidence/_index.md` and `evidence/main.py` are the reviewed bytes, and the
report's mathematical content is unchanged (its filing edits are disclosed
below). The conversion is recorded here at filing by the integrator,
distinct from the author, the reviewer and the grader, against the ledger
regenerated at this landing; the author records nothing. The card records
tier 1 citing `grade.md` under that condition, second in the order L24,
L25, recorded on this page and on the card; the card asserts no tier of
its own, and this filing supplies none. Should L24 later read tier 0 or
carry a stale mark for any reason, the same condition takes the acceptance
out of force and the card says so; should L24 be refuted or return to
open, L25 also becomes stale under the standing rules.

**Reviewed bytes and the findings.** This filing changes the card's `tier:`
line and its body from **Standing** onward (Standing and Roadmap), adds
`evidence/verify/_index.md` and this folder, and lets the wiki regenerate
the `verify/` row and `updated:` stamp of `evidence/_index.md` from the
verify page's desc; the statement field, `_proof.md`, the body of
`evidence/_index.md` and `evidence/main.py` are byte-identical to
`01e88d5a0`. None of the findings is applied: the suggested strengthening
of `check_agreement` (Finding 2) is not made, so `evidence/main.py` stays
the reviewed program; Remark 2's guard phrasing (Finding 3) and the
corollary's parenthetical (Finding 4) are proof-page wording left as
reviewed, any later edit being a new revision the card's Standing must
disclose; the `...` on the `main.py` row (Finding 5) is a row the wiki tool
generates for every non-page file and is to be fixed at that source,
separately from this acceptance, as the grade's fourth item says.
Finding 6 is resolved by the conversion above.

**Legs.** Filed unchanged, standard library only, exact integer arithmetic.
`independent_leg.py` is the reviewer's counterexample search by a route
structurally different from `main.py`: for every n up to its bound it
builds the C-, T- and Syr-orbit lists down to the first 1 and checks the
two orbit inclusions, the explicit index map T^j(n) = C^{i_j}(n) term by
term, the step-count arithmetic kT(n) = v2(n) + the sum of v(m) over the
Syr-orbit of odd(n) before 1 and kC(n) = kT(n) + the number of odd T-terms
before 1, the micro-claim v(n) <= kT(n) for odd n with kT(n) >= 1 and its
guard at n = 1, the even-n normalization odd(T(n)) = odd(n) and
odd(n) = T^{v2(n)}(n), and that the Syr-orbit stays in odd Z_{>=1};
valuations use the lowest set bit; a horizon exhaustion is reported as
UNKNOWN and fails the leg. `planted_controls.py` loads the author program
from the path given as its argument and, per control, replaces one or more
of its functions (A, B, C, D) or runs a widened copy of the micro-claim leg
against its `v2` (E, F), reporting whether each leg fails as it should: A
(`syr` under-reduces) and B (`odd_part` off by one) must fail
`check_fusing`; C (the 3n-1 system with all three maps mutated
consistently, honest horizon) must fail `check_agreement`; D (the same
false model with a dishonest horizon that returns True on exhaustion)
passes `check_agreement`, showing that the UNKNOWN verdict is the leg's
only teeth; E (the micro-claim range widened to i <= v) and F (the same
with n = 1 excluded) must fail. `spot_check.py` is the grader's own check
by a symbolic 2-adic route: for every k <= 60
with 3 dividing 2^k - 1, n = (2^k - 1)/3 is odd with v2(3n+1) = k exactly;
for every odd n <= 2*10^6, (3n+1)/2^k != 1 for 1 <= k < v(n); for odd
n >= 3 up to 2*10^6, C(n) != 1 and C(C(n)) = T(n), and for even n,
C(n) = T(n); the minimal-C-count descent kC(T(n)) = kC(n) - 2 for odd
n <= 200000; and the typing of T on Z_{>=1} and of Syr on odd Z_{>=1}.
From the repository root:

```sh
python3 collatz/theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0/independent_leg.py 1000000
PYTHONDONTWRITEBYTECODE=1 python3 collatz/theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0/planted_controls.py collatz/theory/spine_potential/L25_reaching_one_equivalence/evidence/main.py
python3 collatz/theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review_01e88d5a0/spot_check.py
```

`independent_leg.py` prints `independent leg: PASS for n <= 1000000` and
exits 0 (a failed check prints `FAIL:` lines, an exhausted horizon an
`UNKNOWN` count, and the leg exits 1); `independent_leg_1e6.log` is the
reviewer's recorded output with the shell's timing line appended.
`planted_controls.py` prints one `PASS` or `FAIL` line per control with its
expectation and message and exits 0 whenever it runs to completion; its
verdict is the printed table, which must read PASS for the baseline and for
D and FAIL for A, B, C, E and F, as `planted_controls.log` records; it
imports the author program as a module, so bytecode writing is disabled on
the line above to leave `evidence/` clean. `spot_check.py` prints
`grader spot-check: PASS (bound 2000000; descent check to 200000, UNKNOWN=0)`
and exits 0 iff every check passes. At this filing all three ran from the
repository root with Python 3.13 and exited 0: the independent leg in about
forty seconds, the planted controls in about eight seconds with a table
identical to the filed log, the spot-check in about three seconds; and the
author evidence ran from `evidence/` as `python3 main.py` and
`python3 main.py --quick`, printing its three `OK` lines and
`L25 evidence: PASS` with BOUND 200000 and 20000, exit 0, in about four
seconds and under half a second.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence at `01e88d5a0` under the
full contract, on a read set that excluded the card body, L24's card and
proof, research pages, every review and grade and `evidence/verify/`:
restatement, the checklist with every canonical mode and named pattern
carrying a verdict, three re-derived weakest steps, the strongest attack,
the dependency reading under both standings. It does not review L24's
proof: the reviewer made a one-line sanity reading of its statement and
nothing more, and L24's tier rests on its own record. It is not a
whole-statement fidelity audit of `Collatz.L25.claim`; the grade confirmed
the declaration and its four named parts in `lean/Manifest.json` at
`01e88d5a0` and did not rerun the axiom audit, which a tier-1 grade does not
need, so tier 2 remains open on the card. The evidence-contract section of
`wiki/anatomy.md` was outside the commissioned read set; coverage was
judged from the verification page's text. The computations cover
n <= 10^6 (reviewer), 2*10^6 (grader) and 2*10^5 (author); the claim's
coverage of all n >= 1 rests on the proof.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report, the
extraction folder is named neutrally (a frozen extraction in scratch
outside the repository, not filed) in place of a scratch path, the review
worktree is named neutrally (a read-only worktree of that revision) in
place of a path outside the repository, the reviewer's code location names
this folder in place of the scratch folder it named at review time (the
Limitations sentence calling the code scratch describes that time and now
names this folder), the author rerun line carries the placeholder
`<repository root>` in place of the review worktree on `PYTHONPATH`, the
`__pycache__` sentence names the extraction's `evidence/` without the
scratch folder's name, and Finding 2 names `independent_leg.py` beside this
report in place of its scratch name. Inside the grade, the report is cited
by this folder in place of its scratch path, the same `PYTHONPATH`
placeholder is used, and the two reviewer legs and the grader's spot-check
are named by their filed names without their scratch-folder prefixes. No
mathematical sentence, count, finding, verdict or date changed. The three
Python legs and the two logs are filed as written: `independent_leg.py` and
`spot_check.py` name no path, and `planted_controls.py` takes the author
program's path as its argument. Reviewer and grader are identified by role
and model only.
