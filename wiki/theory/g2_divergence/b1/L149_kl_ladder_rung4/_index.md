---
name: theory/g2_divergence/b1/L149_kl_ladder_rung4
desc: |
  L149 (k = 4 ladder rung): on the charter map C, every root m not
  divisible by 3 has P_m(x) >= c_4 (x/m)^(41/64) for all real
  x >= m, with c_4 ~ 1.06e-12 an explicit certified rational -- the
  fourth ladder rung, lifting L148's 149/256 to theta_4 = 41/64 =
  0.640625, above Krasikov-Lagarias's untruncated k = 3 value.
  Mod-81 class system (54 fertile classes, exact child residue
  mod 27, min over three mod-81 lifts), exact-rational Perron
  certificate at lambda = 2^(41/64). Proved; map: C.
tags: []
sources: []
id: L149
statement: |
  Charter map C on the positive integers: C(n) = n/2 for even n,
  C(n) = 3n + 1 for odd n. For m in Z+ let
  Pred(m) = {n in Z+ : C^k(n) = m for some k >= 0} and
  P_m(x) = #(Pred(m) cap [1, x]). Then for EVERY m in Z+ with 3 not
  dividing m and every real x >= m:
  P_m(x) >= c_4 (x/m)^(41/64), where
  c_4 = 236623599/222935164968095780060 (~1.0614e-12) is an
  explicit certified rational. In normal form:
  theta_4 = 41/64 = 0.640625, c = c_4, K = 1 (threshold x >= m,
  linear), all constants absolute (independent of m). Same
  quantifiers as L40/L52/L148: cycle members and even roots
  included, no exceptional roots, no averaging, no convergence
  input. [map: C]
status: proved
tier: 0
lean: Collatz.L149.claim
depends_on: [L52, L40]
created: 2026-07-23T21:50:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/g2_divergence/b1/L149_kl_ladder_rung4

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_proof|_proof]]: Proof of L149 (ladder rung 4, theta_4 = 41/64): the mod-81 window
(Lemma D4, proved here), the ray-block recursion (Lemma F,
consumed verbatim from L52), the truncated 54-class system with
min over mod-81 lifts (Lemma G4), linear growth by monotone
y-induction on the base interval [0, 54] (Lemma H4), the
exact-rational Perron certificate at lambda = 2^(41/64), and the
six-step assembly. Every load-bearing inequality is an integer
comparison.

[[theory/g2_divergence/b1/L149_kl_ladder_rung4/evidence/_index|evidence/]]: Machine evidence for L149: 54 term-table rows re-derived and
checked against real ray elements, own certified weights (integer
root orders 64/2048, tightness asserted), all 54 certificate
inequalities and c_4 in exact rationals, frontier control (42/64
must and does fail), D4 lift-image exactness on the real C-map,
quarter-integer recursion control (s <= 21 coverage documented),
cousin wiring identity, end-to-end floor; the full default run adds
untruncated Perron and deep spots.

***

**Significance.** The fourth and deepest built rung of the C-native
predecessor-pressure ladder: the root-uniform counting floor's
exponent rises from 149/256 = 0.58203125
([[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]], the k = 3
rung, referenced for comparison only -- the rungs are logically
independent theorems sharing cited infrastructure) to
theta_4 = 41/64 = 0.640625, at the price of the constant
(~3.09e-5 -> ~1.06e-12). The structural upgrade is again exactly
one: the class system tracks roots mod 81 instead of mod 27, so a
branch node's mod-81 residue determines its odd child's residue
mod 27 EXACTLY (Lemma D4), and the min-over-lifts loss is pushed one
more 3-adic level up, to the child's unknown mod-81 class (min over
the three mod-243 lifts of the branch node). One window block
(J = 1, twenty-seven branch nodes) is EXACTLY saturated at this
depth: the float frontier at J = 2 equals J = 1 to six printed
decimals (at k = 3 the tail was still ~4e-4), so the entire lift
budget now lives in residue depth. Quantifiers are unweakened: every
root m with 3 nmid m (odd or even, cycle member or not), every real
x >= m, absolute constants, no convergence input anywhere. For
calibration: the certified 0.640625 clears gamma_3 = 0.6112620, the
UNTRUNCATED k = 3 value of the Krasikov-Lagarias ladder -- an
effective-constants statement beats the ineffective spectrum one
level down. It also settles a placement question: exponent bands
near ~0.605-0.611 measured by level-3 congruence methods elsewhere
in the area are NOT a ceiling for the placement channel -- the
ladder passes through them at one more residue level.

