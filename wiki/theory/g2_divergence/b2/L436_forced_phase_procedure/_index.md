---
name: theory/g2_divergence/b2/L436_forced_phase_procedure
desc: |
  L436 (forced-phase procedure): a sound decision procedure for Ax4
  compliance of Level-M members -- cycles pin the 3-adic phase,
  backward trees propagate it with no freedom, and a single genuine
  odd edge with v3(2 q(z) - 1) <= 0 refutes Ax4 for every (theta,
  beta) simultaneously -- run to completion on the two j = 2
  mixed-offset instances (1,5) and (1,7): NEITHER admits any Ax4
  phase, by unconditional finite certificates. Proved; map: Level-M
  abstract members.
tags: []
sources: []
id: L436
statement: |
  Let T_b be a Level-M member per L33 with modulus 2^j: X = Z_{>=1},
  s = id, pi(n) = n mod 2, T(n) = n/2 for even n and
  T(n) = (3n + b(n mod 2^j))/2 for odd n, with odd offsets b(r).
  (I, soundness) Suppose (theta, beta) satisfies Ax4 of L433 (theta :
  X -> Z_3, beta a unit of Z_3). Then: (a) if C is a cycle through x
  whose parity word w has length k and a >= 1 ones, then theta(x) =
  beta R_w / (2^k - 3^a) where R_w := R_w(1) in Z is the fold
  coefficient of L433(L1), and the denominator is a nonzero 3-adic
  unit; (b) every point whose forward orbit enters C carries theta =
  beta q with q in Q forced by inverting Ax4's clauses along the
  backward tree -- q(2z) = 2 q(z), and q(y) = (2 q(z) - 1)/3 for a
  genuine odd preimage y of z -- with exactly one forced value per
  point; (c) if some genuine odd tree edge y -> z has 2 q(z) - 1 != 0
  and v3(2 q(z) - 1) <= 0, then no (theta, beta) with unit beta
  satisfies Ax4 for T_b at all (the criterion is independent of
  beta). (II, two decided instances) For j = 2 with offsets
  (b1, b3) = (1, 5), a Level-M member, and (b1, b3) = (1, 7), a map
  of the same form that fails L33's (Nd) (its odd residues 3 and 5
  mod 8 both map to 0 mod 4) and so lies outside Level M, to which
  the argument of (I) applies verbatim since it uses only Ax4's
  clauses and the map's form: NO pair (theta, beta) satisfies Ax4's
  clauses, exotic phases included. Certificates: for (1, 5),
  the cycle {1, 2} forces q(1) = 1 and the chain
  2, 4, 8, 5, 10, 20, 13 forces q = id up to 13; the genuine odd
  edge 7 -> 13 has v3(2 * 13 - 1) = v3(25) = 0. For (1, 7), the
  chain through 32 forces q(19) = 21 and q(38) = 42; the genuine odd
  edge 25 -> 38 has v3(2 * 42 - 1) = v3(83) = 0. [map: Level-M
  abstract members per L33 and the (1, 7) map of their form,
  shortcut normalization; nothing here asserts anything about the
  charter map C]
status: proved
tier: 0
depends_on:
  - L433
  - L33
created: 2026-07-23T22:14:27Z
updated: 2026-10-07T20:42:36Z
---

# theory/g2_divergence/b2/L436_forced_phase_procedure

[[theory/g2_divergence/b2/_index|..]]

[[theory/g2_divergence/b2/L436_forced_phase_procedure/_proof|_proof]]: Proof of L436 (forced-phase procedure): the soundness lemma by
folding Ax4 around cycles and inverting its two clauses along
backward trees, then the two finite certificates -- (1,5) killed at
the edge 7 -> 13 (valuation of 25), (1,7) killed at the edge
25 -> 38 (valuation of 83) -- with every division exact.

[[theory/g2_divergence/b2/L436_forced_phase_procedure/evidence/_index|evidence/]]: Machine evidence for L436: exact re-runs of both refutation
certificates ((1,5) killed at the edge 7 -> 13 via v3(25) = 0,
(1,7) at 25 -> 38 via v3(83) = 0), forced-tree BFS with exact
rational phase propagation reproducing the first contradiction in
BFS order at the certificate edges, and the depth-25 sweep
statistics as documented observations.

***

**Significance.** This claim decides, for two concrete mixed-offset
systems, a question the compliance table of the Tao-grade layer left
open: the canonical phase theta = id fails for mixed offsets (the
additive constant varies with the point), but Ax4 of
[[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]] is an existence
axiom -- some exotic (theta, beta) might still satisfy it. The
forced-phase procedure closes that escape: Ax4's two clauses are exactly
invertible along the backward tree of any cycle, so compliance forces a
unique rational multiple of beta at every tree point, and one bad
valuation refutes every candidate phase simultaneously. Run on two
simple mixed j = 2 offset menus of the shape of the Level-M family of
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]], the
procedure kills both -- including (1, 7), where every offset is a unit
and every offset is 1 mod 3, though that menu fails L33's
nondegeneracy hypothesis (Nd) and so lies outside Level M (see the
standing). Consequence for the layer: single-beta 3-adic structure
(Ax4) is STRICTLY stronger than menu structure (Ax4^M, the relaxation
proved on the compliance claim) -- the member (1, 5) separates them.

