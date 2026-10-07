---
name: theory/wall/wallb/d1/L293_manufacture_funnel
desc: |
  L293 (the manufacture funnel): arrival-mass storage on any pd
  pair — defer sum, count floor, density floor (realized tight),
  odd-anchor mass chain 36 SigV >= mu_int - 24 r_even — the
  lower-sum dual of OL1's 2/3 cap; mass-road storage with the
  corrected-mass dichotomy; the deep-horn threshold; the two-horn
  funnel: every divergent tail manufactures germ(-1) arrival
  structure at unbounded score or walks the D3 = 0 coast horn,
  whose depth lives in the second currency v_2(x). Proved; map: T,
  q = 3.
tags: []
sources: []
id: L293
statement: |
  q = 3 throughout; no general-q claim. T is the 2-branch map
  T(x) = (3x+1)/2 for odd x, x/2 for even x (the shared tools
  package fixes the definitions); v(x) = v_2(x+1) is germ(-1)
  depth; D3(x) = max_{k>=0} (3 v(T^k(x)) - 2k), attained under the
  certified stopping rule 3^3 < 2^5; x is pd iff D3(x) = 3 v(x);
  Phi(x) = x^24 2^{5 D3(x)}, so 24 R_A1 = log2 Phi identically for
  the door-1 candidate R_A1 = log2 x + (5/24) D3(x). A DIP SEGMENT
  is a window (a, b*] from a pd anchor a to the forward argmin b*
  of Phi over pd times >= a, with Phi(x_{b*}) < Phi(x_a); its
  sub-critical mass is mu = 24(n - O L3) with n = b* - a, O = odd
  steps in [a, b*), L3 = log2 3, and mu <= mu_int := 24(n - O)
  since L3 > 1. Consumed inputs, cited: RL-defer(b) and RL1 (L265),
  OL0/OL1 (L241), the M2 identity and M3 strengthening (L304,
  re-derived where consumed), the dip machinery DL2/DL3/DL3c
  (L291), the three-roads trichotomy TR/TR-c (L292), MF via DL2
  (L266). Then:
  LEMMA AS (ARRIVAL-MASS STORAGE): for pd times a < b on ANY
  T-orbit, with n = b - a, r = #pd times in (a, b] split
  r_odd/r_even by parity, O = odd steps in [a, b), and SigV = sum
  of v(x_p) over pd times p in (a, b], all in integer form:
  (i) DEFER SUM 3 SigV >= 2(n - r); (ii) COUNT FLOOR
  SigV >= r_odd; (iii) DENSITY FLOOR 5 SigV >= 2n - 2 r_even,
  realized TIGHT in vivo (min slack 0); (iv) MASS STORAGE, a odd:
  r_odd <= O and 36 SigV >= 24(n - r) >= mu_int - 24 r_even
  >= mu - 24 r_even; clean forms at r_even = 0: 5 SigV >= 2n and
  36 SigV >= mu. Even anchors carry the +1-slack forms
  r_odd <= O + 1 and 24(n - r) >= mu_int - 24 r_even - 24.
  Reading: (iii) is the lower-sum DUAL of OL1's cap — between pd
  times endpoint depth GROWTH is capped at 2/3 per step while
  interior depth SUM is floored at 2/5 per step minus the
  degeneracy term.
  LEMMA AS0 (EVEN-PD DEGENERACY, REALIZED): a pd time at an even
  point has v = 0, D3 = 0, and zero preceding inter-pd gap
  (RL-defer forces 3*0 >= 2g). The r_even terms are exactly this
  degeneracy's price and cannot be dropped: an adjacent even-pd
  chain has n = r, SigV = 0, and the battery realizes 148 even pd
  times, every one with v = 0, D3 = 0, zero preceding gap.
  THEOREM R2F (MASS ROAD: ARRIVAL STORAGE OR COAST): per
  odd-anchor dip segment, SigV >= (mu - 24 r_even)/36; hence on
  any sequence of dip segments of unbounded mass, EITHER the
  corrected masses mu_i - 24 r_even,i are unbounded and interior
  arrival mass is forced unbounded (few deep arrivals or many
  shallow ones, both germ(-1) manufacture), OR the correction eats
  the mass — 24 r_even,i >= mu_i - sup(corrected) -> infinity —
  and the segments carry unboundedly many D3 = 0 coast points
  (AS0). The dichotomy is not removable: mu -> infinity alone does
  NOT force unbounded storage (coast zones 2^j y with D3(y) small
  realize r_even ~ j with ZERO storage). REFUTATION OF THE NAIVE
  CASCADE JOIN: dip segments are DESCENT windows —
  Delta R_A1 < 0 across (a, b*] by 24 R_A1 = log2 Phi — so "the
  mass road implies the depth-growth-horn hypothesis of L242's
  dichotomy" is FALSE by the objects themselves; the storage
  inequality is the exact join, and any cascade connection is
  interpretive only.
  COROLLARY AS-c (CAPPED-DEPTH ARRIVAL FREQUENCY): if every pd
  time in (a, b] has v <= C then r(3C + 2) >= 2n — pd arrivals
  recur at frequency >= 2/(3C + 2) on depth-capped stretches; no
  parity hypothesis.
  LEMMA R1F (FREQUENCY-ROAD EVENTS ARE ARRIVAL STATEMENTS): both
  DL2 event types are germ(-1) arrival manufacture via RL1: type-1
  (a pd time of depth > S) is one arrival of depth > S; type-2 (a
  parity-word factor of alpha-excess > S on length ell) carries
  aggregate arrival mass — each maximal 1-run of full length rho
  meeting the factor is entered at germ depth EXACTLY rho >= its
  overlap, so the entry-depth sum over runs meeting the factor
  is > alpha ell + S.
  LEMMA R1F-d (DEEP-HORN THRESHOLD): if every 1-run meeting a
  factor has in-factor length <= S then (S+1) ones <= S(ell + 1),
  hence excess <= S whenever alpha >= S/(S+1). Contrapositive: for
  S <= alpha/(1 - alpha), every excess-S factor CONTAINS a run of
  length > S — small-size frequency-road events are FORCED DEEP;
  only at S > alpha/(1 - alpha) does the many-shallow aggregate
  mode open. At alpha = 53/100 the threshold is 53/47 (S = 1
  forced deep, S >= 2 aggregate possible); at the wall
  alpha -> 39168/62539 it is 39168/23371 < 2 (S = 1 still forced
  deep). The aggregate mode is REALIZED: the 39-bit member walking
  (1,1,0)^13 exactly has max run 2 and full-word excess > 4 at
  alpha = 53/100 — a type-2 event carried entirely by shallow
  arrivals.
  R3F (DEPTH ROAD IS MANUFACTURE DIRECTLY, packaging): unbounded
  launch-depth anchors are arrivals by definition (launch depth
  = v); the trichotomy's pigeonhole supplies per-level witnesses;
  the family eng(t, 1) = 2^t * 3 - 1 realizes launch depth exactly
  t (finite grid, calibration only).
  THEOREM FN (THE MANUFACTURE FUNNEL, two horns): let a divergent
  T-orbit be given, s0 past its last point < 41, rational
  alpha < 39168/62539, and define the MANUFACTURE SCORE of a
  window W as MS_alpha(W) = max(max-factor-excess_alpha of the
  parity word on W, Sig_{pd p in W} v(x_p)). Then AT LEAST ONE of:
  (FN-i) for EVERY M >= 1 there are cofinally many pd times a
  carrying a window W_a with MS_alpha(W_a) > M, with per-road
  window forms: R1 (dip profile bounded by B) -> from every pd
  anchor, W_a = [a, a + G_B(M)] with G_B(M) = m_B + floor(3M/2)
  + 1 explicit, or W_a = [a, k'] scored by its settlement depth
  v(x_{k'}) > M; R2 -> the dip segment (a, b*] with score
  >= (mu - 24 r_even)/36; R3 -> the anchor itself (score
  >= v(x_a)); OR
  (FN-ii) THE COAST HORN: there are cofinally many pd times s with
  D3(x_s) = 0, each imposing the exact forward arrival cap
  3 v(x_{s+k}) <= 2k for ALL k >= 0 (definitional, D3 the forward
  sup). Coast points are EVEN (odd points have D3 >= 3v >= 3),
  they chain (AS0 zero-gap), and the depth they sit atop lives in
  the SECOND 2-adic currency v_2(x) (equivalently v_2(3x'+1) at
  the odd point x' climbing into the coast), NOT in
  germ(-1) = v_2(x+1): the lane's storage currency provably does
  not read it (SigV = 0 on coast chains).
  WHAT IS NOT CLAIMED (load-bearing): (1) NO unrealizability —
  the G1/G2' walls stand untouched; FN says every divergent tail
  carries the score demand, not that no orbit can pay it. (2) The
  roads are NOT exclusive and NO road is claimed realized by a
  divergent orbit; witness families are finite engineered grids —
  calibration of the lemma logic, never divergence evidence.
  (3) NO single-functional form beyond the MS max is claimed, and
  NO uniform window size across roads exists (the G4/fd-deferral
  impossibility, L265's terrain, cited on the theorem). (4) FN's
  horns are NOT exclusive and NO kill is claimed on the coast
  horn; the second-tower reading is INTERPRETIVE beyond the proved
  evenness + chaining + cap. (5) AS(iv)'s clean form needs the
  odd-anchor hypothesis and r_even = 0; the general forms carry
  the degeneracy terms (AS0 is realized data). (6) The battery is
  convergent prefixes plus engineered members; pd-pair enumeration
  is windowed; in-vivo counts are the author-battery figures, and
  no independent verification of them is recorded.
  (7) q = 3 committed domain throughout. Every quantitative leg is
  machine-checked in exact integer arithmetic by this claim's
  evidence [map: T, q = 3]
status: proved
tier: 0
depends_on: [L241, L265, L266, L291, L292]
created: 2026-07-24T01:10:00Z
updated: 2026-10-07T20:09:34Z
---

# theory/wall/wallb/d1/L293_manufacture_funnel

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L293_manufacture_funnel/_proof|_proof]]: Proof of L293 (the manufacture funnel): Lemma AS by summing
RL-defer over the inter-pd gap partition plus an injection at the
odd anchor; AS0 by parity arithmetic; R2F by AS(iv) on the
segment plus the arithmetic dichotomy of the correction term,
with the naive-join refutation by the M2 identity's sign; AS-c by
substitution; R1F by the RL1 entry-depth identity; R1F-d by a
two-line counting argument; FN by assembling the trichotomy's
three roads through the translations.

[[theory/wall/wallb/d1/L293_manufacture_funnel/evidence/_index|evidence/]]: Machine evidence for L293: the four AS inequalities at every
battery pd pair ((iii) tight, slack 0), AS0 with the coast cap
at all 148 even pds, the storage chain and descent arithmetic on
all 1,031 dip segments, the dichotomy necessity probe, the RL1
translation with the aggregate bound, the threshold counting
step, and the per-road funnel scores. 20 checks, exact integer
arithmetic; quick ~1 s, full ~2 s, exit 0 = green.

***

**Significance.** The funnel round of the F2 face program (the chain
runs L266, L291, L292, then this claim, then L294, L295, L296, and
onward to L298, L307, L322). The three-roads trichotomy of L292
leaves G1 as three separately-worded demands on a divergent tail; this
claim converts each road into a QUANTIFIED germ(-1) arrival demand
inside the lane's own committed machinery, so G1 becomes one
realizability question with exact demand profiles. The conversion
instrument is Lemma AS: RL-defer summed over the inter-pd gap
partition floors the interior arrival mass of any pd pair from below —
the lower-sum dual of OL1's upper cap in
[[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]] (growth capped at
2/3 per step, sum floored at 2/5 per step): the pair brackets the
arrival economy from both sides. The funnel theorem FN then says every
divergent tail either manufactures arrival structure at unbounded
score on one of three explicit window forms, or keeps re-entering
D3 = 0 coast states whose entire forward arrival profile is
(2/3)-slope-capped from the re-entry point. Naming the coast horn — a
SECOND 2-adic tower, v_2(x) rather than v_2(x+1), which the lane's
storage currency provably does not read — is this claim's finding; the
horn's rigidity theory is the coast pin
([[theory/wall/wallb/d1/L294_coast_pin/_index|L294]], the next round of the
chain).

**Conventions.** T is the 2-branch map; step counts are T-steps and
never comparable across maps. pd, D3, and the certified stopping rule
are exactly those of [[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]];
evaluators fail loud at their cap, never returning a cap artifact.
Phi(x) = x^24 2^{5 D3(x)} makes every R_A1 comparison an exact integer
comparison (24 R_A1 = log2 Phi identically — the M2 identity, L304's
terrain, re-derived where consumed). Dip segments run from a pd anchor
to the forward argmin of Phi over pd times at or after it, earliest
argmin on ties. Excess walks as scaled integers
(q * ones - p * len at alpha = p/q); mass chains via
mu_int = 24(n - O); no floats anywhere.

**Scope.** q = 3, integral T-orbits, committed domain of the door-1
program. The consumed committed objects — RL-defer(b), RL1, and the
G4 witness (L265); OL0/OL1 (L241); the dip ledger DL1-DL3c (L291);
the trichotomy TR/TR-c (L292); the DL2 event machinery (L266, L291);
the M2 identity and M3 strengthening (L304) — are cited, not
re-proved; FN's proof consumes TR-c's roads as given. L261's
per-scale value caps, L242's dichotomy, and the arrival-atlas terrain
are cited interpretively in the funnel reading only and carry no
proof weight here. Witness families (the G4 deferral witness, the
eng(t, 1) grid to t = 64, the 250-letter DEEPTOP stretch, the 39-bit
(1,1,0)^13 member) are finite engineered grids with caps stated on
every evidence block.

**The repaired dichotomy (instructive).** The natural first reading
of R2F — unbounded segment mass forces unbounded interior arrival
mass — is FALSE, and the failure mechanism is worth keeping: the
storage floor (mu - 24 r_even)/36 carries an additive correction that
unbounded mu does not survive, because coast zones 2^j y with D3(y)
small realize r_even ~ j with zero storage — the correction can eat
the mass. The sound conclusion is the split whose second horn is
exactly the coast horn: either the corrected masses are unbounded
(storage forced), or unboundedly many D3 = 0 coast points accumulate.
The same probe family (2^{j+2} coast chains at j = 8, 16, 32) is kept
armed in the evidence as the necessity exhibit: the dichotomy is the
correct form, not a defensive weakening. Two further boundary facts
sharpened the statement against its first-written form: the even-pd
degeneracy is realized in vivo (148 battery instances, upgrading AS0
from remark to lemma — the r_even terms are load-bearing data, not
formal caution), and the deep-runs-only expectation on engineered
stretches is wrong in general — the shallow-aggregate mode of R1F-d
is genuinely open above the threshold and realized by the (1,1,0)^13
member, so the two-sided threshold statement is the honest form.

**Area frame.** [[theory/wall/_index|The wall chapter's funneling of graded
demands: the trichotomy's three separately-worded roads become one
quantified arrival-manufacture question, and the genuinely new dead-end
shape the conversion exposes — the coast horn's second 2-adic currency,
which the lane's storage provably does not read — is named as terrain
rather than papered over]].

**Standing.** Proved (see [_proof.md](_proof.md)); every displayed
inequality and constant is exercised by this claim folder's evidence
in exact integer arithmetic — the four AS inequalities at every
battery pd pair with (iii) realized tight, AS0 with the coast-horn
cap at every realized even pd, the storage chain and descent
arithmetic on every realized dip segment, the RL1 translation with
the aggregate bound, the threshold counting step with the exhaustive
excess-1 check, and the per-road funnel scores on the witness grids.
The open faces are doors: the coast horn's realizability (the
residual face the chain's later rounds narrow) and the score horn's
realizability against the standing per-scale walls; the uniform-window
approach is walled. On 2026-10-07 the statement's item (6) was corrected:
it had pointed to independent verification coverage on the evidence page,
which records none; and the proof's remark that S = 1 stays forced deep
was scoped to alpha >= 1/2, the range R1F-d gives it. On 2026-10-07
the proof's R1F-d algebra was corrected from "= S + ell (S - (S+1)
alpha)/(S + 1)" to "= S/(S + 1) + ell (S - (S+1) alpha)/(S + 1)", the
bound excess <= S unchanged; and on 2026-10-07 `depends_on` was
completed from [] to [L241, L265, L266, L291, L292], the claims whose
results the proof consumes as cited (L304's M2 and M3 planks are
re-derived in place and stay out).

## Roadmap

- [x] Proved as stated: Lemma AS (with (iii) realized tight), AS0
  on all 148 even pds, R2F with the corrected-mass dichotomy, AS-c,
  R1F/R1F-d with both threshold modes realized, and the funnel
  theorem FN, all machine-checked in exact integer arithmetic (20
  checks; quick ~1 s, full ~2 s, exit 0).
- [x] Tier 0, author-recorded; the repaired dichotomy (the false
  first reading of R2F, the necessity probe kept armed) and both
  boundary sharpenings are carried as instructive content.
- [x] The uniform-window approach is walled by the fd-deferral impossibility
  ([[research/wall/wallb/d1/manufacture_funnel_l293/doors/uniform_score_window/_index|uniform_score_window]]);
  the MS max-form with per-road windows is the honest unification.
- [ ] Coast-horn realizability —
  [[research/wall/wallb/d1/manufacture_funnel_l293/doors/coast_horn_realizability/_index|coast_horn_realizability]]:
  the second 2-adic currency, which SigV provably does not read.
- [ ] Score-horn realizability —
  [[research/wall/wallb/d1/manufacture_funnel_l293/doors/score_horn_realizability/_index|score_horn_realizability]]:
  unbounded manufacture score against the standing per-scale walls.

**Next:**
1. Work the coast horn through the chain's rigidity rounds (the
   coast pin L294 onward): convert the second currency v_2(x) into
   the first, or read the coast's own re-certification structure —
   those rounds narrow the face to bounded-storage coasting without
   closing it.
2. On the score horn, attack one road's demand profile at unbounded
   scale: the deep mode is forced below R1F-d's threshold
   (S <= alpha/(1 - alpha)), so the frequency road at small S is
   the sharpest single target.

## Research

Approaches and exploratory work concerning L293 are collected in
[[research/wall/wallb/d1/manufacture_funnel_l293/_index|its research collection]].
