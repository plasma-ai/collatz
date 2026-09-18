---
name: theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0
desc: |
  Independent refutation-charge whole-claim review of L24 at subject
  revision 01e88d5a0 from a frozen extraction: the reviewer's report
  (verdict refutation-failed; four findings, none load-bearing) with a
  structurally distinct independent search leg and six planted controls
  filed as diffs, and the separate grader's grade (PASS; tier 1 asserted,
  tier 2 declined for want of a fidelity audit of Collatz.L24.claim); both
  by fresh-context sessions named by role and model; the record L24's
  tier 1 cites.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0

[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/_index|..]]

[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/grade|grade]]: Grade of the L24 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence
checks with the immateriality ruling on the pyproject.toml grep, hand
re-derivation of both load-bearing steps, reruns of the author
evidence, the independent leg and the planted controls, spot-checks of
the reviewer's coverage and harness arguments; grade PASS; tier 1
asserted, tier 2 declined for want of a fidelity audit of
Collatz.L24.claim.

[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/independent_search.py|independent_search.py]]: ...

[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/planted/_index|planted/]]: The six planted controls of the L24 review (report attack 11), each a
one- or two-line edit of the frozen evidence/main.py at 01e88d5a0 filed
as a unified diff: a vacuous conclusion test, the asymmetry filter
removed, the sign of (b) flipped at the endpoint site only and at both
sites, the conclusion step cap shortened, and the descent requirement
removed; five fail the legs the report names and exit 1, and the
both-sites ascent flip passes all 11 checks, the witness for Finding 1.

[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0/report|report]]: Refutation-charge whole-claim review of L24 at 01e88d5a0 by a
fresh-context session (Claude Fable 5.1): every proof step re-derived
with an independent well-founded-induction proof, twelve attacks
including hand counterexample searches, a soundness and coverage audit
of the author's finite-model search, a structurally distinct
independent search leg and six planted controls; four findings, none
load-bearing; verdict refutation-failed.

***

**Subject.** L24 at revision `01e88d5a0`
(`01e88d5a0095d98557da460abc3b43cf79eda510`), read from a frozen extraction
of these paths, so that the card body was not read: the `statement:` field
of `collatz/theory/spine_potential/L24_windowed_descent_schema/_index.md`
(status proved, tier 0, `depends_on: []`; the card has no Conventions or
Scope paragraph, the statement field carrying its own `[map: abstract]`
convention), `_proof.md`, `evidence/_index.md` and `evidence/main.py`
(249 lines; run in both modes), and the L24 row of `collatz/standing.md` at
that revision; `wiki/verification.md` in full and the Tiers section of
`wiki/anatomy.md`; and, under `tools/`, the package and harness modules the
evidence imports (`tools/__init__.py`, `tools/core/__init__.py`,
`tools/cli/__init__.py`, `tools/core/harness.py`, and the imported parts of
`tools/core/maps.py` and `tools/core/orbits.py`) with a grep of the
third-party import lines of `tools/cli/*.py`. No premise folder existed,
`depends_on` being empty. The grader read the same subject from a read-only
worktree of that revision, the card body included, diffed the extraction
against it (`_proof.md`, `evidence/_index.md` and `evidence/main.py`
byte-identical; `statement.md` the card's `statement:` field exactly;
`standing_rows.md` the L24 row), and grepped `tools/` for `L24` (one
unrelated path string, in a module the reviewer did not read). The
extraction is not retained, the subject being `git show 01e88d5a0:<path>`.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) returned **refutation-failed**: "The statement is true as
filed and the supplied proof is complete: the minimal-counterexample
argument over the well-founded order is valid, uses no more than the stated
hypotheses (and strictly less: no transitivity, no totality, no bound on m,
no finiteness or injectivity of F), handles n = t by k = 0, evaluates Phi
only where (b) guarantees it is defined, and survives the hand and machine
counterexample searches above." Twelve attacks: every proof step re-derived,
with an independent direct proof by well-founded induction on Phi;
definedness of Phi in (b); minimality against leastness in a partial order,
with transitivity shown unused; the case n = t; the absence of any bound on
m or nonemptiness assumption; hidden assumptions on F (injectivity,
finiteness, F(t) = t) shown unused; hand counterexample constructions
(two-cycles with m = 1 and m = 2, longer cycles and mixed windows, the
infinite chain S = N u {t} with F(n) = n + 1, orders with incomparable
elements), each blocked by well-foundedness; a function-by-function
soundness audit of the author's finite-model search; a coverage argument
showing the author's N <= 4, w = 3, M <= 3 search complete up to relabeling
for every abstract system with |S| <= 4; an independent finite-model leg on
a structurally different route (reverse breadth-first reachability from t,
an existential window length per state, posets as deduplicated transitive
closures of Kahn-tested acyclic relations, the target enumerated over all of
S) at ranges beyond the author's (all 219 posets on 4 points at N = 4;
N = 5 with M <= 4 and two targets), 0 counterexamples in every leg; six
planted controls on a copy of the author's harness (P1 vacuous conclusion,
P2 asymmetry filter removed, P3 ascent at the endpoint site only, P3b ascent
at both sites, P4 step cap shortened, P5 descent requirement removed), five
caught with exit 1 and P3b passing all 11 checks; and the four proof-page
Remarks attacked as auditable sentences. Four findings, none load-bearing:
the finite-model legs cannot distinguish the claim from its false
ascent-mutation, since every strict partial order on a finite carrier is
well-founded in both directions, a coverage limit the evidence docstring
never claims to exceed (Finding 1, low); the "potential drops" half of the
converse-witness leg is tautological once every start has a finite hitting
time (Finding 2, low); `_proof.md` Remark 4 requires F^i(n) != t for
1 <= i <= j where F^j(n) != t suffices, a correct but not weakest weakening
(Finding 3, informational); `main.py` reaches four pure-Python helpers
through `tools/__init__.py`, which imports the CLI, so the interpreter needs
`typer` and `plasma-wiki` (Finding 4, informational, a packaging
observation). Part (e): `depends_on: []`, and the frozen statement, proof,
evidence index and evidence program name no claim other than L24, so no row
is consumed and (e) is satisfied vacuously. The grader (separately spawned
fresh-context session, Claude Fable 5.1, distinct from author and reviewer;
`grade.md`) found every contract part present, diffed the extraction against
the worktree, re-derived both load-bearing steps by hand, reran the author
evidence in both modes (7 and 11 checks, exit 0), the independent leg
(`INDEPENDENT LEG: ALL PASS`, exit 0, the counts 19 / 25 / 219 confirmed as
the known numbers of labeled posets on 3 and 4 points and of labeled acyclic
relations on 3 points) and the planted controls P3b, P5 and P1 with the
report's numbers, spot-checked the reviewer's coverage and harness-soundness
arguments and the reasoning of Findings 1 and 2, and recorded **PASS**. Tier
asserted: 1; the grade is the tier-1 acceptance under
`wiki/verification.md` (a PASS grade on a refutation-charge whole-claim
review whose verdict is refutation-failed). Tier 2 declined: the review did
not audit the fidelity of the Lean declaration `Collatz.L24.claim` to the
statement of record (the reviewer read no Lean file, by design of the
assignment), so the kernel proof still lacks its independent
whole-statement fidelity audit.

