---
name: theory/g2_divergence/b1/L148_kl_ladder_rung3
desc: |
  L148 (k = 3 ladder rung): on the charter map C, every root m not
  divisible by 3 has P_m(x) >= c_3 (x/m)^(149/256) for all real
  x >= m, with c_3 ~ 3.09e-5 an explicit certified rational -- the
  third rung of the predecessor-pressure ladder, lifting L52's 27/64
  to theta_3 = 149/256. Mod-27 class system (18 fertile classes,
  exact child residue mod 9, min over three mod-27 lifts),
  exact-rational Perron certificate at lambda = 2^(149/256).
  Proved; map: C.
tags: []
sources: []
id: L148
statement: |
  Charter map C on the positive integers: C(n) = n/2 for even n,
  C(n) = 3n + 1 for odd n. For m in Z+ let
  Pred(m) = {n in Z+ : C^k(n) = m for some k >= 0} and
  P_m(x) = #(Pred(m) cap [1, x]). Then for EVERY m in Z+ with 3 not
  dividing m and every real x >= m:
  P_m(x) >= c_3 (x/m)^(149/256), where
  c_3 = 1441224530791897/46687012164942079588 (~3.087e-5) is an
  explicit certified rational. In normal form:
  theta_3 = 149/256 = 0.58203125, c = c_3, K = 1 (threshold x >= m,
  linear), all constants absolute (independent of m). Same
  quantifiers as L40/L52: cycle members and even roots included, no
  exceptional roots, no averaging, no convergence input. [map: C]
status: proved
tier: 0
lean: Collatz.L148.claim
depends_on: [L52, L40]
created: 2026-07-23T21:00:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/g2_divergence/b1/L148_kl_ladder_rung3

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L148_kl_ladder_rung3/_proof|_proof]]: Proof of L148 (ladder rung 3, theta_3 = 149/256): the mod-27
window (Lemma D3, proved here -- a branch node's mod-27 residue
determines its child's residue mod 9 exactly), the ray-block
recursion (Lemma F, consumed verbatim from L52), the truncated
18-class system with min over mod-27 lifts (Lemma G3), linear
growth by monotone y-induction (Lemma H3), the exact-rational
Perron certificate at lambda = 2^(149/256), and the six-step
assembly. Every load-bearing inequality is an integer
comparison.

[[theory/g2_divergence/b1/L148_kl_ladder_rung3/evidence/_index|evidence/]]: Machine evidence for L148: eighteen term-table rows re-derived
from the map, own certified weights (tight integer-verified s = 1
weight at root order 8192), all eighteen certificate inequalities
and the c_3 certification in exact rationals, the frontier
(150/256 and 933/1600 must and do fail), the 3n-1 mirror with
bit-identical margins, Lemma D3 against real ray elements,
the quarter-integer-height recursion control
(0 violations), and the end-to-end floor at real-x resolution.

***

**Significance.** The third rung of the C-native
predecessor-pressure ladder: the root-uniform counting floor's
exponent rises from 27/64 = 0.421875
([[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]], whose
machinery this proof instantiates one 3-adic level deeper and whose
Lemma F it consumes verbatim) to theta_3 = 149/256 = 0.58203125, at
the price of the constant (~3.74e-3 -> ~3.09e-5). The structural
upgrade over L52 is exactly one: the class system tracks roots mod 27
instead of mod 9, so a branch node's mod-27 residue determines its
odd child's residue mod 9 EXACTLY (Lemma D3 -- at k = 2 the child was
known only mod 3), and the min-over-lifts loss is pushed one level
up, to the child's unknown mod-27 class. One window block (J = 1,
nine branch nodes) already saturates the window at this depth: the
truncated frontier of the k = 3 system sits near 0.5828 (the
evidence certifies that 933/1600 = 0.583125 is already infeasible
for this class vector, and 150/256 = 75/128 fails in every class),
so the certified 0.58203125 leaves rationalization slack only.
Quantifiers are unweakened: every root m with 3 nmid m (odd or even,
cycle member or not), every real x >= m, absolute constants, no
convergence input anywhere.

**Dependency shape.** `depends_on: [L52, L40]` records PROOF-level
consumptions: Lemma F of
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof|L52's proof]]
(the ray-block box-closure recursion, stated there for arbitrary
index sets and consumed here verbatim -- it is depth-agnostic) and
Lemmas A (inverse step) and B(i) (rays) of
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]],
the base rung supplying the elementary substrate (its
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_proof|proof page]]
carries the lemmas).
The THEOREMS of L52 and L40 are never consumed -- the rungs share
substrate, not conclusions; a defect in Lemma F would fell L52 and
L148 together, but the 149/256 floor does not use the 27/64 floor.
The mod-27 window lemma (D3) is new and proved on this page.