**Mechanism (why mixing is fatal).** Write d(n) := q(n) - n on the
forced tree, the deviation from the canonical identity phase. The tree
recursions become d(2z) = 2 d(z) on even edges and
d(y) = (2 d(z) + (b - 1))/3 on odd b-edges. Arithmetic feasibility of an
odd b-edge at z (a genuine preimage exists) requires 3 | 2z - b; phase
feasibility requires 3 | 2 q(z) - 1 = (2z - b) + (2 d(z) + (b - 1)),
i.e. 3 | 2 d(z) + (b - 1). These are congruences in DIFFERENT variables
(z versus d(z)), and nothing couples them once d != 0. On the d = 0
subtree, an odd b-edge is phase-feasible iff b == 1 mod 3 -- an instance
with an offset in the other unit class dies at the first such edge off
the identity subtree ((1, 5), killed at 7 by b3 = 5 == 2 mod 3). With
all offsets == 1 mod 3, the first b != 1 edge creates d != 0, after
which phase feasibility decouples from arithmetic feasibility entirely
((1, 7), killed at 38 with d(38) = 4). This mechanism makes it plausible
that NO mixed-offset system admits an Ax4 phase, but the general
classification is open -- see the door.

**Honesty and scope.** The two NO verdicts are unconditional and rest
only on the finite certificates in the statement, reproduced by exact
machine arithmetic; the evidence's depth-25 sweeps of the full forced
trees (99 contradiction edges among 1815 nodes for (1, 5); 742 among
3603 for (1, 7)) are bounded observations, not part of the theorem. The
soundness lemma consumes nothing beyond Ax4's clauses and the fold
algebra of [[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]]; no
statistical axiom enters. No claim is made for any
other instance. A forced numerator 2 q(z) - 1 = 0 is LEGAL (theta = 0
lies in Z_3), which is why the refutation criterion carries the
nonzero guard.

**How to verify.** [_proof.md](_proof.md) proves the soundness lemma and
both certificates, self-contained. `evidence/main.py` re-runs the
certificate arithmetic exactly, rebuilds the forced trees by BFS with
exact rational propagation, confirms both refutation edges (first
contradiction in BFS order at y = 7 resp. y = 25), and reports the
sweep statistics.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L436 as the decision procedure of its Tao-grade layer: phase-axiom
admissibility settled by finite certificate]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The residual
classification question lives as the open door
[GAP-J2a'] (see doors/), stated exactly: conjecturally no mixed
instance complies, and the missing pieces are named. Author-recorded
(tier 0): no report, grade or verification record of an independent
review of this claim is retained in this repository, so no tier is
warranted; the consumed premise L433 is author-recorded as well, and
L33 reads tier 1 on the refutation review filed under its
`evidence/verify/`. Both `evidence/main.py` (author-recorded evidence)
and the retained reviewer harness below (a reviewer leg) re-run the two
exact finite certificates; neither is an independent record.
Described scrutiny, none of it with a retained record (date,
scope, verdict, grade): an independent fresh-context refutation
review checked the filed statement against the declared provenance
clause by clause (the soundness lemma with its unit denominator and
the nonzero guard for the legal q = 0 case, both certificates
verbatim, sweep statistics correctly fenced as observations),
re-derived both certificates end to end by hand (the cycle word
forcing q(1) = 1, the even chains, the genuine edges, kill valuations
0 in both cases so theta lands outside Z_3 for EVERY unit beta) with
the acyclicity of the L435 -> L436 edge confirmed, ran both evidence
modes green with the BFS reproducing first contradictions in BFS
order and all three mutation probes convicting fast, and mounted an
original attack (independent BFS re-decision of both instances with
exact fractions and no code reuse; POSITIVE CONTROLS the filed
evidence lacks -- three compliant constant-menu systems including the
(7,7) case with fractional forced phases, all contradiction-free to
depth 18, where a false kill would have refuted the soundness lemma;
and an extra mixed instance (1,11) killed exactly as the deviation
mechanism predicts) that failed to refute the claim. That review
also reported both certificates standing, the linkage L435's standing
prose records for its verdict (d); with no record retained, L435(d)
rests on this card's author-recorded certificates. The one precision
finding (no positive control in the filed evidence) is supplied by
the review's harness, retained verbatim under
[[theory/g2_divergence/b2/L436_forced_phase_procedure/evidence/verify/_index|evidence/verify/]]
as a reviewer leg without a report or grade; it confers no tier.
On 2026-10-07 the statement's Part II was corrected from treating
(b1, b3) = (1, 7) as a Level-M member to stating it as a map of the
same form outside Level M, refuted on Ax4's clauses by the argument of
Part I, which uses only those clauses and the map's form (source: L33's
(Nd) clause, which at j = 2 needs b1 == b3 mod 4; for (1, 7) the odd
residues 3 and 5 mod 8 both map to 0 mod 4); (1, 5) satisfies (Nd).

## Roadmap

The delivered procedure, both finite certificates, and the described
scrutiny are folded into the standing prose. The record still owed,
then the door:

- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the
  subject date and paths, an independent fresh-context reviewer's
  report with its restatement, attacks and verdict, and a grade by a
  grader distinct from author and reviewer; the review this card
  recounts as history left only its harness there, a leg, not a
  report.
- [ ] Classify which mixed-offset Level-M systems admit any Ax4 phase
  ([GAP-J2a']; conjecturally none) --
  [[research/g2_divergence/b2/forced_phase_procedure_l436/doors/mixed_offset_classification/_index|mixed_offset_classification]].

**Next:**

1. Work the door's three named pieces in order: the infinite-tree
   escape argument first (turn the plentiful-candidate-edges
   observation into a theorem), then non-anchor cycles, then
   cycle-free components.

## Research

Approaches and exploratory work concerning L436 are collected in
[[research/g2_divergence/b2/forced_phase_procedure_l436/_index|its research collection]].
