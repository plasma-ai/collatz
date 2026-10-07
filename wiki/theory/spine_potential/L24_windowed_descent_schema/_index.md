---
name: theory/spine_potential/L24_windowed_descent_schema
desc: |
  L24 (windowed descent schema): windowed/amortized strict decrease
  of a well-founded-valued potential forces every orbit of an
  abstract map to its target. The reduction interface for all
  monovariant certificates. Proved; map: abstract.
tags: []
sources: []
id: L24
statement: |
  Let S be a set, F : S -> S a map, t in S a target, (W, <) a
  well-founded strict partial order, Phi : S \ {t} -> W, and
  m : S \ {t} -> Z_{>=1}. Suppose for every n in S \ {t} at least one
  of: (a) t is among F(n), F^2(n), ..., F^{m(n)}(n); or
  (b) F^{m(n)}(n) != t and Phi(F^{m(n)}(n)) < Phi(n). Then for every
  n in S there is a k >= 0 with F^k(n) = t. [map: abstract]
status: proved
tier: 1
lean: Collatz.L24.claim
depends_on: []
created: 2026-07-23T11:43:30Z
updated: 2026-10-07T20:31:40Z
---

# theory/spine_potential/L24_windowed_descent_schema

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L24_windowed_descent_schema/_proof|_proof]]: Proof of L24 (windowed descent schema) by minimal counterexample
over the well-founded potential order.

[[theory/spine_potential/L24_windowed_descent_schema/evidence/_index|evidence/]]: Machine evidence for L24: exhaustive finite-model search for small
counterexamples to the descent schema and to its two zero-cost
weakenings (acyclic relations, anywhere-in-window descent),
mutation falsifiability of the harness, and a converse non-vacuity
witness.

***

**Significance.** This is the reduction interface for every monovariant
certificate in the area: a certificate supplies the data (W, Phi, m) together
with the per-point verification of (a)/(b), and this claim -- verified once --
converts it into global convergence. Instantiations of interest are
(S, F, t) = (Z_{>=1}, C, 1), (Z_{>=1}, T, 1), and (odd Z_{>=1}, Syr, 1) in the
map conventions of the [[theory/spine_potential/_index|area chapter]]; the bridges
between those instantiations are
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]], which transfers any
T- or Syr-side certificate to the charter conjecture.

**Honesty: the schema is equivalent to convergence, not a step toward it.**
Conversely, if every orbit reaches t, take W = N, Phi(n) = the number of steps
for n to reach t, and m(n) = 1: hypothesis (a) or (b) holds. The claim
therefore carries no information about the Collatz system by itself. Its value
is as a proof-checked interface: it isolates exactly what a certificate must
supply, and it is never citable as evidence that a certificate exists.

**Generality is the point.** m(n) > 1 covers amortized decrease -- windows
over which ascents are netted out; m need not be bounded, only finite at each
point. W beyond the naturals covers lexicographic and transfinite potentials.
These are exactly the two directions in which naive potential arguments fail
on the Collatz ascents. Well-foundedness of (W, <) is all the proof uses
(minimal elements of nonempty subsets); no well-ordering is needed, and the
argument never presupposes that any orbit terminates.

**How to verify.** [_proof.md](_proof.md) is the complete
minimal-counterexample argument, self-contained. `evidence/main.py` runs an
exhaustive finite-model search for small counterexamples to the schema --
and to the two zero-cost weakenings of the _proof.md remarks (bare acyclic
relations, anywhere-in-window descent) -- and proves the harness
falsifiable by mutation (weakened strictness and a
non-well-founded value order must and do produce counterexamples), plus a
converse-witness check that the interface is non-vacuous on the charter map.

