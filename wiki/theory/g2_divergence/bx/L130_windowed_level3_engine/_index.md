---
name: theory/g2_divergence/bx/L130_windowed_level3_engine
desc: |
  L130 (windowed ray-block level-3 engine): floor -- on hypotheses
  identical to L103's one-step engine, every class-A member with
  BX(eps, 3) gives every non-periodic unit-label root the ancestry
  floor c_w (x/s~)^gamma_w, gamma_w = 64 log2(100477/10^5) > 7/16 >
  27/64, c_w > 2^-20, both gauges; ceiling -- the (4/3)-booked
  ray-block format certifies nothing above 0.4495; value bracketed
  (0.4393, 0.4495). Closes L103's format gap positively. Proved; map:
  abstract class-A, shortcut form.
tags: []
sources: []
id: L130
statement: |
  Let S = (X, T, s, pi) be a class-A member (per L32) with branch
  constant C1 satisfying the backward package BX(eps, 3) (per L96,
  either eps); write s~ := s + 2 C1 and Anc(u) := {z : T^m(z) = u,
  some m >= 0}. (Floor.) For every non-periodic point u0 with unit
  level-3 label (lambda_3(u0) a unit mod 27) and every real
  x >= s~(u0): #{z in Anc(u0) : s~(z) <= x} >= c_w (x/s~(u0))^gamma_w,
  with gamma_w = 64 log2(100477/10^5) > 7/16 > 27/64 (integer
  certificates q_cert^1024 > 2^7 and q_cert^4096 > 2^27, q_cert =
  100477/10^5) and c_w = u_min/(u_max q_cert^2524) > 2^-20 -- by an
  18-class integer ray-block certificate (T3R) mod 27 (window P = 40,
  adversarially sound at the O-child's level-3 lift, both gauges via
  the negation pullback verified directly). The hypotheses are
  IDENTICAL to the one-step level-3 floor (L103): no new axiom -- the
  format books O-children at the unconditional affine bound
  s~(Oz) <= (2/3) s~(z) + (4/3) C1 <= (4/3) s~(z) (tight exactly at
  the universal floor s~ >= 2 C1) instead of at factor 2, and E-steps
  at their exact powers of 2; every edge gain is positive (64p + 27
  grid units), so no boundary machinery is needed. (Ceiling.) ANY pair
  (u > 0, q > 1) feasible for (T3R) at the (4/3)-booking -- truncated
  at P = 40 or untruncated -- at either eps has q <= 100488/10^5, so
  this format certifies no exponent above 64 log2(100488/10^5) <
  0.4495; the format value is bracketed in (0.4393, 0.4495)
  (q_cert^640000 > 2^4393, q_hi^128000 < 2^899); the ceiling selection
  is L103's SEL (the adversary's optimal lift pattern is
  format-stable). Consequences: L103's engine-format gap is CLOSED
  positively -- the windowed format strictly exceeds the one-step
  ceiling on the same axioms (7/16 = 0.4375 > 0.3869), quantifying the
  one-step format's cost at > 0.05 of exponent; 27/64 is reachable
  in-class at level 3, so the class-A counting-profile question's
  unconditional leg jumps to > 7/16, passing the L52-conditional
  transport leg (per L102, now dominated in-class); and via the
  exponent-generic grade-transfer pipeline (Lemma GT-gen, per L100)
  genuine T, T_minus, and S_W (per L99) carry native
  KL-Count(gamma_w, c'_w) at every unit root with
  c'_w = c_w 16^(-gamma_w) > 2^-22 (conversion divisor
  16^gamma_w < 4), S_W jointly with bad-set lower density >= 1/5;
  KL-Count at the unconverted constant is NOT claimed. The finer-face
  threshold-booking ladder (T = 6..96, float values ~0.495 to ~0.598,
  exact-(2/3) limit ~0.6055) is search data, NOT part of this claim.
  [map: abstract class-A members in shortcut normalization; genuine T,
  T_minus, S_W as model members; nothing here asserts anything about
  the charter map C]
