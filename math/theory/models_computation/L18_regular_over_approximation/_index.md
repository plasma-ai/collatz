---
name: theory/models_computation/L18_regular_over_approximation
desc: |
  L18 (regular over-approximation): R = a*(bc)* U (bc)*a* U c(bc)*a*
  contains every encoding a^n and is closed under the tag step of
  De Mol's system D, so every configuration reachable from an
  encoding lies in R. The induced parameter dynamics is an explicit
  three-shape counter system, and termination of D on all of R is
  equivalent to termination on the encodings alone -- exactly the
  conjecture. Proved; map: tag system D, T via the L18 delta clause.
tags: []
sources: []
id: L18
statement: |
  Conventions as in L17: D is the 2-tag system over {a, b, c} with
  P(a) = bc, P(b) = a, P(c) = aaa, halting on words of length < 2,
  one step deleting the first two symbols and appending the head
  symbol's production; n >= 1 is encoded as a^n; T is the shortcut
  map. Let R be the regular language a*(bc)* U (bc)*a* U c(bc)*a*.
  Claims: (alpha) a^n is in R for every n >= 0. (beta) R is closed
  under the tag step of D: if w is in R and |w| >= 2 then step(w) is
  in R; consequently every configuration reachable from any a^n lies
  in R. (gamma) Parse R by the shapes S1(i, j) = a^i (bc)^j,
  S2(j, i) = (bc)^j a^i, S3(j, i) = c (bc)^j a^i, with pure words
  canonicalized as S1(i, 0) = a^i and S2(j, 0) = (bc)^j; the tag
  step acts on canonical parameters by: S1(i, j) with i >= 2 goes to
  S1(i-2, j+1); S1(1, j) with j >= 1 goes to S3(j, 0); S1(1, 0) =
  "a" is halted; S2(j, i) with j >= 1 goes to S2(j-1, i+1); S3(j, i)
  with j >= 1 goes to S3(j-1, i+3); S3(0, i) with i >= 1 goes to
  S1(i+2, 0); S3(0, 0) = "c" is halted; the empty word is halted.
  The halted words of R are exactly the empty word, "a", and "c";
  "b" is not in R. (delta) The run of D from ANY word of R either
  halts or reaches a pure-a word a^k (k >= 1) within finitely many
  steps, in an exactly predictable number of steps from the
  canonical parameters; hence D terminates on all of R iff D
  terminates on all encodings a^n iff (by L17) every T-orbit reaches
  1. [map: tag system D; the shortcut map T enters through the L17
  bridge in clause (delta)]
status: proved
tier: 0
lean: Collatz.L18.claim
depends_on:
  - L17
created: 2026-07-23T16:41:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L18_regular_over_approximation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L18_regular_over_approximation/_proof|_proof]]: Proof of L18 (regular over-approximation): the five-case closure
analysis giving (beta) and the (gamma) table together, the
reachability induction, and the exact phase analysis of (delta)
reducing termination on R to termination on the encodings.

[[theory/models_computation/L18_regular_over_approximation/evidence/_index|evidence/]]: Machine evidence for L18: three-way membership triangulation on an
exhaustive corpus, encoding containment, table-vs-stepper equality
with a coverage guard and closure on every bounded R-word, exact
predicted descent counts for (delta), full-run containment from
encodings, and mutation falsifiability (broken productions, a
corrupted table row, a truncated language).

***

**Significance.** This is the reachability invariant of the area: the
full configuration space of D is wild (it contains immortal cycles,
[[theory/models_computation/L19_immortal_tag_configurations/_index|L19]]),
but everything reachable from an encoding lives inside a
three-shape regular language whose step dynamics is an explicit
counter system on two parameters. Clause (delta) is the load-bearing
part: termination relativized to R is not an easier surrogate -- it
is exactly the conjecture. Together with L19's corollary (global
termination certificates for D do not exist) this pins the shape of
any certificate program: a certificate need only cover R, a
certificate CAN only cover something like R, and a certificate on R
is precisely a well-founded measure on the (gamma) table. Downstream
impossibility results
([[theory/models_computation/L41_trajectory_forcing_kill/_index|L41]],
[[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51]])
quantify over measures on
step-closed supersets of the encodings; R is the canonical such
superset, and the (gamma) parameter table is the concrete system
their constraint harnesses are built on.

**Row partition note.** The (gamma) table above lists five stepping
rows and two halted rows. Downstream macro-step certificate families
partition the same transition relation into seven labels by
splitting the two re-entry-capable rows (the S2 row and the S3 row
with j >= 1) at their exit cases -- the step relation is identical;
only the partition differs. Consumers quoting per-row facts should
name which partition they use.