**Independence.** The reviewer read the extraction, the two law pages and
the shared tooling named above and nothing else: not the card body, any
other card, any research page, any `evidence/verify/` folder (this card had
none), any review or grade, or any Lean file; no tree search, no messages
received or sent, no delegation, no subagents; the frozen subject stayed
unchanged (the commit resolves and its paths are what was read). One read
outside the strict read set occurred and is disclosed in the report: a
`grep` of `pyproject.toml` for the dependency names `plasma-wiki` and
`typer`, made to choose an interpreter. The grader ruled the exposure
**immaterial** by the content test: the grep exposed two dependency names
that are also visible from the `tools/cli/*.py` import lines the reviewer
was allowed to read and from the import error any interpreter without them
raises; nothing in the report could only have come from `pyproject.toml`,
no attack direction and no part of the refutation charge followed from it,
and Finding 4 derives from the import chain, not from the grep. The grader
also applied the content test to the excluded card body: the report does
not mention L25, the Significance paragraph, the earlier unrecorded review
the Standing paragraph described at `01e88d5a0`, or the Lean file layout
that paragraph named; every fact the report uses about well-foundedness,
the converse and the Lean declaration name is in `_proof.md` Remarks 1-3 or
in the standing row. Neither reviewer nor grader wrote anything under the
worktree or the main checkout.

**Dependency rows.** At `01e88d5a0` (the reviewer's and the grader's
reading) `collatz/standing.md` read L24 proved, tier 0, lean
`Collatz.L24.claim`, no stale mark. The proof consumes no claim: the
statement field, `_proof.md`, `evidence/_index.md` and `evidence/main.py`
name no claim ID other than L24, `depends_on` is empty, and the proof
consumes only the definition of a well-founded relation. Part (e) is
satisfied vacuously, and no premise's later standing can make this
acceptance stale under the standing rules. This filing sets L24's row to
tier 1 on this record; the ledger regenerated at this landing reads the row
so.

**Standing and ordering.** The grade's acceptance is in force from this
landing: L24 stands at tier 1 citing `grade.md` and `report.md` and asserts
no tier of its own; the acceptance is recorded here at filing by the
integrator, distinct from the author, the reviewer and the grader, and the
author records nothing. L24 is promoted first in the order L24, L25:
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] consumes
this claim for its certificate-transfer corollary, its grade is written
conditional on L24 standing at tier at least 1 with no stale mark when L25
is integrated, its record is filed after this one in the same landing, and
its card records the second place. The grade's Standing condition is met on
the card: its Standing paragraph cites the frozen subject, this report, the
independent leg and this grade, replaces the sentence about the unrecorded
earlier review, states the `pyproject.toml` exposure and the ruling, and its
verifier-quotation sentence was checked against the report's verdict
(refutation-failed) and this grade (PASS; tier 1 asserted; tier 2 declined).