status: proved
tier: 0
depends_on: [L96, L97]
created: 2026-07-23T21:30:00Z
updated: 2026-12-04T02:09:24Z
---

# theory/g2_divergence/bx/L130_windowed_level3_engine

[[theory/g2_divergence/bx/_index|..]]

[[theory/g2_divergence/bx/L130_windowed_level3_engine/_proof|_proof]]: Proof of L130 (windowed engine and format ceiling): the ray
decomposition of the ancestor set, the (4/3)-booking with its grid
form, the pinned 18-class ray-block certificate (T3R) both gauges,
the stopped-forest frontier extraction, the max-ratio ceiling with
tail bound, the corollaries (gap closed, 27/64 in-class, KL-Count
conversion), and Lemma GT-gen in an appendix.

[[theory/g2_divergence/bx/L130_windowed_level3_engine/evidence/_index|evidence/]]: Machine evidence for L130: the level-3 tables derived from scratch
both gauges, the booking-validity integers (affine absorption,
3^64 > 2^101), the 36 exact (T3R) floor inequalities, the ceiling
witness with exact geometric tail bound both gauges, the placement
and bracket bigints (7/16, 27/64, 0.4393, 0.4495), the constant
arithmetic (c_w > 2^-20, GT conversion), and three negative
controls.

***

**Significance.** The windowed rung of the phase-average engine
ladder, and the positive resolution of the engine-format gap that
[[theory/g2_divergence/bx/L103_level3_phase_engine/_index|L103]]
documented: the same axiom class (class-A + BX(eps, 3)), consumed
through a windowed ray-block format instead of one-step
normalization, certifies ancestry floors past 27/64 -- strictly above
the one-step format's proven ceiling of 0.3869. The gap L103 measured
was therefore a format artifact with quantified cost (> 0.05 of
exponent), not a missing axiom: the axioms always carried the
windowed grade; the one-step normalization discarded it. Like L103,
the claim is a matched pair -- what this format yields (gamma_w >
7/16) and what it cannot yield (nothing at or above 0.4495) -- so the
format's value is bracketed, not just bounded.

**The mechanism, honestly.** The one-step engine books every
backward step at factor 2 (one generation = one doubling of s~). The
windowed engine keeps the E-steps at their exact powers of 2 and
books O-children at the unconditional affine bound s~(Oz) <=
(2/3) s~(z) + (4/3) C1 <= (4/3) s~(z), valid everywhere because
s~ >= 2 C1 universally and tight exactly at that floor. On the
1/64-doubling grid this books an O-edge at position p of a ray at
64p + 27 grid units (4/3 <= 2^(27/64), an exact integer fact
3^64 > 2^101). Every edge gain is positive, so booked heights
strictly increase along the O-forest and the stopped-forest
extraction needs no size-descent boundary machinery -- the structural
reason this rung is unconditional while all finer rungs (below) are
not.

**Honesty: the ladder is data, not claims.** Booking O-children at
(2/3 + 4/(3T)) is valid above the size threshold s~ >= T C1, by
Lemma B's affine bound s~(Oz) <= (2/3) s~(z) + (4/3) C1, and float
search puts the certified rate at ~0.495 (T = 6) rising toward the
exact-(2/3) limit ~0.6055. None of that is claimed: each threshold
rung needs genuine boundary machinery (descending edges reappear),
and the search is floating-point. Only the T = 2 (unconditional) rung
is certified here. The recorded successor spec for a threshold rung
lives as an open door on
[[theory/g2_divergence/bx/L156_wsat_engine_witness/_index|L156]] (the
witness page fencing what the engine hypotheses do NOT entail -- the
adversary side of the same boundary), where its required
witness-vs-hypothesis split is recorded. The 0.44-to-0.605 distance
is carried entirely by the odd-step additive constant -- the same
object isolated elsewhere as sub-alpha C-content (the b1 ladder
context, [[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]]).

