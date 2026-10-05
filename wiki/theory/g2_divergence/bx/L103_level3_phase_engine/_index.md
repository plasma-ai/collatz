---
name: theory/g2_divergence/bx/L103_level3_phase_engine
desc: |
  L103 (level-3 phase-average engine and its ceiling): floor -- any
  class-A member with BX(eps, 3) gives every non-periodic unit-label
  root the ancestry floor c0_3 (x/s~)^gamma_3, gamma_3 =
  log2(1307498/10^6) > 0.3867, integer certificate both gauges;
  ceiling -- ANY feasible one-step transfer pair has rho <=
  1307500/10^6 < 2^(27/64), so the one-step Lemma-S-normalized format
  cannot certify the 27/64 grade: an engine-format gap, not a missing
  axiom. Proved; map: abstract class-A, shortcut form.
tags: []
sources: []
id: L103
statement: |
  Let S = (X, T, s, pi) be a class-A member (per L32) with branch
  constant C1 satisfying the backward package BX(eps, 3) (per L96,
  either eps); write s~ := s + 2 C1 and Anc(u) := {z : T^m(z) = u,
  some m >= 0}. (Floor.) For every non-periodic point u0 with unit
  level-3 label (lambda_1(u0) != 0 in Z/3) and every real
  x >= s~(u0): #{z in Anc(u0) : s(z) <= x} >= c0_3 (x/s~(u0))^gamma_3,
  with gamma_3 = log2(1307498/10^6) > 0.3867 (integer certificate
  1307498^10000 > 2^3867 * 10^60000) and c0_3 = 3978104/13074980 in
  (3/10, 31/100) -- by an 18-class integer transfer certificate mod
  27, adversarially sound at the O-child's level-3 lift (BX pins only
  the mod-9 class), both gauges via the negation pullback verified
  directly. (Ceiling.) ANY pair (u > 0, rho > 0) feasible for the
  one-step transfer inequality (T3) at either eps has
  rho <= 1307500/10^6, so the one-step Lemma-S-normalized engine
  format certifies no exponent above log2(1307500/10^6) < 0.3869; and
  2^(27/64) exceeds the ceiling (1307500^64 < 2^27 * 10^384 in
  integers), so that format cannot certify the 27/64 grade at level 3.
  The gap is an ENGINE-FORMAT gap, not a missing axiom: Ax2 already
  yields s(O(x)) <= (2/3)(s(x) + C1); this engine consumes Ax2 only
  through the 2-Lipschitz normalization s~(child) <= 2 s~(parent).
  Certified value brackets: rho*_2 < 1249866/10^6 < rho*_3 in
  [1307498, 1307500]/10^6. KL-Count corollary at the converted
  constant: genuine T, T_minus, and S_W carry native
  KL-Count(gamma_3, c'_3) at every unit root with
  c'_3 = c0_3/rho_cert^4 > 1/10 (grade-transfer pipeline per L100;
  exact via 16^gamma_3 = rho_cert^4), S_W jointly with bad-set lower
  density >= 1/5; KL-Count at the unconverted constant is NOT
  claimed. [map: abstract class-A members in shortcut normalization;
  genuine T, T_minus, S_W as model members; nothing here asserts
  anything about the charter map C]
status: proved
tier: 0
depends_on: [L96, L97, L100]
created: 2026-07-23T21:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/bx/L103_level3_phase_engine

[[theory/g2_divergence/bx/_index|..]]

[[theory/g2_divergence/bx/L103_level3_phase_engine/_proof|_proof]]: Proof of L103 (level-3 engine and ceiling): the mod-27 transfer
system derived from the BX algebra, the pinned 18-class integer
certificate both gauges, the max-ratio ceiling argument with the
pinned positive witness, the 27/64 placement, and the KL-Count
conversion.

[[theory/g2_divergence/bx/L103_level3_phase_engine/evidence/_index|evidence/]]: Machine evidence for L103: the level-3 system derived from
scratch both gauges with the level-2 projection cross-check, the
36 floor inequalities and 18 ceiling inequalities in integers, a
corrupted-certificate negative control, the 27/64 placement both
sides, the gamma brackets as power comparisons, the ladder rise
over L95's upper bracket, and the c0_3 and converted-constant
arithmetic.

***

**Significance.** The level-3 rung of the phase-average engine ladder,
and the first rung that comes with a matched impossibility: the same
page certifies what the format yields (gamma_3 > 0.3867, up from
[[theory/g2_divergence/bx/L95_level2_phase_engine/_index|L95]]'s 0.32 at
level 2) and what it cannot yield (nothing at or above 0.3869 -- in
particular not 27/64, the windowed-system grade recorded at
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]]). The
mechanism of the rise is exact: at level 2
the adversarial refinement ranges over half the unit classes, at level 3
over a sixth -- the adversary weakens one 3-adic level per rung. The
matched floor/ceiling pair turns the "can the class engine reach 27/64?"
question into a sharp format question, answered positively by the
windowed engine
[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]] on the
same hypotheses.