**Dependency shape.** `depends_on: [L52, L40]` records PROOF-level
consumptions: Lemma F of
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof|L52's proof]]
(the ray-block box-closure recursion, stated there for arbitrary
index sets and consumed here verbatim -- it is depth-agnostic and
shift-uniform, never casing on the shift s) together with L52's
Step A (the designated fertile non-cycle child, consumed verbatim),
and Lemmas A (inverse step), B(i) (rays and branch nodes) and, through
that Step A, D (the mod-9 window) of
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]],
the base rung supplying the elementary substrate (its
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_proof|proof page]]
carries the lemmas).
The THEOREMS of L52 and L40 are never consumed -- the rungs share
substrate, not conclusions.
[[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]] is NOT a
dependency: nothing from the k = 3 rung enters this proof; it
appears only in comparisons. Lemma D4 is proved on this page; no rung
supplies it (its (ii), and the residue sweep in (iii), are the n = 4
case of Krasikov 1989 Lemma 1(i), carried to C's branch-node classes
by z = 2a). The construction is credited, not consumed, and no
shortcut-map statement enters the proof. The box-closure counts P*_w
and the class infima H^m over non-cycle targets are the C-map
counterparts of the counts |G(v, x)| and the functions phi_n^m of
[[../library/krasikov_1989_how_many_numbers/_index|Krasikov 1989, printed pages 792-794 -- credit, not a proof
dependency; Lemma 1, Lemma 4 and (2.4)-(2.5) claims checked, proofs unread]].
The three-lift minimum M^{r27} corresponds to his (2.5), and the
per-branch-node recursion to his Lemma 4 system (2.4). Both are
restated as Proposition 2.1 and (2.6) of
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov-Lagarias 2003, page 3,
location-inspected]]. Lemma G4's one-orbit, delta-truncated system
and Lemma H4's feasible-certificate induction are the C-native form of
the splitting, the mu-truncation and Theorem 2.1 (the system (2.8) and
the program (2.9)) of
[[../library/applegate_lagarias_1995_density_bounds_2/_index|Applegate-Lagarias 1995 II, section 2 -- Theorem 2.1
inspected for context only, not extracted]]. Krasikov-Lagarias
Theorem 2.2 is the untruncated counterpart, which this proof does not
reproduce (the untruncated_advance door at L148).

**Honesty: where the certified exponent sits.** 41/64 is a rationalized value
under the k = 4 system's capacity, and the gap decomposes cleanly (floats,
exploratory -- the exact content is the certificate): rationalization ~1.8e-3 to
the truncated float frontier ~0.642455; window tail EXACTLY ZERO at the printed
precision (J saturation is complete at k = 4); delta lag ~2.2e-3 at delta = 1/32
(the scan matters: delta = 1/16 would certify only ~0.640214, NOT 41/64 -- the
lag parameter is load-bearing for this rung's headline); and the dominant term,
advanced-term truncation ~0.0444, up to the untruncated k = 4 supremum
~0.689109. The printed gamma_4 entry in [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Krasikov-Lagarias Table 2]]
(arXiv:math/0205002v1, printed/file page 16) is 0.6891080. Those
displayed strings differ in the sixth decimal place; they do not support
agreement at all six places. The k = 2 comparison is 0.4365884 versus
0.4365880, and the k = 3 comparison is 0.611262 versus 0.6112620. These
are consistency comparisons with claims-checked numerical source data,
not proof dependencies or established supremum identities. Source
feasibility and optimality are not verified by that reading. The identity
remains a separate mathematical obligation; see the open door
[[research/g2_divergence/b1/kl_ladder_rung3_l148/doors/untruncated_advance/_index|untruncated_advance]]
at L148, where the identity conjecture is filed as a provable-lemma target; this
rung supplies another numerical comparison. The min-over-lifts penalty stays
~zero at spectrum level: the ENTIRE effectivity price of explicit constants
remains the truncation, and its cost grows up the ladder (~0.0016 at k = 2,
~0.0268 at k = 3, ~0.0444 here).

