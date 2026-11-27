---
name: theory/g2_divergence/bx/L96_backward_package_bx
desc: |
  L96 (backward package BX): the Krasikov-Lagarias backward kit as
  an axiom package on class-A systems -- unique even preimage,
  3-adic label transport losing one level per odd backward step,
  the odd-preimage law with per-point branch counts, eps-gauge,
  and the difference-inequality system with C1-windows.
  Genuine T and T_minus comply at every level; j = 1 members with
  3|b refute every labeling, so BX is strictly beyond Ax1-Ax3; the
  ghost-ray member S* fails BX1. Proved; map: class-A shortcut
  systems.
tags: []
sources:
  - https://arxiv.org/pdf/math/0309224
id: L96
statement: |
  Define the backward package BX(eps, K) on a (2,3) parity system
  S = (X, T, s, pi) (class A in the sense of L32): for an integer
  eps with 3 not dividing eps and a level K in {1, 2, ...} union
  {infinity}, S satisfies BX(eps, K) if there are maps
  lambda_k : X -> Z/3^k for 1 <= k <= K such that (BX0, coherence)
  lambda_k(x) mod 3^(k-1) = lambda_(k-1)(x); (BX1, even-preimage
  completeness) every x in X has exactly one preimage y with
  pi(y) = 0, written E(x); (BX2, label transport)
  lambda_k(E(x)) = 2 lambda_k(x), and 2 lambda_k(T(y)) =
  3 lambda_k(y) + eps whenever pi(y) = 1; (BX3, odd-preimage law)
  x has a preimage y with pi(y) = 1 if and only if
  lambda_1(x) = 2 eps (mod 3), and such y is then unique, written
  O(x). Consequences proved from the package: per-point preimage
  counts by branch, #T^{-1}(x) = 1 + [lambda_1(x) = 2 eps mod 3];
  the exact level-drop law lambda_(k-1)(O(x)) =
  (2 lambda_k(x) - eps)/3 in Z/3^(k-1) (each odd backward step
  loses exactly one 3-adic level, even backward steps lose none);
  the gauge lemma (eps is pure gauge: labels c lambda satisfy
  BX(c eps, K) for every unit c mod 3); and, with
  s~ := s + 2 C1 (every backward step 2-Lipschitz up, by Ax2
  alone), the difference-inequality system on ancestor counts
  f_a^(k)(x) := #{z in Anc(u0) : lambda_k(z) = a, s~(z) <= x} of
  any fixed root u0: (D1) f_{2a}^(k)(2x) >= f_a^(k)(x); (D2) for
  a = 2 eps (mod 3), F_c^(k-1)((2/3) x + 2 C1) >= f_a^(k)(x) with
  c = (2a - eps)/3, where F_c^(k-1) sums f over the three level-k
  lifts of c; (D3) the E- and O-contributions to a common target
  are disjoint and add. Compliance: genuine T satisfies BX(+1, K)
  and T_minus satisfies BX(-1, K) for every K, with labels
  lambda_k(n) = n mod 3^k (by gauge, for every unit eps); every
  Level-M member (in the sense of L33) satisfies BX1 and has at
  most one odd-type preimage per point; j = 1 members T_b with
  3 not dividing b satisfy BX above the size threshold (b + 3)/2,
  and exactly (threshold 0) for b = +-1; for every j = 1 member
  with 3 | b, NO labeling satisfies BX(eps, 1) for any unit eps;
  for j >= 2, BX3's existence-iff can fail under offset-class
  mixing, while all offsets congruent to one eps mod 3^K give the
  threshold form. Hence BX is strictly beyond Ax1-Ax3 even among
  arithmetic members. S* (the ghost-ray member of L34) fails BX1
  at every ghost point. [map: class-A (2,3) parity systems in
  shortcut normalization; arithmetic members are the Level-M
  systems T_b of L33; genuine T is (j, b) = (1, +1), T_minus is
  (1, -1), both in shortcut form]
status: proved
tier: 0
lean: Collatz.L96.claim
depends_on: [L32, L33, L34]
created: 2026-07-23T20:55:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/g2_divergence/bx/L96_backward_package_bx

