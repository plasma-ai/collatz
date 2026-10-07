---
name: theory/g2_divergence/b1/L190_b_floor_theta3
desc: |
  L190 (B-floor at theta_3 = 149/256): if B is nonempty then there
  is an odd m in S_V with N_B(x) >= c_3 (x/(3m+1))^(149/256) for all
  real x >= 3m+1, c_3 an explicit certified rational (~3.087e-5) --
  L104's two-line Step 4' with the ladder rung L148 substituted for
  L52; exponent rises 27/64 -> 149/256. Exponent-complete
  calibration, never a wall separator (L102). Proved; map: C.
tags: []
sources: []
id: L190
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
  c_3 = 1441224530791897 / 46687012164942079588
  (an explicit certified absolute rational, ~3.087e-5).
  If B is nonempty, then there exists an odd m in S_V (necessarily
  m > V) such that, with m' := 3m + 1:
  (i) 3 does not divide m', and m' in B with m' > 3V;
  (ii) Pred(m') is a subset of B;
  (iii) for every real x >= m':
  N_B(x) >= P_{m'}(x) >= c_3 (x/(3m+1))^(149/256).
  Same statement shape as L81 (theta, c) = (9/40, 1/4) and L104
  (27/64, c_* ~ 3.7372e-3), now at (149/256, c_3): all constants
  absolute; no averaging, no density input, no exceptional set.
  [map: C; sigma_T enters only through the definition of S_V]
status: proved
tier: 0
depends_on:
  - L9
  - L81
  - L104
  - L148
  - L102
created: 2026-07-23T21:41:19Z
updated: 2026-10-07T20:22:46Z
---

# theory/g2_divergence/b1/L190_b_floor_theta3

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L190_b_floor_theta3/_proof|_proof]]: Proof of L190 (B-floor at theta_3 = 149/256): L81's floor-agnostic
mod-3 bridge consumed verbatim, then the two-line counting
consumption of the k = 3 ladder rung (L148) at the even root
3m + 1 -- L104's Step 4' re-run one rung up, with the load-bearing
interface check that the consumed floor's quantifiers cover even
roots.

[[theory/g2_divergence/b1/L190_b_floor_theta3/evidence/_index|evidence/]]: Machine evidence for L190: the exact c_3 pin with certified
decimal enclosure, the provenance identity (c_3 c_max)^256 2^3576
<= 3^149 tying c_3 to L148's Step F certificate, exponent
ordering, the two crossover brackets involving 149/256, the
pointwise-max ladder at sample scales, bridge hygiene, the
end-to-end floor battery at even roots m' = 3m+1 (arrival-point
reduction, real-x resolution), and the sterile-root control. 19
checks, exact arithmetic, no floats.

***

**Significance.** The third rung of the certified B-floor ladder: a
nonempty bad set forces predecessor mass at exponent
149/256 = 0.58203125, up from
[[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]]'s 27/64 =
0.421875 (the template whose Step 4' this claim re-runs at the higher
rung). The engine is the same two-force composition as the whole
family: [[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81]]'s
floor-agnostic mod-3 bridge produces a fertile even root m' = 3m + 1
inside B (the witness m and B's closure structure entering, as at
every rung, through
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]]'s orbit-minimum
bridge and verified floor), and the root-uniform predecessor floor at
theta_3 --
[[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]], the consumed
counting rung -- prices its predecessor set from below.

**Crossover honesty (the ladder is pointwise, the headline is
exponent-grade).** All the floors of the family hold simultaneously;
with t = x/(3m+1) the pointwise-max ladder switches at
integer-certified brackets (machine leg): 9/40 -> 27/64 at
t ~ 1.87e9; 27/64 -> 149/256 at t in (1.0e13, 1.1e13); 9/40 ->
149/256 at t in (8e10, 9e10). This claim dominates the prior ladder
pointwise for t beyond ~1.1e13 and is stronger at exponent grade
unconditionally (the gap widens as a positive power); its constant
c_3 ~ 3.087e-5 is the rung certificate's price (vs c_* ~ 3.7372e-3
one rung down).