**Comparison scope.** L103 is cited for the level-3 tables (re-derived
from scratch by this page's evidence) and as the one-step comparison
object; no step of the present proof consumes L103's theorem. The
floor STATEMENT here eventually dominates the one-step floor
statements at the exponent grade but NOT pointwise: c_w ~ 2^-18.9
(certified > 2^-20) is far below the one-step constant c0_3 ~ 3/10, so at small x/s~(u0)
the one-step floor demands more points. The 27/64 benchmark grade is
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]]'s (a
genuine C-map theorem) -- nothing here consumes it, and the in-class
transport route to it
([[theory/g2_divergence/kl/L102_kl_profile_transport/_index|L102]]) is
dominated by this page's unconditional floor.

**How to verify.** [_proof.md](_proof.md) is the complete argument with
the pinned floor vector in-page (the ceiling witness vector is pinned
in `evidence/main.py`): the ray decomposition
(Lemma R), the booking (Lemma B) with its two integer facts, the
windowed transfer certificate (T3R) and the stopped-forest frontier
extraction for the floor, the selection/witness/tail max-ratio
argument for the ceiling, the placement bigints, and the corollaries
with Lemma GT-gen proved in the appendix. `evidence/main.py`
re-derives the tables from scratch in both gauges, verifies the 36
floor inequalities and the tail-bounded ceiling witness in exact
rationals, checks the booking integers, placement brackets, and
constants, and runs three negative controls.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L130 as the windowed level-3 engine that closes L103's format gap
positively -- the strongest certified BX-grade exponent]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The statement
is the registry-pinned form, unchanged (floor AND ceiling are the
claim; the consequences named in the statement are proved in
_proof.md's corollaries; the ladder values are explicitly excluded).
The search that produced the pinned certificates used floating point;
nothing here relies on it -- every load-bearing inequality is re-verified
exactly from the pinned integers. Dependency note: depends_on lists
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]] (the BX
package the engine's hypotheses instantiate) and
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]] (the engine
lineage's tree floor) -- the claim's own hypotheses, matching the
registry row's
dependency line -- while Corollary 2's consequence sentences
additionally consume
[[theory/g2_divergence/kl/L102_kl_profile_transport/_index|L102]]
(exponent-complete covariance),
[[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100]] (witness
families as cycle certificates), and
[[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]] (S_W compliance),
each cited inline at its point of use; consequence-grade consumption
stays out of the dependency block by the row's own convention.
Author-recorded (tier 0): the retained verification material is a
reviewer harness, kept verbatim under
[[theory/g2_divergence/bx/L130_windowed_level3_engine/evidence/verify/_index|evidence/verify/]]
as a leg without a report, grade or subject revision, so it confers
no tier. This card describes the fresh-context refutation review
that produced it: the review matched the filed statement
clause-for-clause; re-derived the proof by hand (Lemma R ray-root
uniqueness, Lemma B absorption and grid step, the stopped-forest
tilted-weight induction with one grid unit genuinely spent, small-x
window closure, the ceiling max-ratio argument); confirmed both
evidence modes green with four mutation probes convicting red and
fast; and mounted original attacks -- an own-code value-iteration
bracket putting the format threshold inside the claimed bracket both
gauges, an exact adversarial DP minimizing the frontier count over
ALL per-node lift policies (meeting the theorem's demand at all 18
root classes through h_x = 20000), and boundary probes reproducing
the detached-audit correction -- that failed to refute the claim.

## Roadmap

The delivered floor/ceiling bracket and the described scrutiny are
folded into the standing prose. Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The retained
  reviewer harness there is a leg, not a report.
- [ ] Threshold-rung successor (T >= 6; float-scouted rates ~0.495 to ~0.598,
  exact-(2/3) limit ~0.6055) -- needs genuine boundary machinery; spec recorded
  as the open
  [[research/g2_divergence/bx/wsat_engine_witness_l156/doors/threshold_rung_spec/_index|threshold_rung_spec]]
  door on L156.

**Next:**

1. Build the first threshold rung (T = 6) per the L156 door spec:
   boundary machinery for the reappearing descending edges, with the
   required witness-vs-hypothesis split stated.
2. Attack the odd-step additive constant carrying the 0.44-to-0.605
   distance through its sub-alpha C-content isolation (the b1 ladder
   context, [[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]]).
