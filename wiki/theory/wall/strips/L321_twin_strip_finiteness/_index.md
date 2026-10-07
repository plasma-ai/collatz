---
name: theory/wall/strips/L321_twin_strip_finiteness
desc: |
  L321 (twin-strip finiteness): on 3n-1 every orbit exits every
  centered B-strip within the explicit linear horizon
  k < (485/102) 2^B x_0 + B, by ledger positivity alone; general odd
  q >= 3 verbatim (k < q Lq 2^B x_0 + B; certified display constants
  at q in {3, 5, 9}). The two-sided near-critical (pinch) face is
  +1-only: on 3n+1 the same ledger aids the value and no cap
  mechanism exists. Twin cycles comply by off-critical drift.
  Proved; map: the signed shortcut twins T_s.
tags: []
sources: []
id: L321
statement: |
  Map convention: for s in {+1, -1} let T_s act on positive integers
  by T_s(x) = (3x + s)/2 for odd x, x/2 for even x (T_+ is the
  shortcut Collatz map T, T_- its 3n-1 twin; the shared tools
  package fixes the definitions, with the generalized odd step
  (qx + s)/2 for odd q >= 3 written T_{q,s}). The parity word of the
  orbit of x_0 is w_k = x_k mod 2; O_k = #{j < k : w_j = 1};
  L3 = log2 3; delta_k = O_k L3 - k. The centered B-strip is
  STRIP(B) = {words with |delta_k| <= B for all k}, decided exactly:
  for rational B = p/q_0 the strip test at time k is the integer
  comparison 2^{q_0 k - p} <= 3^{q_0 O_k} <= 2^{q_0 k + p} (the
  q = 3 test; at general odd q the middle term is q^{q_0 O_k},
  delta taken with Lq = log2 q, as clause (iii) states). Strips
  are width-monotone: STRIP(B) is contained in STRIP(B') for
  B <= B', so the integer-width theorem below caps rides of every
  centered strip of any width.
  (i) LAMBDA LEDGER (both signs, general q, exact). Every
  T_{q,s}-orbit from x_0 >= 1 satisfies, for all k,
  x_k = (q^{O_k} x_0 + s c_k)/2^k with
  c_k = sum_{j<k, w_j=1} q^{O_k - O_j - 1} 2^j >= 0; equivalently
  x_k = (q^{O_k}/2^k)(x_0 + s Lambda_k) with
  Lambda_k = c_k/q^{O_k} = sum_{j<k, w_j=1} 2^j/q^{O_j+1} a
  nonnegative, nondecreasing rational stream fed only at odd steps,
  the increment at odd time j being (1/q) 2^{-delta_j} exactly
  (delta taken with Lq = log2 q).
  (ii) TWIN STRIP FINITENESS. Let B >= 1 be an integer and let
  x_0 >= 1 have its T_--word in STRIP(B) up to time k. Then
  x_0 > Lambda_k >= O_k 2^{-B}/3 >= (k - B)/(3 L3 2^B), hence
  k < 3 L3 2^B x_0 + B < (485/102) 2^B x_0 + B. Every 3n-1 orbit
  exits every centered B-strip within an explicit horizon LINEAR in
  x_0, by ledger positivity alone. The constant is certified by the
  integer comparison 3^306 < 2^485 (L3 < 485/306, so
  3 L3 < 485/102).
  (iii) GENERAL q. For every odd q >= 3 the same proof gives, for
  T_{q,-}-words in STRIP(B) (strip test on q^{O_k}: for B = p/q_0,
  2^{q_0 k - p} <= q^{q_0 O_k} <= 2^{q_0 k + p}) up to time k:
  k < q Lq 2^B x_0 + B with Lq = log2 q. Certified display
  constants, fenced to the machine-run q in {3, 5, 9}:
  3 L3 < 485/102, L5 < 137/59 (by 5^59 < 2^137), and
  L9 = 2 L3 < 485/153 (by the same 3^306 < 2^485 certificate).
  (iv) THE PINCH FACE IS +1-ONLY. On T_+ the ledger reads
  x_k = (3^{O_k}/2^k)(x_0 + Lambda_k): positivity asserts
  x_0 + Lambda_k > 0, which is vacuous, and the cap mechanism of
  (ii) does not exist on this sign. The vacuity is realized: a plus
  orbit holds Lambda_k > x_0 while in-strip (x_0 = 1 at k = 5,
  B = 2) — the event (ii) forbids on the twin — and in exhaustive
  twin scans (odd x_0 < 4001 at B in {1, 2}; odd x_0 < 2^14 at
  (q, B) in {(3, 2), (5, 2), (9, 3)}) no in-strip point ever
  reaches Lambda_k >= x_0. In the same windows the twin's survival
  maxima obey every cap (119 at x_0 = 67 for q = 3, 29 at
  x_0 = 5557 for q = 5, 31 at x_0 = 13129 for q = 9) while the plus
  sign rides uncapped (52 at 11691, 275 at 27, 30 at 15719; the
  q = 5 plus survivor 275 against the twin's window maximum 29 is
  the sign-split exhibit).
  (v) TWIN-CYCLE COMPLIANCE. Twin cycles do not contradict the cap:
  their words drift off-critical. The C5 cycle (5 -> 7 -> 10 -> 5,
  word (110)) drifts +2 L3 - 3 per period (density 2/3), positive
  by 3^2 > 2^3; the 17-cycle drifts +7 L3 - 11 = +0.0947... per
  period (density 7/11), positive by the razor-thin margin
  3^7 = 2187 > 2048 = 2^11 — which is why x_0 = 67 rides STRIP(2)
  for 119 steps, the longest twin ride in the exhaustive window.
  Its exit at k = 120 is word-exit (the strip test fails on the
  upper side while the value is alive), not value death.
status: proved
tier: 0
depends_on: []
created: 2026-07-24T03:20:00Z
updated: 2026-10-07T22:43:31Z
---

# theory/wall/strips/L321_twin_strip_finiteness

[[theory/wall/strips/_index|..]]

[[theory/wall/strips/L321_twin_strip_finiteness/_proof|_proof]]: Proof of L321 (twin-strip finiteness): the Lambda ledger by
induction; the cap by positivity against the two sign-free strip
legs (per-increment floor and lower edge) with the certified
constant chain 3^306 < 2^485 => 3 L3 < 485/102; the general-q form
verbatim; the +1 vacuity with the realized Lambda > x_0 witness;
the off-critical drift of periodic words and the twin-cycle
compliance exhibits.

[[theory/wall/strips/L321_twin_strip_finiteness/evidence/_index|evidence/]]: Machine evidence for L321: the integer certificates behind every
display constant, the Lambda ledger identity on random 40-bit
orbits (q in {3, 5, 9}, both signs), both squeeze legs at every
in-strip prefix time (105,938 on the plus side), the exhaustive
and windowed twin cap scans with pinned maxima and zero
violations, the cycle-compliance and word-exit mechanics, the
plus-side Lambda > x_0 witness at (1, 5), width monotonicity, and
negative controls. Quick ~0.2 s, full ~0.3 s; exit 0 = green.

***

**Significance.** One of the wall's headline theorems, and the exact statement
of where the two signs first separate below the cycle layer. The centered strips
are the bottom shells of the near-critical pinch: words pinned to the critical
line O_k L3 = k within a fixed width, the terrain any divergence argument must
cross if it pins density at the critical rate. The theorem is a kill ON the twin
that provably FAILS to transport to +1 — the mirror orientation of the wall's
usual discipline, in which +1-side kills fail on the twin — and the failure is
priced at a single point: the ledger of (i) holds for both signs, the two strip
legs of the squeeze never read the sign, and the sign of the additive stream is
consumed exactly once, at the direction of Lambda against the value. On 3n-1 the
stream works against x_0 and positivity collides with the strip's forced
accumulation; on 3n+1 the stream aids the value and the only committed value
floor on this face (positivity itself) is structurally mute. Any strip-face
floor on +1 must therefore read sign data at unbounded germ scales — the
obligation carried by the
[[research/wall/strips/twin_strip_finiteness_l321/doors/missing_floor/_index|missing_floor]]
door. In the wall's map the strip face sits beside schedule rigidity (L260) and
the CF ladder (L261), which price the periodic and near-periodic strata of the
same terrain; the strip language itself is sign-blind, and its width
stratification (with L320's width 2B, twice this page's B: finite language for
2B < L3, a mechanical/Sturmian boundary stratum at 2B = L3, positive entropy
above) is context here, carrying no claim weight on this page — it is filed as
[[theory/wall/strips/L320_pinch_width_classification/_index|L320]]. Beyond the word
level, the boundary stratum's fate is the z lane's:
[[theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362 closes the width-L3
mechanical stratum at tail level — no integral orbit tail realizes any
slope-1/L3 mechanical word, both signs, every intercept]] — and the
pinch_pipeline door's stated reopening condition, an effective irrationality
measure for L3, is met in-corpus by
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's EIM(14.3, 360, 1)]];
the door carries the re-pricing and the routing of the surviving residue.

**Conventions.** The signed shortcut twins T_s and their
generalizations T_{q,s} as in the statement; the shared tools
package fixes the step definitions (odd step (qx + s)/2, even step
x/2). Words are forward orbit parity words from x_0 with w_k the
parity of x_k; the strip is centered (phase delta_0 = 0). All strip
membership decisions, caps, and floors are exact integer
comparisons; L3 and Lq appear in displays only, every committed
inequality being certified by an integer power comparison. B is a
positive integer throughout the theorem; the exact rational strip
test in the statement fixes what STRIP(B) means for any rational
width, and width monotonicity carries the cap to every width (a ride
of STRIP(B') is a ride of STRIP(ceil(B'))).

