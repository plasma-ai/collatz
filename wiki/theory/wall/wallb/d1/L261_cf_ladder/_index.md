---
name: theory/wall/wallb/d1/L261_cf_ladder
desc: |
  L261 (CF ladder, kernel-checked): every supercritical parity profile has
  core -c_w/D (D = 3^k - 2^p >= 1), and sustaining it for R blocks costs D x +
  c_w >= 2^{pR} — a profile-uniform floor with chained defect form 2^{L-d} <=
  (D X + c_max)^{d+1}. Subcritical windows with odd points >= 41 are
  quasi-cycles (124/123-rate value cap). The CF ladder of log2 3 (10 certified
  convergents) prices near-periodicity per rung and kills the zero-entropy
  mechanical word per-scale. Proved; map: T, q = 3.
tags: []
sources: []
id: L261
lean: Collatz.L261.claim
statement: |
  Map convention: T(x) = (3x+1)/2 for odd x, x/2 for even x (the
  shared tools package fixes the definitions); the parity word of an
  orbit records the parity BEFORE each step; L3 = log2 3 appears in
  displays only — every committed sign or kill decision is an integer
  power comparison. q = 3 throughout.
  THEOREM B (SUPERCRITICAL POSITIVITY FLOOR — every profile at once).
  Let w0 be ANY parity word of length p with k ones and 3^k > 2^p (a
  supercritical profile), with exact affine constant c_{w0} = sum
  over one-positions j of 3^{(ones strictly after j)} 2^j (following
  w0 maps x to (3^k x + c_{w0})/2^p). Then: (i) SIGN LAW BY FORMULA —
  the periodic core is x_{w0} = c_{w0}/(2^p - 3^k) = -c_{w0}/D with
  D := 3^k - 2^p >= 1 and c_{w0} >= 0: every supercritical core is a
  negative rational with odd denominator dividing D, and every
  subcritical core (3^k < 2^p) is >= 0; the fenced census sign
  theorem is subsumed by the formula, and under the 3n-1 transport
  x <-> -x the supercritical cores are positive exactly on the minus
  sign. (ii) THE FLOOR — every positive integer x whose T-orbit
  realizes w0^R (the word repeated R times, any R >= 1) satisfies
  D x + c_{w0} >= 2^{pR}: sustaining l = pR letters of ANY
  supercritical profile costs 2^l <= D x + c_{w0}, with the
  PROFILE-UNIFORM constants (D, c_{w0}) named for the entire class.
  TIGHTNESS: the minimal witness attains equality exactly when
  (2^{pR} - c_{w0})/D is a POSITIVE integer — divisibility alone is
  not enough (at c_{w0} >= 2^{pR}, e.g. w0 = (0,1,1) at R = 1,
  where D = 1 divides 8 - 10 = -2 and the minimal witness is 6, the
  divisor test can pass with no positive equality witness). At
  (p, k) = (3, 2), w0 = (110): D = 1, c = 5, minimal witness
  x = 2^{3R} - 5 always.
  THEOREM A (CHAINED DEFECT FLOOR — near-periodic lock-in). Fix a
  supercritical profile w0, with constants D and c_max := the
  maximum over rotations of the rotated affine constants. Let a
  positive integral T-orbit window of length L have word W, compare
  W to the periodic extension of w0 at ANY fixed phase, let
  d = #(positions where they differ), and suppose every defect-free
  maximal run's START VALUE is <= X, an integer X >= 1 (window values
  <= X suffices). Then the EXACT integer certificate
  2^{L-d} <= (D X + c_max)^{d+1} holds; equivalently
  d + 1 >= (L - d)/log2(D X + c_max): defects accumulate at
  asymptotic rate >= 1/(log2(D X + c_max) + 1) per step, uniformly
  over the supercritical class. Boundary-truncated runs are
  INCLUDED — prefix rigidity needs neither maximality nor
  completeness of the runs.
  LEMMA QC (QUASI-CYCLE VALUE CAP on the subcritical side). On any
  window of a positive integral T-orbit with all odd points >= 41
  whose density is at-or-below critical (3^O <= 2^N, O = odd
  steps, N = window length): x_{s+N} 123^O <= x_s 124^O — value
  growth on subcritical windows rides only the (124/123)^O stream,
  so with the eta~ stream priced O(log N) on divergent orbits (L63(ii), bare
  id), subcritical-pinched stretches are QUASI-CYCLES with poly(N)
  value growth, and window words of length N >> log2 x_s determine
  the anchor value outright (rigidity). The cap is
  SUBCRITICAL-SIDE ONLY: no unconditional value cap on the H2 face
  exists — the (110)^R word grows exponentially with bounded depth —
  and supercritical-side windows are F2 terrain. The zero-entropy
  mechanical word is subcritical on every prefix by construction, so
  Theorem Z's value-cap hypothesis is the natural regime, not an
  extra assumption. Also recorded here: the independent replay of
  the anchored density floor 2^N 123^O <= x_s 372^O on every window
  with odd points >= 41 (a lock-pinch lane row, bare id).
  THE CF LADDER. CF(L3) = [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, ...] with
  certified convergents 1/1, 2/1, 3/2, 8/5, 19/12, 65/41, 84/53,
  485/306, 1054/665, 24727/15601 (10 terms, each certified by exact
  integer power comparisons; convergents beyond 24727/15601 are NOT
  certified here); the enclosure 84/53 < L3 < 485/306 holds by
  3^53 > 2^84 and 3^306 < 2^485. Convergents alternate around L3;
  the SUPERCRITICAL rungs (word length p = numerator, ones
  k = denominator, 3^k > 2^p) are (1,1) with D = 1, (3,2) with
  D = 1, (19,12) with D = 7153, (84,53) with D = 3^53 - 2^84
  (a 76-bit integer), and (1054,665) with D a 1040-bit integer
  (2^1039.5 < D < 2^1040: bit-length convention on both glosses).
  Rung 0 (all-ones) has
  core -1 and floor x >= 2^R - 1 — the climb anchor family
  x == -1 mod 2^t is rung 0 of this ladder — and rung 1 is the
  (110)/(-5) machinery. At near-critical rungs D is exponentially
  smaller than 3^k, so the floor prices a full p bits per block
  while the profile sits within ~1/(p q') of critical density: the
  ladder prices near-periodicity at every certified scale
  simultaneously.
  THEOREM Z (PER-SCALE KILL OF THE ZERO-ENTROPY ADVERSARY). The
  canonical mechanical word of slope 1/L3 — W(n) = e(n+1) - e(n),
  e(n) = max{j : 3^j <= 2^n}, the extremal zero-entropy schedule
  whose density converges to 1/L3 at the optimal rate — is
  UNREALIZABLE as the window word of any positive integral T-orbit
  whose window values are <= 2^{b0}, at each certified cell
  (kill = some phase violates Theorem A's certificate): b0 = 60 at
  rung (84,53) with L = 600 and at rung (1054,665) with L in
  {2400, 4200, 12000, 18000, 26000}; b0 in {180, 1000} at rung
  (1054,665) with L in {4200, 12000, 18000, 26000}. MECHANISM: at
  the straddling rung the mechanical word is itself near-periodic —
  its defect supply against the rung profile is O(L^2/(p_k p_{k+1}))
  by three-distance telescoping — while Theorem A demands
  >= (L - d)/log2(D 2^{b0} + c) defects from any low-valued positive
  integral realization; the coarse rungs (3,2) and (19,12) never
  bite (the word sits a positive density gap from them, defect
  supply linear in L): the kill genuinely uses the CF structure.
  FENCE (loud): these are PER-SCALE, PER-COMPUTED-RUNG
  certificates only. The all-scale statement ("no integral orbit
  tail realizes any slope-1/L3 mechanical word") is not delivered
  here: it is proved by L362 (bare id), and its values form at every
  scale and intercept (the leg G2'-Z) is carried by L583 (bare id),
  where (R-a) rung availability beyond the certified ladder
  (b0 > 23683) and (R-b) a uniform-intercept timing lemma
  (three-distance) dissolve; no route through irrationality-measure
  bounds is claimed or consumed. Slope exactness matters: intercept
  variation is not absorbed by the phase quantifier (the kill cells
  are for the intercept-zero word; L583 absorbs intercepts by
  factor-set invariance plus the Morse-Hedlund recurrence window,
  at one bit of ceiling), and words at slope != 1/L3 with the same
  zero-entropy structure are a different (easier, density-gap) case.
  SIGN ASYMMETRY. Theorem B reads sign(3^k - 2^p) = -sign(core): the
  positivity floor exists EXACTLY on the supercritical side.
  Subcritical rungs — (8,5) with D' = 2^8 - 3^5 = 13, (65,41),
  (485,306) — have POSITIVE realizers (Christoffel realizer 842/13
  at (8,5); no positivity obstruction), and their sustaining cost is
  instead value-DESCENT at the density-gap rate (3^k/2^p)^R per
  block (witness x_0 = 242 -> x_8 = 233 across one (8,5) block).
  The H2 pinch bounds the density deficit only from above
  (delta_N >= 1/L3 - O(log N/N), L304 (ii)), so H2 words may sit
  above 1/L3 (BL4's (1,1,0)^R at density 2/3, L304 (iii)); its
  subcritical part, approaching 1/L3 from below, is where the floor
  is one-sided.
  SURVIVING FACES, NAMED: (F1) near-critical SUBCRITICAL
  near-periodic words (the sign-asymmetry face: the floor cannot
  read them; their cost is slow descent); (F2) the positive-entropy
  supercritical bulk (no near-periodic structure for Theorem A to
  price); (F3) the all-scale CF condition G2'-Z.
  HONEST SCOPE (loud). G2' is NOT closed. This claim adds: (a) the
  fixed-profile defect floor uniform over the ENTIRE supercritical
  class with named constants (D, c_w); (b) the chained form at every
  value scale; (c) subcritical-pinched stretches are quasi-cycles
  (poly value growth); (d) the zero-entropy extremal adversary dies
  per-scale at every certified scale (60/180/1000 bits) via the CF
  ladder. It kills NONE of F1/F2/F3. Machine caps: sign law all
  words p <= 10 (411 supercritical); floor witnesses 2 <= p <= 6,
  R <= 3, pR <= 24 (114 cases; the theorem itself is proved for all
  p, k, R); run and window legs 43 orbit starts with values to
  ~2^200, window length 400, profiles (110) and a p = 12
  supercritical word; QC windows to N = 300 from starts to 2^80;
  CF 10 terms; Z table W to length 26000, rungs through (1054,665),
  b0 in {60, 180, 1000} — kill cells are certificates for exactly
  those (rung, L, b0) triples, nothing more. [map: T; q = 3
  committed domain]
status: proved
tier: 0
depends_on:
  - L260
created: 2026-07-24T02:00:00Z
updated: 2026-10-07T22:50:10Z
---

# theory/wall/wallb/d1/L261_cf_ladder

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L261_cf_ladder/_proof|_proof]]: Proof of L261 (CF ladder): the sign law by formula and the
profile-uniform floor from rigidity plus odd-denominator
invertibility, tightness with the positivity qualifier, the
chained defect certificate by prefix rigidity over rotations, the
quasi-cycle value cap from the exact window product identity, the
integer-power certification of the CF convergents of log2 3, the
per-cell Theorem-Z kills (supply vs demand at the straddling
rung), and the sign-asymmetry witnesses.

[[theory/wall/wallb/d1/L261_cf_ladder/evidence/_index|evidence/]]: Machine evidence for L261: the sign law on the full p <= 10
census, the floor with tightness-iff at 114 minimal witnesses
(plus the divisor-test hazard exhibits), the chained-certificate
run and window legs to ~2^200, the quasi-cycle cap and
anchored-floor replay, the ten CF convergents by integer power
comparisons, the full per-scale kill table, and the
sign-asymmetry witnesses 842/13 and 242 -> 233. Exact arithmetic
everywhere. Quick ~0.4 s, full ~0.6 s, exit 0 = green.

***

**Significance.** The profile-uniform lift of the fixed-profile schedule theory,
and the instrument that reads it at every scale.
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] proves rigidity, the
supercritical sign theorem, and the defect floor one profile at a time, with the
honesty clause that the wall's pinch tolerates O(log N) defects while the floor
forces Omega(1) per window. This claim replaces the census with a formula (every
supercritical core is -c_w/D by algebra, not enumeration), names the floor's
constants (D, c_w) uniformly for the whole supercritical class, chains the floor
across defects at every value scale (Theorem A's exact integer certificate), and
caps subcritical window values exactly (Lemma QC: quasi-cycles). The
continued-fraction ladder of L3 = log2 3 is the head object: the program's
committed constants are literally its rungs — the climb anchor family x == -1
mod 2^t is rung 0, the (110)/(-5) machinery is rung 1 — and at near-critical
rungs the floor prices a full p bits per block against a density within ~1/(p
q') of critical. Theorem Z turns that price into per-scale kills of the extremal
zero-entropy adversary, and the kill lives exactly at the near-critical rungs:
it genuinely consumes the CF structure, not just supercriticality. The
sign-asymmetry finding is the door-thesis datum sharpened: sign(2^p - 3^k) is
the exact coordinate the floor reads, and the face it cannot see — the
subcritical side, where the H2 pinch's subcritical part lives — is where the
surviving work sits (doors below).

**Conventions.** T-steps throughout; the parity word records the parity BEFORE
each step; supercritical means 3^k > 2^p as an integer comparison (equality is
impossible), and L3 never decides a committed verdict — the CF convergents
themselves are certified by integer power comparisons. Profile constants: c_w is
the affine constant of the word (following w for p steps maps x to (3^k x +
c_w)/2^p), and c_max is the maximum of c over the word's rotations; every
rotation of a supercritical word is supercritical with the SAME D, which is what
lets Theorem A price runs starting at any phase. Christoffel words are the
canonical mechanical words of rational slope k/p with intercept 0; the
mechanical word of Theorem Z is the slope-1/L3 analog, defined exactly by the
integer bracket e(n).

**Scope.** q = 3 is the committed domain. This claim kills none of its three
named faces: F1 (near-critical subcritical near-periodic words), F2 (the
positive-entropy supercritical bulk), F3 (the all-scale leg G2'-Z) — each is a
door below. Two scope boundaries are part of the record because they are
mathematically instructive. First, Lemma QC holds on the SUBCRITICAL side only:
the wall's pinch bounds the density defect from above only, so supercritical
windows are compatible with it, and the (110)^R word already exhibits
exponential value growth with bounded depth — an unconditional value cap on that
face would be false. Second, Theorem B's tightness needs the POSITIVITY
qualifier, not bare divisibility: when c_w >= 2^{pR} (the all-ones word at R =
1, where c_w = D, is the canonical case) the equality point (2^{pR} - c_w)/D is
non-positive, and the divisor test can still pass (w = (0,1,1) at R = 1: D = 1
divides 8 - 10 = -2), so the minimal positive witness sits strictly above the
floor (there x = 6, with D x + c_w = 16). F1 is worked at its own row (L265,
bare id): the bounded-discrepancy subcritical corner is closed on divergent
tails there, leaving the critical line itself and unbounded-discrepancy words
(which merge into F2) as F1's residue. Inputs from other lanes — the one-class
congruence feed, the lock-pinch calibration whose anchored floor is
independently replayed in this claim's evidence, and the residual decomposition
that refines G2'-Z — are cited as bare ids on their own rows; none is a
dependency of the statement.

**Nonsingular-rate consumer, priced blind on arrival.** The certified
rungs have a second consumer: on the inverse-branch affine relation on
(R, Lebesgue) — the orientation-preserving part of
[[research/wall/foundations/no_affine_linearization_l66/leads/sarithmetic_affine_home/_index|the
S-arithmetic affine home]]'s recorded group, generated by x -> 2x and
x -> (2x-1)/3 — the exponent-box-filtered essential return gap inside
EVERY positive-measure set equals min{|a log 2 - b log 3| :
(a,b) != (0,0), |a|,|b| <= N}, which this claim's convergent rungs
compute through the certified range: a quantitative reading of how
slowly the Radon–Nikodym values 2^a 3^b approach 1 in that relation.
The consumption is priced blind on its face: the functional is constant
across positive-measure sets (it distinguishes nothing), its record
thresholds are an artifact of the chosen Z-basis of the slope lattice
and of the Lebesgue representative, and it is twin-blind — the
negation-conjugacy closure on
[[research/wall/foundations/solenoid_grade_blindness_l211/leads/nonsingular_category_twin_blindness/_index|nonsingular_category_twin_blindness]],
extended there from invariants to filtered rates, covers it. See
[[research/spine_potential/no_divergent_orbit_l529/leads/dissipative_skew_product_frame/_index|the
L529 skew-frame lead]] for the identification's full record and its
closure.

**Area frame.** [[theory/wall/_index|The wall chapter's sign separator at
profile-uniform strength: sign(2^p - 3^k) is exactly the coordinate the chained
floor reads, and the subcritical face the floor cannot see — where the
twin-tolerant pinch lives — is graded honestly as the surviving residue, one
door per face]].

**Standing.** Proved (see [_proof.md](_proof.md)); kernel-checked and recorded
by its author (tier 0). The declaration named in the `lean:` field exists in
the Lean corpus: the packaged 17-conjunct claim delivered under
lean/Collatz/Wall/L261_CfLadderFloors/ (statement in `Statement.lean` with named
part defs, fidelity pins in `Fidelity.lean`), passing the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). This card describes
a non-author statement audit that found the declaration to render the whole
statement faithfully; no record of that audit (revision, scope, verdict, grade)
is retained in this repository, so the kernel proof does not lift the card
above author-recorded (as of 2026-09-17 the card read tier 2 on its own
assertion). This page's own evidence is the fresh integer harness below.
Disclosed delivery
scope, fidelity-preserving: the Lean Theorem-Z leg is the FULL 14-CELL kill
table, conjoined as named defs in `theoremZ` with per-cell proof provenance
(kernel-certified vs derived by the cell statement's two monotonicities)
disclosed in `Cells.lean` and `Fidelity.lean`; the enclosure 84/53 < L3 <
485/306 is delivered as an analytic conjunct on Mathlib's logb, grounded by the
same integer-power certificates; the package imports the L260 kernel package,
and Lemma QC's OL2 product-identity engine is revived in-namespace from the
archived corpus's retired amortization shell, consumed in PROOFS only (no shell
declaration is referenced by any statement); in-file witnesses include the (8,5)
subcritical descent pair (242 across one block, 5106 across two) and the
mechanical word to 4200 letters verified against an independent recomputation.
Described scrutiny, none of it with a retained record (revision, paths, scope,
verdict, grade), so none of it confers a tier: an independent verification (23
checks, own machinery) returned refutation failed with profile-uniformity
PROVED rather than sampled and the near-critical scoping verified load-bearing;
the L260 citation was disclosed-not-used in that verification, so this claim's
dependency on L260 rests on this page's own consumption (T1 rigidity in Theorem
B's proof), not on inherited verdicts. An adversarial adjudication that
returned NOT REFUTED with three display and fidelity concerns confirmed and
folded in left its legs A/B retained runnable under
[[theory/wall/wallb/d1/L261_cf_ladder/evidence/verify/_index|evidence/verify/]]
as reviewer legs, without a report or grade. The consumed premise L260 reads
tier 0 in the live ledger. The open faces F1, F2, and the re-scoped G2'-Z are
the doors below. On 2026-10-07 the statement's Theorem Z FENCE was corrected
from "is the named open leg G2'-Z, refined into (R-a) ... plus (R-b) ..." to
"is not delivered here: it is proved by L362 (bare id), and its values form at
every scale and intercept (the leg G2'-Z) is carried by L583 (bare id), where
(R-a) ... and (R-b) ... dissolve", and its aside from "intercept variation is
absorbed by the phase quantifier" to "is not absorbed by the phase quantifier"
(L583 absorbs intercepts by factor-set invariance plus the Morse-Hedlund
recurrence window, at one bit of ceiling), per the g2z_all_scale door's scope
repair and prose correction and the L362 and L583 statements (L362 THEOREM;
L583 THEOREM U); _proof.md's Theorem Z closing sentence was corrected to match
on the same date. Also on 2026-10-07 the statement's machine cap for the floor
witnesses was corrected from "p <= 6" to "2 <= p <= 6", the range of the 114
cases the evidence counts (all 39 supercritical words with p <= 6 would give
117).
Also on 2026-10-07 the statement's Theorem A, Lemma QC and Theorem Z were
restricted from "integral" T-orbits to "positive integral" ones (Theorem A also
with X >= 1), as Theorem B(ii)'s proof needs and `Statement.lean` states
(`chainedDefectFloor` and the `zKill` cells with 1 <= x, `qcValueCap` over the
naturals): on negative orbits Theorem A fails (the cycle -5 -> -7 -> -10 at w0 =
(110), L = 6, d = 0, X = 1 gives 64 > 11) and Lemma QC fails (-8 -> -1 in three
even steps); _proof.md's run lemma and Theorem Z cells were corrected to match
on the same date, and the MECHANISM's "low-valued integral realization" reads
"positive integral". Also on 2026-10-07 the statement's tightness example was
corrected from "the all-ones word at R = 1 where c_{w0} = D" to "w0 = (0,1,1) at
R = 1" (for p >= 2 the all-ones D does not divide 2^p - D, so the divisor test
fails there; _proof.md Theorem B "Tightness"), and Theorem A's rate gloss from
"at rate >= 1/log2(D X)" to "at asymptotic rate >= 1/(log2(D X + c_max) + 1)",
the rate its certificate d + 1 >= (L - d)/log2(D X + c_max) gives; _proof.md's
gloss was corrected to match. Also on 2026-10-07 the intercept aside's
"factor-set invariance plus linear recurrence" was corrected to "factor-set
invariance plus the Morse-Hedlund recurrence window": L583 THEOREM U consumes
the exact recurrence window (Morse-Hedlund 1940, (11.2)), which is linear only
under bounded partial quotients, not known for L3. Also on 2026-10-07 the
statement's SIGN ASYMMETRY sentence was corrected from "The H2 pinch approaches
1/L3 FROM BELOW — the subcritical side — so that word class lives exactly where
the floor is one-sided" to "The H2 pinch bounds the density deficit only from
above ... its subcritical part, approaching 1/L3 from below, is where the floor
is one-sided": L304 (ii) bounds eps_N = 1/L3 - delta_N <= O(log N/N) from above
only, and L304 (iii)'s BL4 word realizes H2's shape at density 2/3 > 1/L3;
_proof.md's sign-asymmetry sentence, the Significance and Next item 2 were
corrected to match.

## Roadmap

- [x] Proved and kernel-checked: the packaged 17-conjunct Lean claim (full
  14-cell Theorem-Z kill table included) passes the axiom audit. The described
  scrutiny -- a non-author statement audit, an independent verification (23
  checks) that returned refutation failed with profile-uniformity proved rather
  than sampled, and an adversarial adjudication whose legs A/B are retained
  under `evidence/verify/` -- left no retained record.
- [ ] Tier 2 needs, beside the kernel proof `Collatz.L261.claim`, a retained
  record under `evidence/verify/` of an independent whole-statement fidelity
  audit (subject revision, paths, verdict) graded by a separate grader, with
  the clean-checkout Lean gate run by a non-author at promotion. Tier 1 needs
  a report of an independent fresh-context refutation review with the same
  identity and a grade, with L260 reading tier at least 1 at filing (it reads
  tier 0 in the live ledger); the retained reviewer legs are legs, not a
  report.
- [x] The incompressibility/Kraft ledger route is walled pre-spawn by three
  pre-registered legs
  ([[research/wall/wallb/d1/cf_ladder_l261/doors/incompressibility_ledger/_index|incompressibility_ledger]]).
- [ ] F1, the sign-asymmetry face —
  [[research/wall/wallb/d1/cf_ladder_l261/doors/subcritical_face/_index|subcritical_face]]:
  residue after the run-ledger round is the critical line itself plus
  unbounded-discrepancy words.
- [ ] F2, the positive-entropy supercritical bulk —
  [[research/wall/wallb/d1/cf_ladder_l261/doors/entropic_bulk/_index|entropic_bulk]].
- [ ] F3 = G2'-Z, re-scoped to the values form —
  [[research/wall/wallb/d1/cf_ladder_l261/doors/g2z_all_scale/_index|g2z_all_scale]]:
  the tail-level sentence is proved at tier 0 by L362 (bare id), and the values
  form is carried at every scale and intercept by L583 (bare id, tier 0), where
  (R-a) and (R-b) are dissolved, not proved; refinement only remains. The
  statement's Theorem Z fence and its intercept aside were corrected to this
  reading on 2026-10-07 (Standing).

**Next:**
1. G2'-Z needs refinement only: the three-distance timing route serves a
   sharper single-window statement, not the values form, and is pursued only
   with that goal named. An irrationality measure for L3 serves only upper
   bounds on partial-quotient growth — the door records the re-scoped fence.
2. Attack F1 where the H2 pinch's subcritical part lives: price slow descent
   against the ledger a divergent orbit must balance, or read the critical line
   directly — this claim's floor contributes constants, not the mechanism.
3. F2 needs profile-free word statistics (bulk counting over the entropy class)
   — the same target L260's aperiodic-bulk door names; treat the two doors as
   one program.

## Research

Approaches and exploratory work concerning L261 are collected in
[[research/wall/wallb/d1/cf_ladder_l261/_index|its research collection]].