**Honesty: where the certified exponent sits.** 149/256 is a rationalized value
under the k = 3 system's capacity, and the gap decomposes cleanly (floats,
exploratory -- the exact content is the certificate): rationalization ~8.0e-4 to
the J = 1 truncated frontier ~0.582833; window tail ~4.1e-4 (J saturation:
deeper blocks buy almost nothing at k = 3, unlike at k = 2 -- the lift budget
lives in residue depth, not window depth); delta lag ~1.2e-3; and the dominant
term, advanced-term truncation ~0.0268, up to the untruncated k = 3 supremum
~0.611262. For comparison, [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Krasikov-Lagarias Table 2]]
(arXiv:math/0205002v1, printed/file page 16) reports gamma_3 =
0.6112620. The reported values are consistent at the displayed six-place
precision; at k = 2 the comparison is 0.4365884 versus the printed gamma_2
entry 0.4365880. These are comparisons with claims-checked numerical data,
not exact supremum identities or proof dependencies. Source LP feasibility
and optimality are not verified by that reading; an identity remains a
separate mathematical obligation. See the open door
[[research/g2_divergence/b1/kl_ladder_rung3_l148/doors/untruncated_advance/_index|untruncated_advance]]
for the identity conjecture and why the monotone induction cannot consume the
advanced term. The min-over-lifts penalty is ~zero at spectrum level: the ENTIRE
effectivity price of explicit constants is the truncation. What 149/256 buys
over the literature ladder is what every rung buys: effectivity (an explicit
certified rational c_3), charter-map nativeness, and cycle roots included (the
Krasikov-Lagarias infima exclude shortcut-map cycle targets). A threshold linear
in the root is not among the gains: given a feasible point of the linear program
LNT_k(lambda),
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Krasikov-Lagarias Theorem 2.2 -- comparison only, not a proof dependency; claims checked, proof unread]]
already bounds phi_k^m(y) for every real y >= 0, which is scale-free in the
target, for non-cycle targets == 2 (mod 3).

**Honesty: ladder shape.** The certified rung increments decay
geometrically: 0.421875 -> 0.58203125 -> 0.640625 (L149) steps by
0.16016 then 0.05859, a x0.366 decay per rung, while the class count
triples and the constant collapses (~3.7e-3 -> ~3.1e-5 -> ~1.1e-12).
Summing the geometric tail puts the certified route's ceiling near
0.67, and the constant degradation makes the net certified value of
a rung plausibly negative around k = 6-7: the ladder flattens, and
k >= 5 systems are deliberately unbuilt. The k = 4 rung is filed as
L149 (plain-text reference; its proof does not depend on this page).

**Honesty: the size-law citation, localized.** An SL(eps)-style
size law for backward steps is sometimes quoted for the two "faces"
3u < z and z/2 < 3u + 1 of the inverse step. Only the UPPER face is
consumed anywhere in this argument -- as the trivial algebra
X_i < 2^y w inside Lemma F and the truncation window pair
3^32 > 2^31, 3^32 < 2^63 -- and it is re-proved inline where used;
the lower faces of L105's size law (whose frozen real-W Cap-2 face
was refuted and is filed repaired in integer-W form) are NOT
consumed, and this page cites no size law. The proof is
self-contained on everything it uses.

**Sign honesty.** The construction is sign-blind: the 3n - 1
cousin's mod-27 class system is the exact negation relabeling
(m -> 27 - m, r9 -> 9 - r9) of this one, and the same class vector
satisfies the mirror certificate with bit-identical margins -- the
evidence checks this exactly. A predecessor-pressure floor makes no
convergence claim; this is backward-tree geometry, equally true for
the divergent-looking cousin.

