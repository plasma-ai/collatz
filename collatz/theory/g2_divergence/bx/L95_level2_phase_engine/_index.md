---
name: theory/g2_divergence/bx/L95_level2_phase_engine
desc: |
  L95 (level-2 phase-average engine): in any class-A member with
  BX(eps, 2), every non-periodic unit-label root carries the ancestry
  floor c0 (x/s~)^gamma with gamma = log2(1249/1000) > 0.32, by an
  exact integer Perron-type certificate, both gauges; proven level-2
  method ceiling rho^6 <= 1 + rho + rho^2 with the certificate within
  0.001 of it; KL-Count corollary at the converted constant c' > 1/6
  for S_W, T, T_minus. Proved; map: abstract class-A, shortcut form.
tags: []
sources:
  - https://arxiv.org/pdf/math/0309224
id: L95
statement: |
  Let S = (X, T, s, pi) be a class-A member (per L32) with branch
  constant C1 satisfying the backward package BX(eps, 2) (per L96);
  write s~ := s + 2 C1, Anc(u) := {z : T^m(z) = u, some m >= 0}. Let
  u0 be non-periodic (T^m(u0) != u0 for all m >= 1) with unit label
  (lambda_1(u0) != 0 in Z/3). Then for every real x >= s~(u0):
  #{z in Anc(u0) : s(z) <= x} >= c0 (x/s~(u0))^gamma, with
  gamma = log2(1249/1000) > 8/25 = 0.32 > 1/4 (integer certificates
  1249^4 > 2 * 1000^4 and 1249^25 > 2^8 * 1000^25) and
  c0 = 10^6/2438048 -- adversarially sound at the O-child's mod-9
  refinement (BX pins only the mod-3 class), both gauges via the
  a -> 8a mod 9 isomorphism. Level-2 method ceiling: every feasible
  certificate pair (u > 0, rho) for the transfer inequality satisfies
  rho^6 <= 1 + rho + rho^2; the positive root rho* is bracketed
  12497/10^4 < rho* < 1249866/10^6 in integers and the shipped
  certificate is within 0.001 of the ceiling
  (1249866^1000 < 2 * 1249000^1000). KL-Count corollary at the
  converted constant: S_W, genuine T, and T_minus carry
  KL-Count(gamma, c') with c' = c0 (1000/1249)^4 > 1/6 via the
  grade-transfer pipeline (per L100), S_W jointly with bad-set lower
  density >= 1/5; KL-Count(gamma, c0) at the unconverted constant is
  NOT claimed. Applications inherit the exponent verbatim: genuine T
  at u0 = 8, T_minus at u0 in {2, 14, 50}, S_W at u0 in {20, 4}.
  [map: abstract class-A members in shortcut normalization; genuine
  T, T_minus, S_W as model members; nothing here asserts anything
  about the charter map C]
status: proved
tier: 0
depends_on: [L96, L97, L100, L49]
created: 2026-07-23T21:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/bx/L95_level2_phase_engine

[[theory/g2_divergence/bx/_index|..]]

[[theory/g2_divergence/bx/L95_level2_phase_engine/_proof|_proof]]: Proof of L95 (level-2 phase-average engine): the mod-9 transfer
system, the integer certificate (vector u, rate 1249/1000, both
gauges), the generation-population recursion, the KL-Count
conversion, and the level-2 method ceiling with integer brackets.

[[theory/g2_divergence/bx/L95_level2_phase_engine/evidence/_index|evidence/]]: Machine evidence for L95: the mod-9 transfer tables recomputed
from the package axioms in both gauges with the ray-pattern
cross-check, the 12 certificate inequalities as integer
comparisons, the exponent/constant/KL-Count-conversion
certificates, the level-2 ceiling certificates (feasibility,
5/4 infeasibility, rho* brackets, the 0.001 gap), and worst-case
adversarial dynamics from every start class.

***

**Significance.** This is the engines row of the area's constraint atlas
made quantitative at level 2: what the backward package actually PROVES on
every class member, as opposed to what it cannot rule out. The
predecessor-counting engine
([[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]], the worst-case
tree floor this claim sharpens) gives every non-periodic unit-label root of a
BX(eps, 2) member an ancestry floor with exponent 1/4 by worst-case
steering; this claim replaces the worst-case path by the level-2
phase-average -- an exact integer Perron-type certificate over the six
unit classes mod 9 -- and lifts the exponent to
gamma = log2(1249/1000) > 0.32 from the SAME axiom subset (Ax2 via
Lemma S, BX0-BX3 at levels 1-2; Ax1 and Ax3 nowhere). The lift is not
free headroom: the level-2 method provably tops out at
gamma* = log2(rho*), rho* the positive root of rho^6 = rho^2 + rho + 1,
and the certificate sits within 0.001 of that ceiling -- any further lift
requires deeper levels. The level-3 successor is L103 (one-step engine
and its format ceiling) and the windowed level-3 engine past 27/64 is
[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]] (both in
this theme).