[[theory/g2_divergence/bx/_index|..]]

[[theory/g2_divergence/bx/L96_backward_package_bx/_proof|_proof]]: Proof of L96 (backward package BX): the package definition, the
level-drop / enabledness / gauge / size-window lemmas, the
difference-inequality system (D1)-(D3) with C1-windows, and the
compliance verdicts -- T and T_minus at every level, Level-M BX1
and odd-preimage uniqueness, the (b+3)/2 threshold, the 3|b
no-labeling refutation, the j >= 2 mixing failure, and the S*
BX1 failure at every ghost.

[[theory/g2_divergence/bx/L96_backward_package_bx/evidence/_index|evidence/]]: Machine evidence for L96: exhaustive preimage and label laws for
T and T_minus (BX1/BX2/BX3, level drop, enabledness), the gauge
relabeling, the b = 5 threshold, the b = 3 no-labeling
refutation, the j = 2 mixing example with its uniqueness half,
the difference inequalities on exactly computed ancestor sets
(roots 8 and 2), and the S* ghost-truncation BX1 failure.

***

**Significance.** This claim is the definitional capstone of the backward
package: it axiomatizes exactly the backward inputs the Krasikov-Lagarias
method consumes -- per-point preimage counts by branch, mod-3^k residue
bookkeeping of preimages with one 3-adic level lost per odd backward step,
and difference inequalities tying ancestor counts at size x to counts at
sizes 2x and about 2x/3 -- as an extension package BX(eps, K) on top of the
forward-statistical axioms Ax1-Ax3 of
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] (whose class-A
interface it consumes frozen). The positivity/expansion input that turns
the system into an x^gamma lower bound, and the exponent it yields, are
deliberately not here: they are
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]], the engine that
consumes this package. What the package does to backward-complete divergent
witnesses is
[[theory/g2_divergence/bx/L98_bx2_ancestry_structure/_index|L98]], the
ancestry structure theorem that turns the engine into the log-thin
ghost-shape exclusion.

