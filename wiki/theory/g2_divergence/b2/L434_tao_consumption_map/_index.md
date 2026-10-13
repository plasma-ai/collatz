---
name: theory/g2_divergence/b2/L434_tao_consumption_map
desc: |
  L434 (Tao consumption map): the object-by-object matching of Tao
  2022's almost-bounded-values mechanism to the axioms Ax1-Ax5 of
  L433, with the proved centerpiece T1 (the k-step odd-anchored
  phase law converges in TV to the class Syracuse variable, explicit
  error) and the machine-checked correction that TV to uniform does
  NOT decay (>= 1/3 forever). TaoCC is NOT derived: the exact gap is
  [GAP-FP] + [IMPORT-CS]. Proved; map: abstract (shortcut
  normalization).
tags: []
sources:
  - https://arxiv.org/abs/1909.03562
id: L434
statement: |
  Setting: S = (X, T, s, pi, theta) a member of class A+ per L433
  (Ax1-Ax5; constants C0, C1, C2, C4; unit offset beta in Z_3^x).
  Let G = (G_1, G_2, ...) be iid with P(G_j = t) = 2^(-t) for
  integers t >= 1 (the geometric gap law), and call F_m^beta(G_1,
  ..., G_m) -- with F_m^beta the offset functionals of L433 (L1b) --
  the class Syracuse variable at depth m, a random element of Z/3^m.
  For N, k >= 1 define the odd-anchored population
  P(N, k) := {x in X : s(x) <= N, pi(T^k x) = 1} and, when it is
  nonempty, its depth-m phase law mu_{N,k,m}(c) :=
  #{x in P(N, k) : theta_m(T^k x) = c} / #P(N, k) on Z/3^m. Then:
  (T1, law matching at odd anchors) for all k, m, N with
  1 <= m <= k/8 and k + 1 <= (1/2) log2 N:
  TV(mu_{N,k,m}, Law(F_m^beta(G))) <= 6 exp(-k/4)
  + 16 (C4 + 1) 2^k N^(-1/2), with no lower bound on N (if P(N, k)
  is empty the claim reads as vacuous; emptiness forces the second
  term above 8, so this occurs only where the bound is trivial).
  (T2, no TV-uniformity) the class Syracuse variable is NOT close to
  uniform: Law(F_m^beta(G)) has mass exactly 0 on 3 Z/3^m, its
  mod-3 pushforward at beta = 1 is (0, 1/3, 2/3) on (0, 1, 2), and
  TV(Law(F_m^beta(G)), Unif(Z/3^m)) >= 1/3 for every m >= 1 and
  every unit beta. (T3, target equivalence) writing TaoCC(S) for
  "for every f: Z_{>=1} -> R_{>0} with f(n) -> infinity, the set
  {x : inf_t s(T^t x) >= f(s(x))} has log density 0" (log density
  per L433 (L3)), TaoCC(S) is equivalent to the threshold form "for
  every eps > 0 there is B(eps) with
  ldbar({x : inf_t s(T^t x) > B(eps)}) <= eps". (T4, consumption
  map) every object of the mechanism inventory of Tao 2022 exists at
  class level with the properties the argument consumes: Syracuse
  map and exponents (Ax2 gap decomposition, total above the drift
  floor by L433 (L2)); geometric exponent law (anchored-cylinder
  counting, T1 Step 3 + Ax5 at m' = 0); Syracuse random variables
  (F_m^beta, L433 (L1b)); stabilization (exact algebra, L433 (L1));
  n-step residue equidistribution (T1); drift and one-epoch descent
  (L32 class-A statistics); log-density formulation (L433 (L3) +
  T3); 3-adic character-sum decay enters only as an abstract cited
  import [IMPORT-CS] whose beta-scaling identity
  |E e_{3^m}(xi F_m^beta)| = |E e_{3^m}((beta xi) F_m^1)| is proved
  exact -- with the single exception of the first-passage/restart
  implication, which is open ([GAP-FP]). TaoCC itself is NOT
  asserted and NOT derived from Ax1-Ax5: the gap between this page
  and TaoCC is exactly [GAP-FP] plus the class identification and
  beta transfer of [IMPORT-CS] (its source quantifiers pinned at
  Tao's Proposition 1.17, arXiv:1909.03562v7, p. 12). [map:
  abstract class-A systems in shortcut normalization per L32;
  nothing here asserts anything about the charter map C]
status: proved
tier: 0
depends_on:
  - L433
  - L32
created: 2026-07-23T22:45:00Z
updated: 2026-10-07T22:49:58Z
---

# theory/g2_divergence/b2/L434_tao_consumption_map

[[theory/g2_divergence/b2/_index|..]]

[[theory/g2_divergence/b2/L434_tao_consumption_map/_proof|_proof]]: Proof of L434 (Tao consumption map): anchored-cylinder
stabilization, the counting dichotomy on R for the full stated
range, Hoeffding coupling of the anchored gap law with the
geometric law, and TV assembly for T1; mod-3 evaluation of the
fold for T2; inclusion and diagonal arguments for T3; and the
row-by-row walk of the T4 inventory.

[[theory/g2_divergence/b2/L434_tao_consumption_map/evidence/_index|evidence/]]: Machine evidence for L434: exact TV tables of the class Syracuse
variable (m <= 4, truncation tail accounted) certifying the
non-decay correction, unit support and the permanent mod-3 skew at
law level, beta-symmetry of the TV distance, the T1 Hoeffding and
R-dichotomy arithmetic, and the anchored gap law by exhaustive
enumeration.

***

**Significance.** This claim is the bridge of the Tao-grade layer: it
takes the interface [[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]]
froze (Ax4 phase, Ax5 joint equidistribution) and matches it,
object by object, against the mechanism of Tao's almost-bounded-values
theorem (arXiv 1909.03562: min orbit value < f(N) for almost all N in
logarithmic density, for any f -> infinity;
[[../library/tao_2019_almost_all_orbits/_index|the analytic shelf's Tao card
records the arXiv:1909.03562v7 and its exact statement coverage;
the canonical source pin is available, while class adoption remains
with the character_sum_import door]]). The deliverable is the
consumption map (T4): a complete inventory of what the mechanism
consumes and which axiom feeds each object, so that the distance
between the class interface and the Tao conclusion is a named, finite
list rather than a mood. The proved centerpiece T1 is the class-level
form of "n-step Syracuse residues equidistribute like the Syracuse
random variable": the phase law of the odd-anchored population
converges in total variation to the class Syracuse variable
F_m^beta(G), with explicit error exp(-k/4) + C 2^k N^(-1/2). What
remains between Ax1-Ax5 and TaoCC is exactly two items, each a door
below: the first-passage/restart implication [GAP-FP], and the
character-sum decay import [IMPORT-CS]. The
[[../library/tao_2019_almost_all_orbits/proposition_1_17|canonical Proposition 1.17]]
pins the source quantifiers on printed/file page 12 of the v7.
Its adoption for the class variables remains a separate obligation;
this source reading closes neither [IMPORT-CS] nor [GAP-FP]. The per-member verdicts on who satisfies
Ax4/Ax5 are the compliance claim
[[theory/g2_divergence/b2/L435_tao_axiom_compliance/_index|L435]] (which
consumes T1's objects and this page's map), and the boundary
consequences are the capstone claim of the cluster. The class-A
statistics row of the consumption map, and the measure normalization
of the target form, consume
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] -- the
Terras/Korec-grade layer the Tao-grade axioms conservatively extend.