**The engine-format gap, stated honestly.** An earlier reading of the
ceiling -- that the 0.3869-vs-27/64 gap witnesses a missing AXIOM -- is
false and was withdrawn during the original audit history; this page
carries the corrected interpretation. The class axioms DO see the
odd-step contraction: Ax2 alone gives s(O(x)) <= (2/3)(s(x) + C1)
(Lemma S of [[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]],
the package claim), and the difference system (D2)
of the package already carries it in KL shape. What THIS engine consumes
is only the coarse 2-Lipschitz normalization s~(child) <= 2 s~(parent).
The ceiling therefore bounds the ONE-STEP LEMMA-S-NORMALIZED FORMAT, not
what the axioms could support -- and
[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]] proves the
axioms support strictly more.

**Consistency with transport.** Class members can CARRY a 27/64 floor
imported by conjugacy (the transport lemma,
[[theory/g2_divergence/kl/L102_kl_profile_transport/_index|L102]])
while no in-class one-step engine can CERTIFY it: satisfaction
transports freely, certification does not. The two results sharpen the
same wall statement from opposite sides.

**Honesty: what the bracket claims.** Only the pinned two-sided bracket
rho*_3 in [1307498, 1307500]/10^6 is claimed. The search that produced
the pinned certificate used floating point; nothing here relies on it --
every load-bearing inequality is re-verified exactly from the pinned
integers, and the harness re-derives the transfer system itself from the
BX algebra. The eps = -1 case is verified directly against the
(-1)-system tables, not through the gauge isomorphism.

**How to verify.** [_proof.md](_proof.md) is the complete argument with
the pinned certificate vectors in-page: the level-3 transfer system from
the package axioms, the floor by the generation-population recursion
(the level-2 proof shape with the mod-27 tables), the ceiling by the
max-ratio argument against a pinned positive witness, the placement and
bracket certificates, and the KL-Count conversion. `evidence/main.py`
re-derives the system from scratch in both gauges, checks the level-2
projection against L95's tables, verifies all 36 floor inequalities and
the 18 ceiling inequalities in integers, runs a corrupted-certificate
negative control, and certifies the placement (1307500^64 < 2^27 *
10^384), the gamma brackets (10000th-power integer comparisons), the
ladder rise over L95's upper bracket, and the converted constant
c'_3 > 1/10.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L103 as the level-3 rung of its backward-explosion engine ladder: the
matched floor/ceiling pair that poses the windowed-format question
L130 answers]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The statement is
the registry-pinned form, unchanged (both halves -- floor AND ceiling --
are the claim; neither is detachable). The one recorded attack shape
against the ceiling's sharpness -- exhibit a member saturating Lemma S's
2-Lipschitz bound at odd steps -- is walled: the saturation is
Ax2-infeasible (see the door). Author-recorded (tier 0): the
retained evidence is the proof, the primary harness, and the
reviewer's harness under
[[theory/g2_divergence/bx/L103_level3_phase_engine/evidence/verify/_index|evidence/verify/]]
-- a leg, not a report. This card describes a fresh-context
refutation review -- the filed statement matched to the row of record
with every constant and certificate an exact restatement, the mod-27
system re-derived by hand (the 18-cycle, all nine O-enabled classes,
the live set with its children, the lift-set partition, the negation
intertwining including child-class negation consistency, the c0_3
arithmetic, and the max-ratio ceiling argument confirmed as a sound
Collatz-Wielandt bound), both evidence modes green with the built-in
negative control and three mutation probes convicting fast, and an
original attack (independent rho*_3 recomputation by power iteration
with Collatz-Wielandt ratio bounds from u = 1 and no pinned data; an
adaptive-adversary count recursion strictly stronger than the static
booking, holding to depth 48 in both gauges with worst margin 1.4704;
an end-to-end genuine-T integration at level 3 to depth 34; and exact
placement checks both sides) -- that failed to refute the claim. Two
findings were folded at source: `depends_on` declares
[[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100]] (the
KL-Count corollary
consumes its grade-transfer pipeline; the row of record lists
page-level deps L96 +
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]] -- the engine
lineage's tree floor -- only, and the declaration here follows
L95's convention for the same consumption), and the window-closure
parenthetical in _proof.md and the evidence docstring now names the
binding constant c0_3 < 1 (both constants are below 1; the binding
one is c0_3). The review's harness is preserved as the second-route
check under
[[theory/g2_divergence/bx/L103_level3_phase_engine/evidence/_index|evidence]];
no record of the review itself (revision, scope, verdict, grade) is
retained, so it confers no tier.

## Roadmap

Nothing mathematical is open on this claim itself: the matched floor/ceiling
pair, the described scrutiny, and the walling of the one recorded sharpness
attack
([[research/g2_divergence/bx/level3_phase_engine_l103/doors/lemma_s_saturating_witness/_index|lemma_s_saturating_witness]])
are folded into the standing prose; the format question is answered positively
by [[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]], and the
surviving witness shape is carried at
[[theory/g2_divergence/bx/L156_wsat_engine_witness/_index|L156]]. The
verification record remains:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader, with the
  premises L96, L97 and L100 reading tier at least 1 at filing (all
  three read tier 0 in the live ledger). The review described in
  Standing has none; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.

## Research

Approaches and exploratory work concerning L103 are collected in
[[research/g2_divergence/bx/level3_phase_engine_l103/_index|its research collection]].