**Strictly beyond Ax1-Ax3.** The package is genuinely new structure, not a
repackaging of the forward statistics, in two independent ways. First,
Lemma C: the Level-M member with offset b = 3 (a class-A member by
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]]'s Lemma M)
provably admits NO labeling satisfying even BX(eps, 1) -- its odd-preimage
enabled set {x : 3 | x, x >= 3} contains a point and its double, which BX2
plus BX3 cannot tolerate. Second, Proposition S*: the ghost-ray member S*
of [[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] (the
divergence witness whose exclusion BX1 certifies) satisfies Ax1-Ax3
yet fails BX1 at
every ghost point -- no ghost has an even-type preimage at all -- so
even-preimage completeness is a non-statistical input that no consequence
of Ax1-Ax3 can supply. This makes BX one of the two incomparable
axiom-extension rungs above bare counting recorded in this area (the other
is the Tao-grade 3-adic phase family): each detects an obstruction the
other cannot.

**The eps-gauge.** Lemma G shows the sign eps is pure gauge: rescaling
labels by any unit c mod 3 converts a BX(eps, K) member into a
BX(c eps, K) member. Compliance verdicts are therefore stated at the
natural gauge eps = b; in particular T_minus satisfies BX(eps', K) for
every unit eps'. Sign-sensitivity can never come from the package itself
-- a point [[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]] turns
into the no-unique-attractor corollary.

**How to verify.** [_proof.md](_proof.md) is the complete re-derived
argument: the package definition, the level-drop, enabledness, gauge, and
size-window lemmas, the difference-inequality system (D1)-(D3) with the
C1-windows, and every compliance verdict. `evidence/main.py` machine-checks
the load-bearing finite content: exhaustive preimage laws and label laws
for T and T_minus, the level-drop law, the gauge relabeling, the b = 5
threshold, the b = 3 refutation (enabled set plus the exhausted
no-labeling contradiction), the j = 2 offset-class-mixing example with its
uniqueness half, the difference inequalities on exactly computed ancestor
sets of genuine T (root 8) and T_minus (root 2), and the S*
ghost-truncation BX1 failure.

**Honesty.** All statements are class-level or about arithmetic model systems
(T, T_minus, T_b); nothing here asserts anything about the genuine bad set B.
BX3's iff is deliberately exact (threshold 0); the threshold variant needed for
b >= 5 members is named and proved in threshold form only where stated, and its
systematic development is the dormant door
[[research/g2_divergence/bx/backward_package_bx_l96/doors/threshold_package/_index|threshold_package]].
The j >= 2 mixing clause says "can fail": the natural labels fail on the
exhibited member, and whether some exotic labeling rescues such members is open
(recorded on the same door). Krasikov-Lagarias
([[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|the
library card]]) is cited for provenance of the input shapes only; no constant
or mechanism of the cited work -- in particular the exponent 0.84 of its
Theorem 6.1 -- is used in any derivation here.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L96 as the axiomatic root of its backward-explosion package: the BX
axioms that buy real backward-tree floors beyond class-A statistics]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The statement enumerates the coherence axiom BX0
explicitly (it is part of the package definition the compliance proofs
use) and states the j >= 2 clause with its positive converse (single
offset class mod 3^K gives the threshold form), both proved in
[_proof.md](_proof.md) sections 1 and 4. The dependency edges
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]],
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]], and
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] are all
load-bearing in the statement as filed.
The declaration named in the `lean:` field, `Collatz.L96.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its proof uses the Lean modules of
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]],
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]] and
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and the tier stays as recorded.
Author-recorded (tier 0): the retained evidence is the proof, the
primary harness, and the reviewer's harness under
[[theory/g2_divergence/bx/L96_backward_package_bx/evidence/verify/_index|evidence/verify/]]
-- a leg, not a report. This card describes a fresh-context
refutation review -- the filed statement matched clause by clause to
the post-restoration row of record, the proof re-derived hostilely
(Lemmas A/B/G/S, Theorem D's three injections including the window
arithmetic and the enabled-class bijection count, the M+ threshold
calibration with least enabled elements exactly (b + 3)/2, Lemma C's
2eps = 4eps => 3 | eps contradiction, and the (5, 1) mixing example's
(WD) + (Nd) compliance), both evidence modes green with all three
mutation probes convicting fast, and three original attacks (the
difference system pushed to level k = 3 where the shipped evidence
stops at k = 2, both signs; the class-level C1-window form -- whose
window arithmetic no shipped evidence exercised -- tested on a
perturbed-size member at both the stated 2C1 and the tighter (4/3)C1
windows, k <= 3; and a fresh unmixed j = 2 member with both offsets
1 mod 3, where the threshold-converse holds exactly) -- that failed
to refute the claim. The three attacks are preserved as the
second-route check under `evidence/verify/`; no record of the review
itself (revision, scope, verdict, grade) is retained, so it confers
no tier.

## Roadmap

The delivered package and the described scrutiny are folded into the
standing prose. The verification record and the door:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader, with the
  premises L32, L33 and L34 reading tier at least 1 at filing (all
  three read tier 1 in the live ledger). The review described in
  Standing has none; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.
- [ ] The threshold-form package BX_R0 and the other half of the offset-class
  mixing question -- the dormant
  [[research/g2_divergence/bx/backward_package_bx_l96/doors/threshold_package/_index|threshold_package]]
  door.

**Next:**

1. Resolve the mixing question's other half (does any exotic labeling
   rescue offset-class-mixed j >= 2 members?) -- a refutation would
   upgrade the "can fail" clause to a clean unmixed-iff-threshold-BX
   dichotomy.
2. Develop BX_R0 (Theorem D above R0-dependent size cutoffs; the floor
   engine with R0-degraded constants) -- worth doing only when a
   consumer needs a b >= 5 member or the compliance class itself
   becomes the object of study.

## Research

Approaches and exploratory work concerning L96 are collected in
[[research/g2_divergence/bx/backward_package_bx_l96/_index|its research collection]].