**Scope.** Scale-honest: constant-width strips are the bottom shells
of the pinch hierarchy, whose full width grows like O(log N); the
theorem does not claim the wider face dies if constant widths die.
The +1-only clause (iv) is the vacuity of the cap MECHANISM on the
plus sign, realized by the Lambda_k > x_0 witness and the uncapped
plus scans — it is NOT a claim that some positive integer's +1 word
rides a strip forever. Whether one does is precisely the open
missing-floor problem; the finite scans are calibration, and a
capped "not found" is a fence datum, never nonexistence. The
survival scans behind clause (iv) carry a step-cap fence (3000
steps): the scanner reports min(true survival, cap), so a truncated
ride would surface AS the cap value and break the pinned-maxima
equalities — the fence never binds, and every pinned maximum is the
true maximum of its stated window (re-proved by an uncapped
second-route scan; see evidence/verify/). The
general-q clause (iii) is a theorem for every odd q >= 3, but
display constants are printed only where machine-certified
(q in {3, 5, 9}); no enclosure for any other q is asserted. The
twin-cycle clause (v) fences the cap against the only candidate
counterexamples with periodic words: their off-critical drift is
exactly why no such word rides forever.

**Area frame.** [[theory/wall/_index|The wall chapter frames twin-strip
finiteness as one of the wall's headline sign-split bricks: ledger
positivity caps every 3n-1 strip ride within a linear horizon, the
+1 face has no cap mechanism, and the missing +1 floor is the
face's open residue]].

**Standing.** Proved (see [_proof.md](_proof.md)): the ledger by induction on
the orbit, the cap by one positivity line against two sign-free strip
inequalities, the constant by the certified chain 3^306 < 2^485, the general-q
form verbatim, the +1 vacuity by the realized witness, the compliance clause by
the drift certificates 3^2 > 2^3 and 3^7 > 2^11. Machine evidence green in quick
and full modes, exact integers throughout: the integer certificates, the ledger
identity on random 40-bit orbits at q in {3, 5, 9} on both signs, both squeeze
legs at every in-strip prefix time, the exhaustive and windowed twin cap scans
with their pinned maxima and zero violations, the plus-side witness and its
twin-side absence, the cycle drift and word-exit mechanics, width monotonicity,
and a negative control on a poisoned survival claim. Author-recorded (tier 0).
The two second-route legs retained under
[[theory/wall/strips/L321_twin_strip_finiteness/evidence/verify/_index|evidence/verify/]]
(the uncapped scans that re-prove every pinned survival maximum as a true
maximum, and the literal reading of the rational strip test that convicted a
base-3 hardwiring defect at q = 5, since repaired in the statement) were written
during an adversarial adjudication of an earlier text of this statement, which
that page describes as returning NOT REFUTED with those two findings; no report,
subject revision or grade of that adjudication is retained, and the repaired
statement was never the subject of a retained report, so the legs confer no
tier. The
[[research/wall/strips/twin_strip_finiteness_l321/doors/pinch_pipeline/_index|pinch_pipeline]]
door records the walled route through periodic-core structure; the missing_floor
door carries the face's open problem.

## Roadmap

- [x] Proved, author-recorded: the Lambda ledger, the twin cap with the
  certified chain 3^306 < 2^485, the general-q form (certified
  display constants at q in {3, 5, 9}), the +1 vacuity witness, and
  twin-cycle compliance, on [_proof.md](_proof.md).
- [x] Machine evidence green in quick and full modes; the pinned
  survival maxima re-proved by the uncapped second-route scan
  (evidence/verify/).
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review of the current
  statement naming its subject revision, paths and verdict, graded by a
  separate grader. The adjudication described there returned NOT REFUTED
  on an earlier text of the statement and left no report, subject
  revision or grade; its two legs are retained second-route checks, not
  a report.
- [x] The periodic-core pipeline is walled — the pinch class contains no
  periodic cores:
  [[research/wall/strips/twin_strip_finiteness_l321/doors/pinch_pipeline/_index|pinch_pipeline]].
- [ ] The +1-side floor — no committed instrument bounds how long an integer's
  3n+1 word rides a centered strip:
  [[research/wall/strips/twin_strip_finiteness_l321/doors/missing_floor/_index|missing_floor]].

**Next:**
1. Attack the missing floor at its weakest useful form
   (r_min(L, B) -> infinity for some width): the door's obligation
   inventory prices the entry — any such floor must read sign data
   at unbounded germ scales.
2. Revisit the walled pipeline: its stated reopening condition —
   an effective irrationality measure for L3, aimed at the
   width-L3 mechanical stratum rather than periodic cores — is met
   in-corpus by
   [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's
   EIM(14.3, 360, 1)]], with the stratum's tail-level closure at
   [[theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]] and the
   effective per-scale face at
   [[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|L441]]
   and
   [[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363]];
   the door re-prices what the fired measure buys (availability
   arithmetic, never the CF-growth lower-bound clause) and records
   the all-scale values form as carried at tier 0 by
   [[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]],
   so what the all-scale rigidification still costs is a verified
   grade for L583.

## Research

Approaches and exploratory work concerning L321 are collected in
[[research/wall/strips/twin_strip_finiteness_l321/_index|its research collection]].