**How to verify.** [_proof.md](_proof.md) is the complete argument:
Lemma D3 (mod-27 window, proved here), Lemma F (cited from L52,
restated), Lemma G3 (the 18-class truncated system), Lemma H3
(linear growth by monotone y-induction), the exact certificate data,
and the six-step assembly. Every load-bearing inequality reduces to
a comparison of explicit integers. `evidence/main.py` re-derives the
18 term-table rows from the map, constructs its OWN certified
weights (one-sided-safe; at the s = 1 root order Q = 8192 a TIGHT
integer-verified weight is required -- the crude bound 1 - 149/8192
loses more than the k0 = 1 margins), verifies all 18 certificate
inequalities and the c_3 certification exactly, exercises the
frontier (150/256 and 933/1600 must and do fail), checks Lemma
D3(iv)'s lift-image exactness against the map, runs the recursion
control at quarter-integer heights (the real-y lesson: integer grids
miss threshold crossings), mirrors the 3n - 1 system bit-identically,
and checks the end-to-end floor at real-x resolution.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L148 as the ladder's third rung: the mod-27 class system certifying
149/256 and pricing the truncation as the whole effectivity cost]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); machine evidence green in quick and full modes.
Recorded by its author (tier 0). The declaration named in the `lean:`
field, `Collatz.L148.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide);
the Lean proof uses claim L52's Lemma F, box-closure counts and Step A seed
and claim L40's ray lemmas. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. This card describes a fresh-context
refutation review -- the filed statement matched to the row of record
exactly (c_3 digit for digit, theta_3 = 149/256, K = 1, quantifiers
unweakened, the [L52, L40] dependency reading confirmed with the
at-most-one-cycle-child argument restated inline), every load-bearing
step re-derived by hand (Lemma D3(i)-(iv) including the mod-81 lift
exactness, three full term-table rows against powers of 2 mod 27, the
truncation integer pair and the general delta-rule, Lemma H3's base/step
bookkeeping, the six lift-group minima, and Step F's exponent arithmetic
with an independent reproduction of c_3), both evidence modes green with
teeth verified on corrupted copies, and an original attack (a fully
independent enclosure harness on a disjoint code path: term tables
derived from actual ray integers, two-sided rational weight enclosures
at width 2^-48, certificate margins bounded on BOTH sides with no hidden
near-refutation inside the enclosure width, and Step F tightness
bracketed at ~5e-15 relative slack) -- that failed to refute the claim.
One precision finding was closed by the same review: the primary
evidence's frontier must-fail checks use sound (lower-bound) weights
only, so a failure there does not by itself certify infeasibility of the
higher exponent -- the review's rigorous SUP-weight enclosures certify
that 150/256 fails all 18 classes and 933/1600 fails 8 of 18, making
both filed frontier claims two-sided; that harness is retained as the
second-route check under
[[theory/g2_divergence/b1/L148_kl_ladder_rung3/evidence/verify/_index|evidence/verify/]]
(as done for L52), a reviewer leg without a report or grade, so it
confers no tier. No record of that review (revision, scope, verdict,
grade) is retained.

## Roadmap

The delivered rung and the described scrutiny (the two-sided frontier
enclosures retained as verify evidence) are folded into the standing
prose. The verification record and the doors:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader, with the
  dependencies L52 and L40 reading tier at least 1 at filing (both read
  tier 0 in the live ledger). The review described in Standing has none;
  the retained enclosure harness is a leg, not a report.

- [ ]
  [[research/g2_divergence/b1/kl_ladder_rung3_l148/doors/deeper_residue/_index|deeper_residue]]
  dormant -- graduated to the k = 4 rung (L149); the k >= 5 tail is fenced by
  the pricing analysis.
- [ ]
  [[research/g2_divergence/b1/kl_ladder_rung3_l148/doors/untruncated_advance/_index|untruncated_advance]]
  open: the advanced-term truncation (~0.0268 of exponent) is the entire
  effectivity price, and the gamma_k identity conjecture is a provable-lemma
  target.
- [ ] Neither this page nor the proof credits Krasikov 1989. The functions
  phi_n^m of that paper, and its Lemma 4 system (2.4) with the three-lift
  minimum (2.5), are the shortcut-map originals of the class system that this
  claim builds on the charter map at k = 3, with roots tracked mod 27. L52
  (k = 2) and L149 (k = 4) carry that credit.
  [[../library/krasikov_1989_how_many_numbers/_index|The Krasikov 1989 source card records the system at claims-checked depth, with every proof unread]].
  A credit sentence here, marked as credit and not consumption, would close
  this.

**Next:**

1. Walk untruncated_advance's candidate route: an
   ineffective-threshold format (Perron-Frobenius on the 18-class
   system with the advanced term kept), trading K = 1 for the
   untruncated exponent ~0.611262.
2. Prove the identity "untruncated C-native supremum = K-L gamma_k"
   -- six-decimal agreement is on record at k = 2 and 3, while
   L149's k = 4 value 0.689109 differs from the printed gamma_4
   entry 0.6891080 in the sixth decimal place; a proof would
   localize the whole effectivity price in the truncation step alone.

## Research

Approaches and exploratory work concerning L148 are collected in
[[research/g2_divergence/b1/kl_ladder_rung3_l148/_index|its research collection]].