**Honesty: ladder shape and the fence.** The certified increments decay
geometrically (0.16016 then 0.05859, x0.366 per rung) while the class count
triples and the constant collapses (~3.7e-3 -> ~3.1e-5 -> ~1.1e-12): the
certified-vs-gamma_k gap grew 0.0147 -> 0.0292 -> 0.0485 per level while the
untruncated ladder's own increments shrink (the reported gamma column in
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Table 2]], printed/file page 16):
gamma_2 = 0.4365880, gamma_3 = 0.6112620, gamma_4 = 0.6891080,
gamma_5 = 0.7335790, gamma_6 = 0.7608180, gamma_7 = 0.7825670,
gamma_8 = 0.8031960, gamma_9 = 0.8168300, gamma_10 = 0.8295450,
gamma_11 = 0.8417560; values through k = 9 attributed to Applegate-Lagarias
in K-L Table 2; the primary
[[../library/applegate_lagarias_1995_density_bounds_2/table_4_1|1995 Table 4.1]]
prints different digits at k = 2, 5, 7, 9 and describes numerical approximations;
its linked extraction is claims checked, with proofs and numerical certificates
unverified. The values at k = 10, 11 were
computed by D. Applegate. These are the printed numerical entries, not exact
supremum or feasibility certificates. If both trends persist, the net certified increment
turns negative around k ~ 6-7: the truncated K = 1 format plausibly has a finite
supremum strictly below the untruncated ladder. The k = 5 system is mechanical
from here but deliberately unbuilt -- see the dormant door
[[research/g2_divergence/b1/kl_ladder_rung4_l149/doors/rung_five_and_the_fence/_index|rung_five_and_the_fence]]
for the construction sketch and the pricing analysis that fences it.

**Honesty: the recursion control's coverage.** The proof is complete: Lemma
F + Lemma D4 + Lemma H4 are each fully proved, and every load-bearing inequality
is an integer comparison. The EMPIRICAL control of Lemma F's inequality on real
k = 4 tables (the box-closure recursion checked by exact backward search at
real, quarter-integer heights) crosses activation thresholds only for shifts
s <= 21 of smax = 54: exercising deeper thresholds needs exact closure counts in
boxes of size ~2^{22..54} w, which is infeasible (the count itself grows like
box^theta). Unlike at k = 3, where a single check at y = 20 > smax = 18
exercised the full six-term sum, the k = 4 full-sum case y > 54 has never
been empirically exercised. What covers the deep-shift rows instead: the
window check on the real C-map -- for every fertile odd w <= 1000, the
twenty-seven branch nodes 2^{k0+2i} w (shifts <= 54) hit O81 once each, their
children's mod-27 residues match the class table of w mod 81 row by row, and the
three mod-243 lifts of w send each child to the three mod-81 lifts of its r27 --
and Lemma F itself is shift-uniform (its proof never cases on s). This is a stated
limitation of the CONTROL, not of the proof -- and it is recorded as one: the
open door
[[research/g2_divergence/b1/kl_ladder_rung4_l149/doors/deep_shift_control/_index|deep_shift_control]]
holds the design problem of a cheaper control that exercises deep activations.

**Honesty: the size-law citation, localized.** An SL(eps)-style size
law for backward steps is sometimes quoted for the two "faces"
3u < z and z/2 < 3u + 1 of the inverse step. Only the UPPER face is
consumed anywhere in this argument -- as the trivial algebra
X_i < 2^y w inside Lemma F, the truncation window pair
3^32 > 2^31 and 3^32 < 2^63, and the seed constant (3/64)^(41/64) --
and each use is re-proved inline. No lower face is consumed: in
particular not the Cap-2 lower face of
[[theory/g2_divergence/b1/L105_odd_step_size_law/_index|L105]] (proved,
tier 0), whose original real-W form is refuted and is filed there in
repaired integer-W form, and the proof relies on no size law. It is
self-contained on everything it uses.