**The correction (T2) is load-bearing.** The exact distribution
tables (evidence, exact rationals, truncation tail accounted) give
TV(F_m^1, Unif(Z/3^m)) = 0.333..., 0.460..., 0.490..., 0.506... for
m = 1..4: the distance to uniform does not decay, because the law is
supported on the units mod 3 (the law-level shadow of
[[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]] (L5)) and
its mod-3 marginal is permanently (0, 1/3, 2/3). Any axiomatization
or import of the form "the Syracuse residue law is close to uniform
in TV at its own scale" is FALSE -- machine-refuted, not merely
unproven -- and T2 exists to keep every downstream consumer honest:
the selected source bound is
[[../library/tao_2019_almost_all_orbits/proposition_1_17|Proposition 1.17's decay at frequencies not divisible by 3]],
related by the source to
[[../library/tao_2019_almost_all_orbits/proposition_1_14|fine-scale coset oscillation]].
Neither statement is a global TV-to-uniform estimate. These source
clauses are author claims checked; source proofs and the class import
are not verified by that reading. Cite T2 before axiomatizing anything
Tao-adjacent.

**Design notes (each choice is load-bearing).** T1 consumes Ax4's
algebra plus WORD counts only (Ax5 at m' = 0, i.e. Ax3-grade): joint
boxes m' >= 1 are consumed only by the open [GAP-FP], which is
exactly why dropping Ax5 keeps T1 but kills the restart (see the
minimality section of [_proof.md](_proof.md)). The error term's shape
is the content: probabilistic error exp(-c k) from the anchored gap
law plus counting error C4 2^k N^(-1/2) from Ax5 slack; constants are
deliberately generous. The threshold form in T3 is the version the
epoch iteration wants; the equivalence is soft, but one interface
friction is documented rather than hidden: any threshold derived
through Ax2's drift controls nothing below size about 2 C1 + 1, so a
derived B(eps) is >= 2 C1 + 1 -- absent in Tao's exact-arithmetic
setting, harmless for the target (which quantifies over eps at fixed
S).

**How to verify.** [_proof.md](_proof.md) proves T1 (four steps, with
the counting dichotomy on R := 16 (C4 + 1) 2^k N^(-1/2) that closes
the full stated range with no lower bound on N), T2 (mod-3 evaluation
of the fold), T3 (both directions, including the diagonal argument),
and walks the T4 inventory row by row. `evidence/main.py`
machine-checks the load-bearing computations: the exact TV tables
m <= 4 and the non-decay certificate, unit support and the mod-3
marginal at law level, beta-symmetry of the TV distance, T1's
Hoeffding and dichotomy arithmetic, and the anchored gap law by
exhaustive enumeration.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L434 as the bridge of its Tao-grade layer: the object-by-object
consumption map naming the two gaps between the axioms and TaoCC]].

**Standing.** Proved by the self-contained arguments in
[_proof.md](_proof.md). What is
proved is T1-T4 as stated -- existence and matching of the mechanism's
objects. TaoCC is not claimed: the two named gaps are recorded as
open doors ([GAP-FP] in first_passage_restart/, [IMPORT-CS] in
character_sum_import/), each stated exactly. The source quantifiers of
[IMPORT-CS] are pinned at Proposition 1.17 of the v7 (see
Significance), so what remains of that import is the identification of
the class Syracuse variable with the source law and the beta transfer.
On 2026-10-07 the statement's gap clause was corrected from "the
unpinned quantifiers of [IMPORT-CS]" to the class identification and
beta transfer of [IMPORT-CS], its source quantifiers pinned at Tao's
Proposition 1.17 (arXiv:1909.03562v7, printed/file page 12). Any future attack
on [GAP-FP] should settle that import first. Nothing on this page asserts anything about the genuine bad
set; class and model statements only. Author-recorded (tier 0): no
report, grade or verification record of an independent review of
this claim is retained in this repository, so no tier is warranted;
the consumed premise L433 is author-recorded as well, and L32 reads
tier 1 on the refutation review filed under its `evidence/verify/`.
Described scrutiny, none of it with a retained record (paths, date,
scope, verdict, grade): an independent fresh-context refutation
review confirmed T1-T4 faithful to the record row for row with the
prior audit repairs baked in (the corrected T3 direction labels, the
full-range Step-2 dichotomy, the beta != 1 transfer rider on the
import) and TaoCC asserted nowhere, re-derived the proof hostilely
(T2's mod-3 evaluation and pushforward, T3 both directions with the
diagonal construction, T1 Step 1's gap-reversal identity verified
term by term, Step 2's R-dichotomy, Step 3's Hoeffding constant and
Bin/Geom duality, and Step 4's assembly -- whose filed constants are
in fact tighter than the record's), ran both evidence modes green
with all four mutation probes convicting fast, and mounted an
original attack (the one load-bearing bridge the shipped evidence did
not machine-check -- T1 Step 1's identity
theta_m(T^k x) = F_m^beta(g_m..g_1) -- verified exhaustively over all
anchored words k <= 14, m <= 5, beta in {1, 5} with zero exceptions;
an exact full-law computation of TV(F_2^1, U) = 29/63 by an
independent period-6 residue-class route, confirming the truncated
table and certifying the 1/3 floor with zero truncation error; exact
Bin/Geom duality to k <= 20; and rotation invariance across beta)
that failed to refute the claim. That review left only its Step-1
identity harness, retained verbatim under
[[theory/g2_divergence/b2/L434_tao_consumption_map/evidence/verify/_index|evidence/verify/]]
as a reviewer leg without a report or grade; it confers no tier. The
review's two precision findings are folded in: the exact 29/63 value
is pinned in the evidence beside the truncated table, and the
harness stands as second-route evidence. On 2026-10-13 the statement's
source pin was corrected from "held arXiv:1909.03562v7" to
"arXiv:1909.03562v7", when the library stopped holding the preprint's
file, since no license on record permits its redistribution.

## Roadmap

The delivered T1-T4 and the described scrutiny are folded into the
standing prose. The record still owed, then the two named gaps, each
a door:

- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the
  subject paths and date, an independent fresh-context reviewer's
  report with its restatement, attacks and verdict, and a grade by a
  grader distinct from author and reviewer; the review this card
  recounts as history left only its harness there, a leg, not a
  report.
- [ ] Prove the first-passage/restart implication at class level ([GAP-FP]) --
  [[research/g2_divergence/b2/tao_consumption_map_l434/doors/first_passage_restart/_index|first_passage_restart]].
- [ ] Identify the class Syracuse variable with the source law of the pinned
  Proposition 1.17 and settle the beta transfer ([IMPORT-CS]) --
  [[research/g2_divergence/b2/tao_consumption_map_l434/doors/character_sum_import/_index|character_sum_import]].

**Next:**

1. Settle [IMPORT-CS]'s class identification and beta transfer against
   the pinned Proposition 1.17 first -- the Standing directs any
   [GAP-FP] attack to do so before load-bearing use.
2. Then attack [GAP-FP]: the stopping-time law matching consuming
   Ax5 at m' >= 1 plus Ax2 drift above the floor; with both doors
   closed the epoch iteration runs at class level and TaoCC follows
   from Ax1-Ax5.

## Research

Approaches and exploratory work concerning L434 are collected in
[[research/g2_divergence/b2/tao_consumption_map_l434/_index|its research collection]].