**How to verify.** [_proof.md](_proof.md) is the complete argument: a
five-case closure analysis (each case one application of the step
definition), the reachability induction, and the phase analysis of
(delta) with exact step counts. `evidence/main.py` triangulates
R-membership three independent ways (anchored regex, shape parser,
constructive enumeration) on an exhaustive word corpus, verifies
(alpha), verifies (beta)+(gamma) by comparing the parameter table
against the raw string stepper on every R-word up to a length bound
(with a coverage guard: an unhandled canonical case raises), verifies
(delta) by predicting the exact step count to the first pure-a word
or halt from the canonical parameters and simulating, replays full
runs from encodings checking every visited word stays in R, and
proves the harness falsifiable by mutation (perturbed productions, a
corrupted table row, and a truncated language must and do fail).
Measured runtime ~2.0 s (`--quick`), ~6.6 s (full).

**Dependency roles.**
[[theory/models_computation/L17_tag_system_equivalence/_index|L17 supplies
the bridge consumed in clause (delta): its exact step-counted
simulation makes termination of D on the encodings precisely the
statement that every T-orbit reaches 1]].

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the certificate-language lane this claim anchors:
R is the canonical step-closed relativization the area's
termination-certificate program and its impossibility results work
over]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md).
Machine evidence green in both modes. Author-recorded at tier 0. An
independent fresh-context review is described here as having triangulated
membership with its own scanning parser and regex on all 3^L words of length
<= 10, re-run closure and (gamma) on every R-word of length <= 40, and
re-derived the (delta) step-count formulas from scratch, checking them
against raw simulation on all R-words of length <= 24 plus large-parameter
words, with two undeclared strengthenings surfaced (the exhaustive halted-set
clause and the exact step-count form of (delta)), both machine-verified true
and ruled benign; no report, grade or verification record of that review is
retained in this repository, so it warrants no tier, and the claim stands as
author-recorded until a record is filed under `evidence/verify/`. The attack
program run to ground against the claim is recorded at the
[[research/models_computation/regular_over_approximation_l18/doors/refute_the_invariant/_index|refute_the_invariant]]
door. The kernel declaration `Collatz.L18.claim` described below exists and
passes the axiom audit; no independent whole-statement fidelity audit of it
is retained, so it does not raise the tier.

**Kernel surface.** The Lean triple `Collatz.L18.statement` /
`Collatz.L18.claim` (module
`Collatz.ModelsComputation.L18_RegularOverApproximation`) renders the
whole statement as nine named parts (`encodingsInR`, `stepClosure`,
`reachableInR`, `canonicalShapes`, `parameterTable`, `haltedExactly`,
`descentCounts`, `pureAReach`, `terminationEquiv`) and passes the
axiom audit on the standard trio. Rendering conventions, each
licensed by the statement's own text: the machine is L17's rendered
machine imported unchanged — the "Conventions as in L17" sentence is
literal reuse of the same `tagStep` / `run` / `encode` objects, with
T as Core's `collatzT`; R is rendered by its three shapes with the
union as a disjunction and the Kleene stars as existentially
quantified repetition parameters, the pure-word overlaps carried by
the canonicalization part; the table's five stepping rows are exact
`tagStep` identities on the shapes under the card's side conditions
(truncated subtraction exact under those conditions), interleaved
with the three halted rows in the card's order; "an exactly
predictable number of steps from the canonical parameters" is one
run equation per case of the phase analysis with the card's exact
counts; "D terminates on all of R" is halting from every member of
R, and the concluding double iff chains to `ReachesOne collatzT`
through L17's kernel bridge. The fidelity file pins the shape
renderings and canonical overlaps on concrete parameters, replays
every table row and every descent case at its exact count, parses
the run from a^3 as shapes, and replays a full halt from the
non-encoding word S3(1, 1) (32 steps: 2 descent steps to a^6 plus
the seg-sum 30 along the T-orbit of 6).

## Roadmap

- [x] Proved: all four clauses (alpha)-(delta) by the self-contained
  argument on [_proof.md](_proof.md) (five-case closure analysis,
  reachability induction, exact phase analysis of (delta)).
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes left none.
  Tier 2 would further need an independent whole-statement fidelity audit
  of `Collatz.L18.claim` with its own record and grade.
- [x] Machine evidence green in both modes, with mutation
  falsifiability (broken productions, corrupted table row, truncated
  language).
- [x] Refutation program run to ground and walled at
  [[research/models_computation/regular_over_approximation_l18/doors/refute_the_invariant/_index|refute_the_invariant]].
- [x] Kernel surface: `Collatz.L18.statement` / `Collatz.L18.claim`
  render the whole statement (nine named parts: the encodings'
  membership, closure and reachability, the canonicalized shapes,
  the parameter table with its halted rows in the card's order, the
  exact halted set, the five descent counts of the phase analysis,
  the pure-a reach summary, and the termination equivalence chained
  through L17's kernel bridge), passing the axiom audit on the
  standard trio — the (gamma) table the constraint harnesses of L41
  and L51 (bare ids, interpretive context) are built on is a kernel
  object.

## Research

Approaches and exploratory work concerning L18 are collected in
[[research/models_computation/regular_over_approximation_l18/_index|its research collection]].
