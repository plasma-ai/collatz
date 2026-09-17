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
tier: 0
lean: Collatz.L24.claim
depends_on: []
created: 2026-07-23T11:43:30Z
updated: 2026-09-05T00:54:50Z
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

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), and author-recorded at tier 0. An independent
fresh-context refutation review -- re-derivation of the proof, exhaustive
finite-model searches beyond the evidence ranges including designs of its
own, large randomized model sweeps, and mutation tests of the harness -- is
described here as having failed to refute the claim; no report, grade or
verification record of that review is retained in this repository, so it
warrants no tier. The declaration named in the `lean:` field,
`Collatz.L24.claim`, exists in the Lean corpus (statement in the claim
folder's `Statement.lean` with named part defs, proof by the
minimal-counterexample argument in `Proof.lean`, statement-fidelity pins in
`Fidelity.lean`) and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); it is written to render the whole
statement, but no independent whole-statement fidelity audit of it is
retained, so the kernel proof does not raise the tier. The claim stands as
author-recorded until a review record or a fidelity-audit record and grade
are filed under `evidence/verify/`.

## Roadmap

Closed on the mathematics -- a proof-checked interface equivalent to
convergence, with no certificate-side content of its own to extend; open
only on standing, where no verification record is filed.

- [x] Proved by the self-contained minimal-counterexample argument in
  [_proof.md](_proof.md); the kernel declaration `Collatz.L24.claim`
  passes the axiom audit.
- [ ] Tier 2: needs a record filed under `evidence/verify/` of an
  independent whole-statement fidelity audit of `Collatz.L24.claim`
  against the statement of record -- the subject revision and paths, the
  reviewer's report with its verdict, a separate grader's grade, and the
  clean-checkout Lean gate run by a non-author at promotion. Until then
  the card is author-recorded at tier 0.
- [x] Evidence green: the exhaustive finite-model search, the two
  zero-cost weakenings, mutation falsifiability, and the converse
  non-vacuity witness.
