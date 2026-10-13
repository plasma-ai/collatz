---
name: theory/g2_divergence/b1/L191_b_floor_theta4
desc: |
  L191 (B-floor at theta_4 = 41/64): if B is nonempty then there is
  an odd m in S_V with N_B(x) >= c_4 (x/(3m+1))^(41/64) for all real
  x >= 3m+1, c_4 an explicit certified rational (~1.0614e-12) -- a
  nonempty bad set forces near-x^0.64 growth, the strongest
  certified in-corpus B-floor at exponent grade; L104's two-line
  Step 4' with the k = 4 ladder rung (L149) substituted.
  Exponent-complete calibration, never a wall separator (L102).
  Proved; map: C.
tags: []
sources: []
id: L191
statement: |
  Charter map C on Z_{>=1}: C(n) = n/2 for even n, C(n) = 3n + 1
  for odd n; T the shortcut map (T(n) = n/2 for even n,
  (3n + 1)/2 for odd n). Let
  B = {n in Z_{>=1} : the C-orbit of n never contains 1}, V = 2^68
  (the verified convergence floor of L9(b)), sigma_T(n) the least
  k >= 1 with T^k(n) < n (infinity if none),
  S_V = {m > V : sigma_T(m) = infinity}, and
  N_B(x) = #(B cap [1, x]). For y in Z_{>=1} let
  Pred(y) = {n in Z_{>=1} : C^k(n) = y for some k >= 0} (k = 0
  allowed) and P_y(x) = #(Pred(y) cap [1, x]). Let
  c_4 = 236623599 / 222935164968095780060
  (an explicit certified absolute rational, ~1.0614e-12).
  If B is nonempty, then there exists an odd m in S_V (necessarily
  m > V) such that, with m' := 3m + 1:
  (i) 3 does not divide m', and m' in B with m' > 3V;
  (ii) Pred(m') is a subset of B;
  (iii) for every real x >= m':
  N_B(x) >= P_{m'}(x) >= c_4 (x/(3m+1))^(41/64).
  Same statement shape as L81 (theta, c) = (9/40, 1/4), L104
  (27/64, c_*), and L190 (149/256, c_3), now at (41/64, c_4): all
  constants absolute; no averaging, no density input, no
  exceptional set. [map: C; sigma_T enters only through the
  definition of S_V]
status: proved
tier: 0
depends_on:
  - L9
  - L81
  - L104
  - L149
  - L102
created: 2026-07-23T21:41:19Z
updated: 2026-10-07T20:07:39Z
---

# theory/g2_divergence/b1/L191_b_floor_theta4

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L191_b_floor_theta4/_proof|_proof]]: Proof of L191 (B-floor at theta_4 = 41/64): L81's floor-agnostic
mod-3 bridge consumed verbatim, then the two-line counting
consumption of the k = 4 ladder rung (L149) at the even root
3m + 1 -- L104's Step 4' re-run at the top certified rung, with
the load-bearing interface check that the consumed floor's
quantifiers cover even roots.

[[theory/g2_divergence/b1/L191_b_floor_theta4/evidence/_index|evidence/]]: Machine evidence for L191: the exact c_4 pin with certified
decimal enclosure, the provenance identity (c_4 c_max)^64 2^2460
<= 3^41 tying c_4 to the k = 4 rung's Step-F certificate, the
full exponent ordering, both crossover brackets (149/256 -> 41/64
in (1e127, 1e128); 9/40 -> 41/64 in (2e27, 3e27)), the four-floor
pointwise-max ladder, bridge hygiene, the end-to-end floor
battery at even roots, and the sterile control at depth 2^100.
20 checks, exact arithmetic, no floats.

***

**Significance.** The fourth rung of the certified B-floor ladder and
the strongest certified in-corpus B-floor at EXPONENT grade: a
nonempty bad set forces near-x^0.64 predecessor growth
(41/64 = 0.640625, vs 149/256 = 0.58203125 at
[[theory/g2_divergence/b1/L190_b_floor_theta3/_index|L190]] and
27/64 = 0.421875 at
[[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]], the
template whose Step 4' this claim re-runs). The engine is unchanged:
[[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81]]'s
floor-agnostic mod-3 bridge produces a fertile even root m' = 3m + 1
inside B (the witness m and B's closure structure entering, as at
every rung, through
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]]'s orbit-minimum
bridge and verified floor), and the k = 4 root-uniform predecessor
floor at theta_4 --
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]], the consumed
counting rung -- prices its predecessor set from below.
Budget phrasing of the headline, both facts stated and neither traded
for the other: the exponent grade rises to 41/64; POINTWISE this
floor's small constant defers dominance to astronomical scales.

**Crossover honesty (the recomputed ladder).** All four family floors
hold simultaneously; with t = x/(3m+1), exact integer-certified
brackets (machine leg): this floor overtakes 9/40 at t in
(2e27, 3e27), and overtakes L190's 149/256 floor only at t in
(1e127, 1e128) -- the pointwise-max ladder runs 9/40 (t < ~1.87e9)
-> 27/64 (to ~1.0-1.1e13) -> 149/256 (to ~1e127-1e128) -> 41/64
(beyond). So this claim is the strongest at exponent grade
unconditionally, and the pointwise-dominant floor only at
astronomical scales. The constant decay along the ladder is the rung
certificates' price: c_4 ~ 1.0614e-12 vs c_3 ~ 3.087e-5.

**Comparison with the literature-grade floor.** The x^0.84 floor of
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83]] (the
Krasikov-Lagarias route) is asymptotically stronger but carries an
ineffective single-root threshold; this claim is fully certified,
effective (threshold x >= 3m+1), unconditional given B nonempty, from
in-corpus machinery end to end. Complementary, not competing.