**Adversarial soundness is the honest grade.** BX(eps, 2) pins an
O-child's label only mod 3 (the one-level drop of the package's Lemma A);
the mod-9 refinement is the member's choice. The certificate's transfer
inequality therefore books every O-birth at the WORST compatible mod-9
class -- the floor survives every member. A member-specific count (e.g.
genuine T, where the parent's class mod 27 determines the O-child's class
mod 9) can only beat it.

**Honesty: model-level claim; the corollary constant is converted.**
Everything here is about abstract class members and arithmetic model
systems (genuine shortcut T, T_minus, and the two-track witness S_W of
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]]'s witness family --
S_W is [[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]]'s member,
whose bad-set lower density >= 1/5 rides along in
the corollary). Nothing asserts anything about the charter map C or the
genuine bad set. The engine floor itself is s~-normalized and requires a
non-periodic root; the every-unit-root form KL-Count(gamma, c') --
periodic roots included -- costs exactly the witness-ratio factor
16^{-gamma} = (1000/1249)^4 through the grade-transfer pipeline of
[[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100]], and
only the CONVERTED constant c' > 1/6 is claimed. The engine operates
under the backward package BX(eps, 2) of
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]], the axioms
its transfer system is recomputed from.

**What is NOT claimed.** No improvement of the classical benchmark
exponent 0.84 (Krasikov-Lagarias 2003, cited as benchmark only, never
consumed); no claim at levels >= 3 (that is L103 and
[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]], the
windowed engine); no uniqueness or
optimality of the certificate vector; no claim that gamma approaches the
method ceiling without deeper levels; no KL-Count at the unconverted
constant.

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained: the transfer system recomputed from the package axioms,
the certificate with all twelve inequalities in integer form, the
population recursion, the conversion arithmetic, and the ceiling proof by
three relaxations. `evidence/main.py` certifies every load-bearing
number: the mod-9 steering tables from scratch in both gauges, the
ray-pattern cross-check, the 12 transfer inequalities as integer
comparisons, the exponent certificates (1249^4 > 2 * 1000^4,
1249^25 > 2^8 * 1000^25), the constant c0, feasibility of 1249/1000 and
infeasibility of 5/4, the rho* brackets and the 0.001 ceiling-gap
certificate, the KL-Count conversion c' > 1/6, and 24 rounds of
worst-case adversarial dynamics from every start class in both gauges.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L95 as the level-2 phase engine of its backward-explosion package:
what the BX axioms provably yield at mod-9 steering grade]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The statement is
the registry-pinned form, unchanged. One derivational remark is recorded
in _proof.md: for the uniform-depth generation count the within-generation
distinctness follows from injectivity of E and O alone, so the
non-periodicity hypothesis is consumed only through the engine lineage's
tree structure (and is what the KL-Count conversion is priced on); the
hypothesis is retained exactly as pinned. Author-recorded (tier 0):
the retained evidence is the proof, the primary harness, and the
reviewer's harness under
[[theory/g2_divergence/bx/L95_level2_phase_engine/evidence/verify/_index|evidence/verify/]]
-- a leg, not a report. This card describes a fresh-context
refutation review -- the filed statement matched to the row of record
with every constant identical (rate certificates, c0 arithmetic, the
ceiling chain, the rho* bracket and gap certificate, all application
points) and the converted-constant caveat carried with an explicit
not-claimed line, every load-bearing step re-derived by hand (the
mod-9 doubling 6-cycle, O-birth tables in both gauges, all six +1
transfer inequalities' integer arithmetic, the gauge pullback
intertwining, the generation/potential recursion, Step-3 floor
chaining, and the KL-Count conversion including the small-x window
closure), both evidence modes green with four mutation probes
convicting in under a second, and an original attack (independent
rho* isolation by exact-fraction bisection to 60 halvings; an
ADAPTIVE-adversary count recursion re-optimizing per vertex per
depth, strictly stronger than the proof's static booking, holding at
all depths to 64 in both gauges with worst margin 1.2513; and an
end-to-end genuine-T integration of the real backward tree of u0 = 8
to depth 40, where transport, enablement, live-set predictions and
s~ windows all match actual arithmetic) -- that failed to refute the
claim. One cosmetic finding was folded in: the evidence's
transfer-check labels now print the rate constants from the variables
the comparison actually uses. The review's harness is preserved as
the second-route check under
[[theory/g2_divergence/bx/L95_level2_phase_engine/evidence/_index|evidence]];
no record of the review itself (revision, scope, verdict, grade) is
retained, so it confers no tier.

## Roadmap

Nothing mathematical is open: the delivered floor (within 0.001 of
the proven level-2 ceiling) and the described scrutiny are folded
into the standing prose; every further lift lives on the
deeper-level engines
([[theory/g2_divergence/bx/L103_level3_phase_engine/_index|L103]] and
[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]]).
The verification record remains:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader, with the
  premises L96, L97, L100 and L49 reading tier at least 1 at filing
  (all four read tier 0 in the live ledger). The review described in
  Standing has none; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.