**Sign honesty.** The construction is sign-blind: the 3n - 1
cousin's mod-81 class system is the exact negation relabeling
(m -> 81 - m, r27 -> 27 - r27) of this one, the wiring check
(cousin table = negation of the C table at -m mod 81) is exact, and
the measured cousin frontier is identical to C's at six decimals. A
predecessor-pressure floor makes no convergence claim; this is
backward-tree geometry, equally true for the divergent-looking
cousin. The bit-identical mirror certificate is exercised exactly at
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]]
(the ladder's designated mirror level); here the evidence checks the
exact wiring identity.

**How to verify.** [_proof.md](_proof.md) is the complete argument:
Lemma D4 (mod-81 window, proved here), Lemma F (cited from L52,
restated), Lemma G4 (the 54-class truncated system), Lemma H4
(linear growth by monotone y-induction, base interval [0, 54]), the
exact certificate data (54-entry class vector, 54 certified weights,
all margins), and the six-step assembly. Every load-bearing
inequality reduces to a comparison of explicit integers.
`evidence/main.py` re-derives the 54 term-table rows from the map,
constructs its OWN certified weights (one-sided-safe, tightness
asserted), verifies all 54 certificate inequalities and the c_4
certification exactly, exercises the frontier (42/64 must and does
fail), checks Lemma D4 against real ray elements including the
lift-image exactness, runs the quarter-integer-height recursion
control with its coverage documented, checks the cousin wiring
identity exactly, and checks the end-to-end floor at real-x
resolution. The default run is the full check (window w <= 1000,
Step A roots m <= 400, recursion w <= 25 with deep spots to y = 21,
forward sweeps to 2^18, and the untruncated-Perron measurement);
`--quick` reduces the ranges and skips the deep spots and the Perron
measurement.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L149 as the ladder's deepest built rung: the mod-81 system certifying
41/64 above K-L's untruncated gamma_3 with effective constants]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); machine evidence green in quick and full
modes. The claim is recorded by its author (tier 0). The declaration
named in the `lean:` field, `Collatz.L149.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); the Lean proof uses claim
L52's ray-block recursion and designated seed and claim L40's counting
lemmas. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded. This card
describes a fresh-context refutation review -- the filed statement
matched digit-exact to the registry row of record with the
depends_on repair (L52 joins L40, since the proof consumes L52's
Lemma F verbatim) confirmed honest; every load-bearing step
re-derived hostilely (the D4 orbit structure with ord_81(4) = 27
forcing the full index-2 subgroup, the G4 min-over-lifts semantics
with all three mod-81 lifts checked fertile, the H4 base-and-seam
induction, the truncation-direction pair re-decided, the step A-F
exponent arithmetic by hand including the (3/64)^(41/64) seed
identity, and L52's Lemma F read in full on its home page and
confirmed shift-uniform and depth-agnostic -- so the s > 21
activation gap the deep_shift_control door describes is discharged
exactly as the door states); the dependency graph confirmed acyclic
with L148 comparison-only; both evidence modes green with four
mutation probes convicting red and fast (a 1-ulp c_4 bump breaks the
Step F arm); and an original independent recomputation -- every
pinned constant parsed from the proof text, all 54 term tables
re-derived from scratch, all margins recomputed exactly, and
sup-weight frontier certification -- that failed to refute the
claim. The review's two precision findings are closed: the
pinned-weight tightness remark in [_proof.md](_proof.md) now
attributes its check to the review's harness, which verifies the
pinned weights directly and certifies both frontier failures genuine
at certified upper-bound weights (the primary harness's frontier
controls are lower-bound one-sided, the same finding class recorded
on L52). That harness is retained (verbatim except for three
adjustments its page declares) under
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade; no record of the
review (subject revision, paths read, verdict, grade) is retained,
so it confers no tier. The gamma_k comparison list in the body takes
its values through k = 9 from Krasikov-Lagarias Table 2, and
Applegate-Lagarias 1995 Table 4.1 prints different digits at k = 2,
5, 7, 9 (claims checked; certificates unverified); the printed
entries are comparison data, not certificates.

## Roadmap

The delivered rung and the described scrutiny (every pinned constant
independently recomputed; the harness retained as verify evidence)
are folded into the standing prose. The verification record and the
doors:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming its
  subject revision, paths and verdict, graded by a separate grader.
  The review described in Standing has none; its retained harness is
  a leg, not a report.
- [ ]
  [[research/g2_divergence/b1/kl_ladder_rung4_l149/doors/rung_five_and_the_fence/_index|rung_five_and_the_fence]]
  dormant: the k = 5 system is mechanical from this template but fenced by the
  pricing analysis.
- [ ]
  [[research/g2_divergence/b1/kl_ladder_rung4_l149/doors/deep_shift_control/_index|deep_shift_control]]
  open: the recursion control never exercises Lemma F activations at shifts
  s > 21 of smax = 54 -- the rung's one stated verification limitation (the
  proof does not wait on it).

**Next:**

1. Design the one-sided deep-shift control (partial deep sums,
   modular sampling, or a synthetic small-alpha model) per
   deep_shift_control.
2. Measure the truncated frontier of the k = 5 and k = 6 systems in
   floats to locate the truncated format's supremum before deciding
   on any deeper rung -- the honest first move behind
   rung_five_and_the_fence.
3. Feed this rung's k = 4 data point (0.689109 vs gamma_4 =
   0.6891080) to the gamma_k identity target filed at L148's
   untruncated_advance door.

## Research

Approaches and exploratory work concerning L149 are collected in
[[research/g2_divergence/b1/kl_ladder_rung4_l149/_index|its research collection]].