**Honesty: the covariance wall -- calibration, never separation.**
[[theory/g2_divergence/kl/L102_kl_profile_transport/_index|L102]] (the
exponent-complete relabeling-covariance wall, whose Corollary 2 this
paragraph quotes) proves: no proof mechanism whose input from
backward-tree counting is a uniform-theta floor KL(theta, c) at unit
roots -- for ANY exponent theta in (0, 1], any constant, any K = 1
threshold, in either map form -- can distinguish the genuine system
from class-A members with bad sets of lower density >= 1 - 1/(2m):
every such input holds verbatim (same theta) in the witness. Scope
clause: the covariance is of the input CLASS {KL(theta, c) : c > 0}
-- the transported constant degrades, so a mechanism consuming a
specific constant VALUE is outside the corollary. The k = 4 rung's
floor is exactly such a uniform-theta floor (theta in (0, 1],
K = 1), so the wall transports this claim verbatim: the theta-value
alone cannot separate genuine dynamics from relabeled fakes.
Near-x^0.64 growth of a hypothetical bad set is a quantitative
milestone; it consumes nothing of the sign/integrality wall. This
claim is exponent-complete CALIBRATION -- a waypoint, never wall
progress.

**Uniformity discipline.** 41/64 and c_4 are the k = 4 rung's
absolute constants, uniform in the root by that claim's quantifiers
(an exact-rational Perron-type certificate over a mod-81 class
system with min-over-lifts at mod 243, not an extrapolation from
finitely many roots). The family parameter enters only through the
explicit (x/m')^(41/64) scaling; no finite-instance input anywhere
in the chain. The rung family's face discipline holds at k = 4 as at
k = 3: the engine's SL consumption is upper-face-only, and L81's
bridge consumes no SL face at all.

**How to verify.** [_proof.md](_proof.md) is the complete composition:
the bridge steps cited at L81, the interface check that the k = 4
rung's quantifiers cover the even root m' = 3m + 1 (load-bearing: m'
is even), and the two-line counting consumption. `evidence/main.py`
pins c_4 exactly with a certified decimal enclosure, re-verifies the
provenance identity tying c_4 to the rung's certified Step-F data,
certifies the full exponent ordering and both crossover brackets,
checks the four-floor pointwise-max ladder at nine sample scales,
re-checks the bridge congruence and the trivial cycle, exercises the
floor end-to-end at real-x resolution on a battery of even roots
m' = 3m + 1, and runs the sterile control at the depth where this
floor's teeth engage (x = 3 * 2^100).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L191 as the ladder-grade restatement of the strongest certified
theta_4 bad-set floor -- the area's top certified exponent]].

**Standing.** Proved by the composition in [_proof.md](_proof.md): the
bridge is consumed verbatim from L81, the counting rung from
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]] at its stated
interface, and the join is L104's two-line Step 4', which L81's
floor-agnostic bridge (L81 _proof.md, Remark 1) admits for every rung
with the same quantifiers; on 2026-10-07 that attribution was
corrected from L104's Remark 1, which compares L104 with L81 and
licenses no further rung. Author-recorded
(tier 0): no independent verification record (subject revision,
paths, verdict, grade) is retained under `evidence/verify/`; what is
retained there is the reviewer's harness, described below. This card
describes a fresh-context refutation review that matched the filed
statement to the registry row clause-for-clause (c_4 digit-exact,
the full crossover-honesty ladder carried exactly, the
exponent-grade-vs-pointwise budget phrasing untraded, the L102
Corollary-2 wall rider verified verbatim); hostile-read both
interfaces (L149's filed statement covering exactly what Step 4'
consumes, its upper-face-only discipline verified on its home page);
confirmed both evidence modes green with the provenance identity
re-derived and mutation probes convicting boundary-exact in the
sharp direction; and mounted original attacks (an independent c_4
tightness enclosure with relative gap ~6.5e-14, exact crossover
points t* = 2.397e127 and 2.298e27 inside the claimed brackets, and
the vacuity boundary t ~ 4.9e18) that failed to refute the claim.
Same never-binds note as L190 (the floor's bite lives with L149);
the review's harness is retained (verbatim except for one declared
`--quick` gate) under
[[theory/g2_divergence/b1/L191_b_floor_theta4/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.
The L105 Cap-2 non-impact of record is carried in
[_proof.md](_proof.md) Remark 3. Provenance note, recorded here per
the old record: the pre-mint re-grep found nothing through L186
stating a B-floor above 27/64 -- these mints are the first
above-27/64 B-floors in the corpus line.

## Roadmap

Nothing mathematical is open: the strongest certified in-corpus B-floor at
exponent grade, the described scrutiny and the L102 wall rider are folded into
the standing prose; any rung above 41/64 would lift it by the same
pre-authorized Step 4' -- the counting ladder's k >= 5 tail is fenced at
[[research/g2_divergence/b1/kl_ladder_rung4_l149/doors/rung_five_and_the_fence/_index|L149's
rung_five_and_the_fence door]] in its truncated congruence-cover format, and
[[research/g2_divergence/b1/b_floor_theta4_l191/leads/tree_search_fence_bypass/_index|the
tree_search_fence_bypass lead]] records the one candidate rung mechanism
outside that format. Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none; the retained reviewer harness there is
  a leg, not a report.

## Research

Approaches and exploratory work concerning L191 are collected in
[[research/g2_divergence/b1/b_floor_theta4_l191/_index|its research collection]].
