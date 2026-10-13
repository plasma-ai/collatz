---
name: theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem
desc: |
  L441 (the CF lock's partial closing theorem): at the aligned phase
  the canonical parity schedule agrees with the rung comparator on
  the zero window [1, h'-2], with quadratic defect bound
  2(L+1)^2/(hh') + 4(L+1)/h' + 2; the demand D q' < 2^h holds in
  integer form; and Theorem L kills the canonical word at every
  value scale b0 <= 23683 on the certified ladder, boundary exact.
  The residual is named exactly: availability beyond the ladder
  (R-a) and the uniform-intercept timing lemma (R-b). Proved.
tags: []
sources: []
id: L441
statement: |
  Conventions: L3 = log2 3 and beta = 1/L3 in (0,1), irrational
  (2^a != 3^b for positive integers by parity); e(n) = floor(n beta)
  = max{j : 3^j <= 2^n}; the canonical mechanical word is W(n) =
  e(n+1) - e(n) (the zero-entropy parity schedule: subcritical on
  every prefix by construction). The certified ladder is the ten
  continued-fraction convergents h/q of L3: 1/1, 2/1, 3/2, 8/5,
  19/12, 65/41, 84/53, 485/306, 1054/665, 24727/15601; nothing
  beyond the tenth is certified here. A rung (h, q) is supercritical
  iff 3^q > 2^h; (h', q') is the next convergent; D = |3^q - 2^h|.
  The aligned mid-cell comparator of a rung is M(n) =
  floor((2q(n+1) + s)/(2h)) - floor((2qn + s)/(2h)), s = -1 at a
  supercritical rung, +1 at a subcritical one (a rotation of the
  rung's Christoffel profile); for a binary word w of length h with
  q ones at positions j_0 < ... < j_{q-1}, the word constant is
  c_w = sum_i 3^{q-1-i} 2^{j_i} (the affine constant of the T-side
  pricing: following w maps x to (3^q x + c_w)/2^h), and c_max(h,q)
  is the maximum of c_w over the h rotations of the rung profile.
  Then: (LEMMA S, supply at the aligned phase) at every consecutive
  certified pair with (h, q) supercritical: W(n) = M(n) for every n
  in [1, h'-2], and the single disagreement in [0, h'-2] is the
  boundary letter n = 0 (W(0) = 0, M(0) = 1); at every consecutive
  certified pair with (h, q) subcritical: W(n) = M(n) for every n in
  [0, h'-2] (realized first defect exactly at n = h + h' - 1 at all
  four certified subcritical rungs with certified successors); and
  at a supercritical rung, for every L >= 1 the defect count d(L) =
  #{n in [0, L) : W(n) != M(n)} satisfies d(L) <= 2(L+1)^2/(h h') +
  4(L+1)/h' + 2 (integer form d(L) h h' <= 2(L+1)^2 + 4(L+1) h +
  2 h h'; named constants (2, 4, 2); alignment is load-bearing --
  the anti-aligned phase realizes defects at linear rate). (LEMMA D,
  demand in integer form) at every consecutive certified pair,
  D q' < 2^h; consequently bits(D) <= h - floor(log2 q'), and every
  length-h word with q ones has c_w < 2^{h-q} 3^q, so at a
  supercritical rung bits(c_w) <= 2h - q + 1 uniformly over
  rotations. (THEOREM L, canonical kill at every certified scale)
  let (h, q) be a certified supercritical rung with certified
  successor, and for b0 >= 1 set L := bits(D 2^{b0} + c_max) + 2. If
  L <= h' - 2, then no integral T-orbit whose value entering the
  window is <= 2^{b0} (run-start form; all window values <= 2^{b0}
  suffices) realizes the canonical word's shifted window W[1 : L).
  Instantiated: rung (1054, 665) serves EVERY b0 <= 23683 (exact
  per-scale sweep, no monotonicity shortcut; rung (84, 53) serves
  the small scales redundantly); at b0 = 23683 the criterion holds
  with equality (L = 24725 = h' - 2), and b0 = 23684 exits the
  certified window -- the largest scale served by the certified
  ladder is exactly 23683. (RESIDUAL, certified-open, named exactly)
  (R-a) availability beyond the ladder: for b0 > 23683 the same
  proof kills b0 iff some supercritical rung satisfies h' - 2 >=
  bits(D 2^{b0} + c_max) + 2, with recorded sufficient form h' >=
  max(h + b0 + 6 - floor(log2 q'), 2h - q + 6); the CF recursion
  h_{k+1} - h_k >= h_{k-1} serves the first term for every b0, the
  second term holds at the certified supercritical rungs (19,12),
  (84,53), (1054,665), fails at the toy rung (3,2), and is forced by
  no in-tree statement at uncertified rungs -- C_canon for all b0 is
  exactly open, an explicit CF-growth condition on L3. (R-b) the
  uniform-intercept timing lemma: for every gamma in [0,1) and every
  certified supercritical rung, some rotation of the rung profile
  has defect count <= F0 + 2(L+1)^2/(h h') on [0, L) against
  W_gamma(n) = floor((n+1) beta + gamma) - floor(n beta + gamma),
  with an absolute F0; if (R-b) holds, the same mechanism, with the
  pin at the (R-b) count d = floor(F0 + 2(L+1)^2/(h h')), kills
  every W_gamma -- all intercepts, hence all orbit tails -- at every
  scale b0 for which some window length L satisfies 2^{L-d} >
  (D 2^{b0} + c_max)^{d+1} (all window values <= 2^{b0}). [map: T
  (shortcut), orbits priced through parity words in the affine
  convention stated in-statement; the word-level clauses are exact
  integer combinatorics of the CF ladder of log2 3]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T01:05:00Z
updated: 2026-10-07T22:42:53Z
---

# theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem

[[theory/g2_divergence/z/_index|..]]

[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_proof|_proof]]: Proof of L441: the Diophantine spine from the certified ladder's
determinant and straddle certificates alone; Lemma S by the
mismatch criterion at the half-integer-shifted lattice (zero
window, then the quadratic defect count by residue families);
Lemma D by the chord/tangent bound |2^t - 1| <= |t|; Theorem L by
the zero window feeding the wall's chained defect floor at zero
defects; and the exact residual (R-a)/(R-b) derivations.

[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence/_index|evidence/]]: Machine evidence for L441: from-scratch ladder derivation with the
Diophantine spine, both zero windows exhaustively, the quadratic
bound on a grid with its realized tightness pin, alignment and
constant controls, the 12-cell intercept battery, the demand at
all nine pairs, kill-rung rotation-constant data via an
incremental recurrence, and Theorem L's 14 kill rows, exact
boundary, and full 23683-scale sweep under both the recorded and
repaired constants. Exact integers; no floats.

***

**Significance.** The all-scale continued-fraction lock on divergent
schedules asks whether the zero-entropy face of the divergence
problem -- orbits walking the canonical slope-beta parity schedule --
can be killed at every value scale. This claim is the lane's partial
closing theorem: it proves the supply lemma at the aligned phase
(the canonical word IS the rung comparator on a window as long as
the next convergent), proves the demand lemma in exact integer form,
and composes them through the wall's chained defect floor into
Theorem L, a kill of the canonical word at every value scale
b0 <= 23683 on the certified ladder -- against the three isolated
per-scale cells (b0 = 60/180/1000) previously committed, and with a
two-line mechanism: zero window + defect floor at zero defects. What
it does NOT close is named exactly, as two residual statements:
(R-a) rung availability beyond the certified ladder (a genuine
CF-growth condition on L3) and (R-b) the uniform-intercept timing
lemma (the full mechanical family, all intercepts). These were the
lock's two open doors on this face; the values form at every scale and
every intercept is carried by
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
(proved, tier 0), which dissolves both rather than proving them, as
L261's
[[research/wall/wallb/d1/cf_ladder_l261/doors/g2z_all_scale/_index|g2z_all_scale]]
door records.

**Provenance (census).** This claim was minted from the lock's face
audit: its content stood as an inline verdict on the audit page --
the face's partial closing theorem -- load-bearing for the splice
program (the composed closure's M1 leg names these lemmas as its
missing package), and is filed here as its own row rather than
folded into the audit's carrier claim.

**Statement repairs (explicit, vs the statement of record).** Two
repairs, both named in [_proof.md](_proof.md) section 3: (1) the
recorded kill criterion ran the demand with c_mid, the phase-0
aligned rotation's constant, while the walked window starts at phase
1; the criterion here uses c_max, matching the committed uniform
form of the consumed defect floor at any fixed phase. The repair is
conservative: all fourteen recorded kill rows re-verify under c_max,
the sweep bound b0 <= 23683 is unchanged, and the boundary still
exits. (2) The recorded boundary prose quoted L = 24728 at
b0 = 23684; the exact value is 24726 (conclusion unchanged). In
addition, the recorded per-scale coverage rode monotonicity between
table points; the evidence here verifies the full sweep b0 = 1 ..
23683 one scale at a time.

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained: the Diophantine spine from the ladder's determinant
and straddle certificates alone (no continued-fraction theory
imported); Lemma S by the mismatch criterion -- the comparator's
orbit is a half-integer-shifted lattice, so a disagreement forces
the drift accumulation |eps_n| + |delta| over the lattice gap
1/(2h), giving the zero window, and residue-family counting gives
the quadratic bound; Lemma D by the chord/tangent bound
|2^t - 1| <= |t|; Theorem L by feeding the zero window to the
wall's chained defect floor at d = 0 (supplier registry id
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]]) and reading the bits
contradiction.
`evidence/main.py` re-verifies everything in exact integer
arithmetic: the spine, both zero windows, the quadratic bound on a
grid with its realized tightness pin, the two-sided controls, the
demand at all nine pairs, the rotation-constant data at both kill
rungs, all fourteen kill rows under both the recorded and repaired
constants, the exact full sweep to 23683, and the loud boundary.

**Fences.** Theorem L is exactly the CANONICAL core: gamma = 0, the
zero-entropy schedule itself. Nothing here proves the full-family
timing lemma (R-b) or availability beyond the ladder (R-a) -- those
are this claim's doors, not its theorem. The wall's chained defect
floor and sign law are consumed at their committed supplier rows
(registry ids [[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]],
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]]), never restated;
the ten-term ladder cap
binds every clause. The subcritical zero window (S2) is proved on
[0, h'-2]; the realized first defect at h + h' - 1 is a machine
fact recorded for sharpness, not a proved general position.

**The same word in models_computation.** The canonical word is not
this lane's private object: it drives the survival cluster's never-dip
counts letter for letter.
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47, the
survival Sturmian cocycle, whose clause (i) driving word s_{j+1} =
nu_3(j+1) - nu_3(j) -- the characteristic Sturmian word of slope
log_3 2 -- equals W(j) at m = 3]] generates the never-dipped
residue-class counts from exactly this parity schedule, and
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497
maintains a parallel certified ladder on the word -- the breakpoint
partition of the circle whose interval blocks cover its every window,
certified at window length 512]] where this claim's ladder is the ten
CF convergents of L3. Same-object navigation only: neither lane
consumes the other, and no standing moves across the identification.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L441 as the partial closing theorem of its z lane: the CF-lock killing
the canonical word at every certified value scale, with the residual
named exactly]].

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence green in
quick and full modes, exact integers throughout, floats nowhere. The
composed-closure program prices this claim as its M1 leg: the sibling budget
claim [[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363]]
(rotation-constant budget, A = 3 strict) supplies the constants side, and with
both in hand the canonical-core composed closure is conditional on
registry-grade verification of this claim's lemma package on the certified
ladder -- M1 is the general-consecutive-pair package, and this claim proves
Lemma S and Lemma D only at the ten certified convergent pairs, so beyond
the ladder M1 rests on L583 (tier 0) instead -- see
[[research/g2_divergence/z/rotation_constant_budget_l363/doors/m1_general_pair_debt/_index|L363's
m1_general_pair_debt door]] for the consumption shape. The verified grade that
door names is not on record: this page is author-recorded (tier 0), and the
review described below, which re-derived Lemma S, Lemma D, and Theorem L in
full, left only its harness in the tree -- so the composed closure still lacks
a graded verification of this package as well as its own statement of record.
The
[[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_a_canonical_availability/_index|r_a_canonical_availability]]
door carries the availability residual (including the earlier
irrationality-measure overclaim and its correction), and the
[[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_b_uniform_intercept_timing/_index|r_b_uniform_intercept_timing]]
door carries the timing residual with its engineered intercept battery. The
two residuals do not simply add up to the full face: the window a positive
(R-b) count needs is at least (F0+1) times the bit length (R-a) prices at zero
defects, so (R-a)'s additive availability does not serve (R-b) by itself. On
2026-10-07 the
statement's (R-b) consequence was corrected from "the same mechanism at
d <= F0 kills every W_gamma ... at every scale served by availability" to the
pin at d = floor(F0 + 2(L+1)^2/(h h')) killing W_gamma at each scale b0 for
which some window length L satisfies 2^{L-d} > (D 2^{b0} + c_max)^{d+1}, the
defect count (R-b) supplies and the demand of L261's Theorem A as pinned in
[_proof.md](_proof.md) section 3, which section 4 now derives.

Author-recorded (tier 0): no independent verification record (subject date,
paths, verdict, grade) is retained under `evidence/verify/`. This card describes
an independent fresh-context refutation review -- the minting declaration
verified honest against the old lock record (inline content with no registry
row of its own, load-bearing for the splice program's M1 leg, justifying the
mint over a fold), the statement matched to the old row in every clause, and
all three declared repairs scrutinized hardest and found genuine (the c_mid ->
c_max kill criterion confirmed conservative against the pinned supplier's
any-phase form, with all rows and the sweep surviving under BOTH constants; the
L(23684) boundary corrected to 24726 by independent re-derivation with the exit
conclusion unchanged; the recorded monotonicity shortcut replaced by the exact
per-scale sweep of all 23683 scales); every load-bearing step re-derived
hostilely (the mismatch criterion on the half-integer-shifted lattice, both
branches of the zero-window inequality chain, the quadratic bound's
residue-family counting, Lemma D's chord/tangent split, Theorem L's
composition), with the Diophantine spine self-derived from determinant and
straddle and the dependency direction confirmed acyclic (nothing consumed from
L313/ L362/L363; wall-side pins only); both evidence modes green with three
mutation probes convicting red and fast; the doors matched to the record's
dated correction blocks exactly; and original attacks the filed evidence never
runs -- both zero windows re-verified by an independent word engine to the full
(1054,665) window, c_max recomputed by affine composition over all rotations at
both kill rungs, the anti-aligned control realizing 357 defects against the
aligned 1 (alignment decisively load-bearing), and a direct orbit hunt walking
all 8192 odd starts below 2^14 without the 92-letter kill window appearing
in the first 200 positions of any of their parity words -- as having failed
to refute the claim. The review's harness is
retained verbatim as
[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence/verify/_index|verify]]
evidence, a reviewer leg without a report or grade, so it confers no tier; the
"first tracked on 2026-07-26" on that index names the harness file's adoption
date, not a reviewed subject date. A graded report would also
have to clear the dependency check on the wall-side pins: the chained defect
floor is consumed from L261 (tier 0 in the live ledger; it read tier 2 until it
was lowered on 2026-09-18 for want of a retained whole-statement fidelity audit
beside its kernel proof) and the sign law from L260 (tier 0), which the proof
quotes as provenance only -- the L261 consumption, and the L260 pin read as a
load-bearing citation, keep a tier-1 acceptance out of force until those rows
stand at tier 1 or above.

## Roadmap

- [ ]
  [[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_a_canonical_availability/_index|r_a_canonical_availability]]
  -- rung availability beyond the ladder: an explicit CF-growth condition on L3
  no irrationality measure can supply.
- [ ]
  [[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_b_uniform_intercept_timing/_index|r_b_uniform_intercept_timing]]
  -- the uniform-intercept timing lemma with absolute F0; the full-family
  supply.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject date, paths, verdict)
  and a distinct grader's grade retained under `evidence/verify/`; the
  retained reviewer harness there is a leg, not a report, and the acceptance
  is in force only once the L261 supplier (the chained defect floor, tier 0
  in the live ledger) and the L260 supplier (the sign law, tier 0), if a
  grader reads the latter as a load-bearing citation rather than the
  provenance the proof quotes it as, stand at tier 1 or above.

**Next:**

1. [[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_b_uniform_intercept_timing/_index|r_b_uniform_intercept_timing]]
   -- push the three-distance shape against the engineered 12-cell intercept
   battery (best-rotation defects <= 4, zero ambiguous letters); a proof at
   absolute F0 kills every W_gamma at each scale b0 where some window length
   L satisfies 2^{L-d} > (D 2^{b0} + c_max)^{d+1}, d the (R-b) count.
2. [[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_a_canonical_availability/_index|r_a_canonical_availability]]
   -- the CF-growth condition: chase the sufficient form h' >= 2h - q + 6 at
   uncertified rungs, where the sibling A = 3 budget has already collapsed the
   multiplicative term to additive.

## Research

Approaches and exploratory work concerning L441 are collected in
[[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/_index|its research collection]].