**Comparison with the literature-grade floor.** The x^0.84 floor of
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83]] (the
Krasikov-Lagarias route) is asymptotically stronger but carries an
ineffective single-root threshold; this claim is fully certified with
explicit constant and explicit threshold (x >= 3m+1) from in-corpus
machinery end to end. Complementary, not competing.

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
specific constant VALUE is outside the corollary. L148's floor is
exactly such a uniform-theta floor (theta in (0, 1], K = 1), so the
wall transports this claim verbatim: the theta-value alone cannot
separate genuine dynamics from relabeled fakes. This claim is
exponent-complete CALIBRATION -- a quantitative waypoint, never wall
progress; its value is the floor itself, not sign or integrality
consumption.

**Uniformity discipline.** 149/256 and c_3 are L148's absolute
constants, uniform in the root by that page's quantifiers (an
exact-rational Perron-type certificate over the mod-27 class system,
not an extrapolation from finitely many roots). The family parameter
enters only through the explicit (x/m')^(149/256) scaling; no
finite-instance input anywhere in the chain. The consumed rung's
face discipline is recorded on L148's own pages: its engine is
upper-face-only in its SL consumption, and L81's bridge consumes no
SL face at all.

**How to verify.** [_proof.md](_proof.md) is the complete composition:
the bridge steps cited at L81, the interface check that L148's
quantifiers cover the even root m' = 3m + 1 (load-bearing: m' is
even), and the two-line counting consumption. `evidence/main.py`
pins c_3 exactly with a certified decimal enclosure, re-verifies the
provenance identity tying c_3 to L148's Step F display, certifies
the exponent ordering and the crossover brackets, checks the
pointwise-max ladder at sample scales, re-checks the bridge
congruence and the trivial cycle, exercises the floor end-to-end at
real-x resolution on a battery of even roots m' = 3m + 1, and runs
the sterile control (the 3-does-not-divide hypothesis is
load-bearing at this exponent).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L190 as the ladder-grade restatement of the strongest certified
theta_3 bad-set floor]].

**Standing.** Proved by the composition in [_proof.md](_proof.md): the
bridge is consumed verbatim from L81, the counting rung from L148 at
its stated interface, and the join is L104's two-line Step 4', which
L81's _proof.md Remark 1 (the floor-agnostic bridge) authorizes for
any root-uniform floor with these quantifiers. The claim is
recorded by its author (tier 0). This card describes a fresh-context
refutation review that matched the filed statement to the registry
row clause-for-clause (c_3 digit-exact, the L102 Corollary-2 wall
rider verified VERBATIM against the filed L102 text with the
exponent-complete-calibration conclusion carried); hostile-read both
interfaces (L81's bridge re-derived, L148's quantifiers covering the
even bridge root explicitly); confirmed both evidence modes green
with the provenance identity re-derived from L148's Step F and
mutation probes convicting boundary-exact (a 1-ulp c_3 bump goes
red); and mounted original attacks (an independent c_3 tightness
enclosure with relative gap 1.94e-17, exact crossover points inside
the claimed brackets, the vacuity boundary, and a 50-root sparse
battery) that failed to refute the claim. The floor battery's
never-binds note: the primary battery verifies arrival mechanics and
even-root coverage below the floor's bite threshold (demand < 1
until x/m' ~ 5.6e7 -- the bite lives with L148); the review's
harness, retained (verbatim except for one declared `--quick` gate)
under
[[theory/g2_divergence/b1/L190_b_floor_theta3/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, certifies that threshold two-sided. That harness
carries no report or grade; no record of the review (subject
paths and date, verdict, grade) is retained, so it confers no
tier. The L105 Cap-2 non-impact of record is carried in
[_proof.md](_proof.md) Remark 3. On 2026-10-07 the authorization of the
Step 4' substitution was re-cited from L104's Remark 1 to L81's
_proof.md Remark 1, where the floor-agnostic bridge is stated.

## Roadmap

Nothing mathematical is open: the two-line Step 4' composition is
complete at its rung with the described scrutiny and the L102 wall
rider folded into the standing prose, and L81's _proof.md Remark 1
authorizes the same move for any future rung. Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming its
  subject paths, date and verdict, graded by a separate grader.
  The review described in Standing has none; its retained harness is
  a leg, not a report.