**Reviewed bytes.** The `statement:` field, `_proof.md`, `evidence/_index.md`
and `evidence/main.py` are the reviewed bytes; `git diff 01e88d5a0 --` over
the card folder shows only this card's `tier:` line, `updated:` stamp and
body (the Standing paragraph and the Roadmap), the `verify/` row and
`updated:` stamp in `evidence/_index.md`, and the added `evidence/verify/`
pages and this folder. No mathematical text changed, and the statement
field, `_proof.md` and `evidence/main.py` are byte-identical to `01e88d5a0`.
The grade's non-blocking Findings 2 and 3 (the converse-witness leg's
docstring and Remark 4's side condition) are not reconciled here; each is an
edit to a reviewed byte and, when made, is disclosed on the card's standing
line.

**Legs.** `independent_search.py` is the reviewer's independent finite-model
leg (standard library only; no file read or written): the counts of labeled
posets on 3 and 4 points (19, 219) and of labeled acyclic relations on 3
points (25); the L24 search at N in {2, 3, 4} over every target and the 19
posets with M <= 4, at N = 4 over the 219 posets with M <= 3, and at N = 5
with targets 0 and 4 over the 19 posets with M <= 4; the Remark 1 variant
over acyclic relations at N in {3, 4} with M <= 4; the two sanity mutations
(non-strict descent at N = 3, 2610 bad; a cyclic W at N = 4, 48 bad); and an
informational ascent run showing 0 bad at N = 4, the direction blindness of
Finding 1. Each check prints one `[ok]` line and the run ends
`INDEPENDENT LEG: ALL PASS`, exit 0 (a failed check prints `[FAIL]` and the
run exits 1). The six planted controls are filed under `planted/` as unified
diffs against the frozen `evidence/main.py`; `planted/_index.md` gives the
reconstruction line and the outcome of each. The reviewer retained no
transcripts; the counts are in the report and the grade. From the repository
root:

```sh
W=collatz/theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review_01e88d5a0
python3 $W/independent_search.py
uv run --no-sync python collatz/theory/spine_potential/L24_windowed_descent_schema/evidence/main.py --quick
uv run --no-sync python collatz/theory/spine_potential/L24_windowed_descent_schema/evidence/main.py
```

At this filing `independent_search.py` ran from this path with Python 3.12
and exited 0 with the report's counts (19, 25, 219; 0 bad in every L24 leg;
2610 and 48 in the sanity mutations; 0 bad in the ascent run) in about 6 s;
the author evidence ran from the repository root in both modes and ended
`ALL CHECKS PASS (7 checks)` and `ALL CHECKS PASS (11 checks)`, exit 0, the
full run in about 3 s; each planted control was reconstructed from its diff,
compared byte for byte with the reviewer's copy, and run in the mode the
report names with the report's outcome (P1, P2, P3, P4 and P5 exit 1 with
the report's failing legs and counts; P3b `ALL CHECKS PASS (11 checks)`,
exit 0).

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence at `01e88d5a0` under the
full contract: restatement, a checklist with every mode and pattern given a
verdict, three re-derived weakest steps with an independent direct proof,
the strongest attack (on the mathematics, the search for a system with
descent at every window endpoint and an orbit missing t; on the evidence,
P3b), the dependency reading, and twelve attacks with a runnable independent
leg. The grade's PASS is the tier-1 acceptance of the whole statement. The
warrant is the mathematical re-derivation of the proof, an abstract theorem;
the finite-model searches, the author's and the reviewer's, are base-case
coverage and cannot certify the infinite case, as Finding 1 makes concrete.
The record does not audit the Lean declaration `Collatz.L24.claim`, which
was outside the reviewer's read set; tier 2 stays blocked until an
independent whole-statement fidelity audit of it is reviewed, graded and
filed with the non-author clean-checkout Lean gate. The card's Standing
description of an earlier unrecorded review, its Significance paragraph and
its citation of L25 were outside the reviewer's read set (the grader read
the card body).

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the texts, only
paths outside the repository change: the report's Subject block names the
review worktree and the frozen extraction neutrally instead of by path, its
code-location item names `independent_search.py` beside the report and
`planted/` in place of the reviewer's scratch code folder, its author-rerun
paragraph names the pyenv-managed interpreter and the review worktree's
`tools/__init__.py` in place of their paths, attack 10 and Finding 1 name
the filed leg and the filed P3b diff in place of the scratch `work/` names,
and its last limitation and its Independence section's closing bullet say
"a scratch folder outside the repository", "the review worktree" and "the
main checkout" in place of those paths; the grade's subject line, its
report-graded and reviewer-code items, the contract table's code-location
row, the reruns heading and the interpreter paragraph change the same way,
and its second filing condition still names the scratch layout it
instructed the integrator to copy from, met as this page describes. No
mathematical sentence, count, finding, verdict or condition changed. The
planted controls are filed as unified diffs of the reviewer's copies against
the frozen evidence rather than as full copies of the harness; the report
and the grade describe them as the reviewer ran them, as copies.
`independent_search.py` contained no machine-local path and is filed
unchanged. Reviewer and grader are identified by role and model only.