**Standing.** Proved at tier 1 by the self-contained argument in
[_proof.md](_proof.md). The whole statement survived an independent
fresh-context refutation-charge review of the statement field,
[_proof.md](_proof.md) and `evidence/main.py` as they stood on 2026-09-18
(reviewer: fresh-context session, Claude Fable 5.1; verdict
**refutation-failed**: the statement is true as filed and the supplied proof
is complete, uses no more than the stated hypotheses, and survives the hand
and machine counterexample searches), graded **PASS** by a separately
spawned fresh-context grader (Claude Fable 5.1), distinct from author and
reviewer, who asserted tier 1; the record is retained under
[[theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, and the dependency reading. The review
re-derived every proof step and gave an independent direct proof by
well-founded induction, attacked the definedness of Phi in (b), minimality
against leastness, the case n = t, and hidden assumptions on F and m, ran
hand counterexample constructions (cycles, mixed windows, infinite chains,
orders with incomparable elements), audited the soundness and coverage of
the finite-model search in `evidence/main.py` (complete up to relabeling for
|S| <= 4), ran an independent finite-model leg on a structurally different
route at ranges beyond the evidence's (retained as `independent_search.py`;
0 counterexamples in every leg), and planted six controls on the harness,
five caught; the grader re-derived both load-bearing steps, reran the
author evidence, the independent leg and the planted controls, and
confirmed the verdict. Four findings, none load-bearing: the finite-model
legs cannot distinguish the claim from its false ascent-mutation, since on
a finite carrier every strict partial order is well-founded in both
directions (the retained P3b control passes all 11 checks), a coverage
limit the evidence docstring never claims to exceed, the proof being the
warrant; the "potential drops" half of the converse-witness leg is
tautological once every start has a finite hitting time; Remark 4 of
[_proof.md](_proof.md) requires every intermediate iterate to differ from t
where only the descent iterate need do so, a correct but not weakest
weakening; and `main.py` needs `typer` and `plasma-wiki` installed through
the `tools` import chain, a packaging observation. The grade's PASS is the
tier-1 acceptance: this card cites the grade (`grade.md`) and the report
(`report.md`) and asserts no tier of its own. One read outside the
reviewer's strict read set is disclosed in the report, a `grep` of
`pyproject.toml` for two dependency names made to choose an interpreter;
the grader ruled it immaterial by the content test (nothing in the report
could only have come from it, and no attack direction followed from it),
and the record's index page states the exposure and the ruling. The
acceptance applies to the statement field, [_proof.md](_proof.md) and
`evidence/main.py` as they stood on 2026-09-18, which are the current
text: since that date this folder has changed only in this card's tier line,
`updated:` stamp and body, the `verify/` row and `updated:` stamp in
`evidence/_index.md` and the added `evidence/verify/` record; the two
non-blocking repairs the grade leaves to the author (the converse-witness
leg's docstring and Remark 4's side condition) are open Roadmap items, each
an edit to a reviewed byte disclosed here when made. `depends_on` is empty
and the proof consumes no claim, so no premise's later standing can make
this acceptance stale. This claim is promoted first in the order L24, L25:
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] consumes
this claim for its certificate-transfer corollary, its acceptance is
conditioned on this claim standing at tier at least 1 with no stale mark, it
is filed after this claim in the same landing, and its card records the second
place. The declaration named in the `lean:` field, `Collatz.L24.claim`, exists
in the Lean corpus (statement in `Statement.lean` of the Lean folder
`lean/Collatz/SpinePotential/L24_WindowedDescentSchema/` with named part defs,
proof by the minimal-counterexample argument in `Proof.lean`, statement-fidelity
pins in `Fidelity.lean`) and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it is
written to render the whole statement, but the review did not audit it (no
Lean file was in the reviewer's read set) and no independent whole-statement
fidelity audit of it is retained, so the grade declined tier 2 and the kernel
proof does not raise the tier until such an audit is reviewed, graded and
filed with the non-author clean-checkout Lean gate.

## Roadmap

Closed on the mathematics -- a proof-checked interface equivalent to
convergence, with no certificate-side content of its own to extend; open
only on tier 2 and on two non-blocking wording repairs.

- [x] Proved by the self-contained minimal-counterexample argument in
  [_proof.md](_proof.md); the kernel declaration `Collatz.L24.claim`
  passes the axiom audit.
- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject revision and paths, the fresh-context reviewer's report with
  its restatement, attacks and verdict refutation-failed, the reviewer's
  independent leg and planted controls, and the grade PASS by a grader
  distinct from author and reviewer, asserting tier 1; first in the order
  L24, L25.
- [ ] Tier 2: needs a record filed under `evidence/verify/` of an
  independent whole-statement fidelity audit of `Collatz.L24.claim`
  against the statement of record -- the subject revision and paths, the
  reviewer's report with its verdict, a separate grader's grade, and the
  clean-checkout Lean gate run by a non-author at promotion. The filed
  review read no Lean file, and its grade declined tier 2 on that ground.
- [ ] The review's non-blocking repairs, each an edit to a reviewed byte to
  be disclosed on the standing line when made: the tautological "potential
  drops" half of the converse-witness leg in `evidence/main.py` and its
  docstring (Finding 2); Remark 4 of [_proof.md](_proof.md) could require
  only F^j(n) != t at the descent iterate (Finding 3). Finding 4 (the
  `tools` import chain needs `typer` and `plasma-wiki`) is a packaging
  observation for the maintainers.
- [x] Evidence green: the exhaustive finite-model search, the two
  zero-cost weakenings, mutation falsifiability, and the converse
  non-vacuity witness.
