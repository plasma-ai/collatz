---
name: theory/g1_tower/L217_ostrowski_battery_negative/protocol
desc: |
  The frozen battery protocol behind L217: objects and conventions
  (offsets, the Ostrowski digit scheme, twin disjointness), the
  target-set extraction, the six pre-registered criteria C1-C6 with
  their exact parameters, the deterministic control-ensemble rule
  with deficits, the twin table, and the verdict rule. Restated
  self-containedly; the evidence implements exactly this.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T20:08:24Z
---

# theory/g1_tower/L217_ostrowski_battery_negative/protocol

[[theory/g1_tower/L217_ostrowski_battery_negative/_index|..]]

***

The battery's discipline: the criteria below were frozen BEFORE any
Ostrowski digit of any target or control offset was computed, with
detection thresholds chosen from magnitude information and the digit
scheme's a-priori constraints only; a written set of interpretation
notes fixed every implementation ambiguity, still pre-digit; the
verdict is measured against the frozen text alone. The evidence run
re-executes exactly this protocol.

## Objects and conventions

alpha := log2(3), continued fraction alpha = [a0; a1, a2, ...]
(a0 = 1), convergents p_k/q_k, signed errors eta_k = q_k alpha - p_k
(eta_0 = alpha - 1 > 0, signs alternate), beta_k = |eta_k|, with the
recurrence beta_{k-1} = a_{k+1} beta_k + beta_{k+1}.

The threshold offsets are those of the one-generation cuts of the
tower's threshold calculus: for an odd unit u >= 5 (3 not dividing
u), branch exponent m >= 1, and sign eps in {+1, -1},

    delta_eps(u, m) = log2(1 - eps 2^-m / u),

negative for eps = +1 (thresholds below their lattice anchors),
positive for eps = -1 (above). Generation-2 composite offsets have
the same shape with a composite dyadic w:
delta2_eps(u, m, m') = log2(1 - eps w / u), w = 2^-m (1 + 3 2^-m').
As positive integer ratios: |delta_+| = log2(B/(B - c)) and
|delta_-| = log2((B + c)/B) with B = u 2^(m+m') and c = 2^m' + 3 for
composites (c = 1, B = u 2^m for simple offsets).

**Twin/offset disjointness (one-line parity).** Offsets are pairwise
distinct across (u, m, eps): equality within one sign forces
(u, m) = (u', m') by unique factorization, and a cross-sign
coincidence -delta_- = delta_+ forces 2^m u - 2^m' u' = 1, whose two
terms are both even -- impossible. So every twin pair resolves
somewhere; WHERE it resolves is the twin table's datum.

**The digit scheme (the one scheme used everywhere).** For real d
with 0 < d < beta_0, the greedy beta-expansion: starting at k = 1,
c_k = floor(r_k / beta_k), r_1 = d, r_{k+1} = r_k - c_k beta_k.
A-priori facts: 0 <= c_k <= a_{k+1}; c_k = a_{k+1} forces
c_{k+1} = 0 (the Markov condition, automatic from greedy);
r_{k+1} in [0, beta_k). Reconstruction certificate (stated in its
REPAIRED form -- the originally frozen version claimed a tighter
tail index, beta_{Kmax+1}, which is false in general and failed on
most real tables): after Kmax digits the remainder lies in
[0, beta_Kmax), so sum_{k <= Kmax} c_k beta_k lies in
(d - beta_Kmax, d]. Digits are computed for d = |delta| with the
sign carried as a separate column; k1(d) = min{k : beta_k <= d}
(digits below k1 are structurally 0). Every digit is certified: the
remainders are exact linear forms P + Q alpha + log2(A/B) with
integer coefficients, and every floor is decided by
adaptive-precision certified enclosures with a fail-loud cap, plus
an exact integer path that detects on-lattice values
(2^P 3^Q A/B = 1) rather than looping on an unresolvable sign.

## Target set (pre-registered extraction)

- **S-A (straggler cuts):** for each colliding state of the
  straggler census's collision sweep, for each colliding signature
  pair, the deciding cut(s) (u, m) -- BOTH members enter. 21
  deciding-cut rows, 24 distinct (u, m) offsets over the 16 witness
  units.
- **S-B (generation-2 witnesses):** the adjacent-x decider pairs and
  the five colliding sigma_1 states' first-witness deciding
  grandchild cuts -- both members, (u, m, m') composites; 13 base
  tuples.
- **S-C (pivot ladder):** u = 5, m = 1..12.
- **Twin set:** the eps = -1 mirrors of all of the above -- twins
  are full battery rows.

49 base tuples, 98 signed target tables. The extracted lists are
pinned under `evidence/assets/` (sa/sb/sc); the offsets are
recomputed from (u, m, m', eps) from scratch.

## The criteria (frozen parameters)

Window W(d) = [k1(d), k1(d) + 80], 81 digits. Admissibility as
frozen was a dual-leg rule: every digit table was computed twice, by
leg A (exact rational arithmetic on the Ostrowski remainder ladder)
and leg B (a certified-interval floor route), and a table was
admissible only on digits where the two legs agree exactly; a leg-B
"partial" (an undecidable interval floor) was permitted only at a
leg-A exact zero -- an exactly on-lattice offset -- and such a table
is excluded. This re-execution computes every digit by a single
certified route (an exact integer path for on-lattice values,
certified adaptive-precision rational enclosures with a fail-loud cap
otherwise, no floats), so the cross-leg agreement clause -- a guard
against the interval leg's undecidable floors -- has no analog to
enforce; the surviving content of the
frozen rule is its exclusion, and the surrogate applied here is: a
table is admissible iff its offset is not exactly on-lattice. The
substitution is faithful because a leg-B partial arose only at the
exact on-lattice degeneracy, so the two rules select the same
admissible set -- 98 targets and 403 of 404 controls, the counts the
evidence reproduces.

- **C1 (eventual periodicity):** exists p <= 10 and k0 in
  [1, k1 + 25] with c_{k+p} = c_k for all k in [k0, k1 + 80 - p] and
  k1 + 80 - k0 >= 3p.
- **C2 (near-lattice from above):** an all-zero run of length >= 25
  inside W(d) starting at k_a >= k1.
- **C3 (near-lattice from below):** the alternating-maximal pattern
  c_{k_a + 2i} = 0, c_{k_a + 2i + 1} = a_{k_a + 2i + 2} for
  0 <= i < 12, k_a >= k1.
- **C4 (cross-offset alignment):** two tables with distinct base
  tuples whose first 12 significant digits agree
  (c_{k1 + i} = c'_{k1' + i}, i = 0..11); evaluated within targets
  and, separately, within controls.
- **C5 (family digit bias, EXAMINE grade only -- never a verdict):**
  pooled digit-0 frequency at positions k1 + 5 .. k1 + 45 (41 per
  table), targets vs controls, two-proportion z with pooled
  variance; flag at |z| > 4.
- **C6 (record-parameter alignment beyond three-distance
  necessity):** per table, the first-entrance datum
  n*(d) = q_k* + t* q_{k*+1} (minimal n >= 1 with
  frac(sign * n alpha) in (0, d); minimality forces n* onto the
  one-sided record family). FIRE iff >= 6 targets with
  pairwise-distinct base tuples share the tuple
  (t*, c_{k1}, c_{k1+1}, c_{k1+2}) while their d-values span an
  exact ratio >= 4 (magnitude-heterogeneity guard, decided exactly:
  sign(d_max - 4 d_min) is a kernel decision).

## Control ensemble (deterministic)

Per target base (u, m [, m']): (i) the two nearest odd units above
and two below u that are outside the straggler u-set (the union of
all target units, 27 units), not divisible by 3, and >= 5 -- same
(m [, m']): 4 controls; (ii) same-u (u, m + 2 [, m']) if not itself
a target: 1 control. Where a ladder runs out the deficit is
recorded, never padded (the u = 5 bases at deficit 2 below-ladder;
(11, 1, 2) at deficit 1). 202 control base tuples, 404 signed
control tables. Classification: a criterion firing on targets but
not matched controls = straggler-specific structure; on both =
family-form structure (still structure); on controls only = noted,
no verdict weight.

## Twin table and verdict rule

For every base tuple, the first index at which the digit sequences
of |delta_+| and |delta_-| differ (compared as k-indexed strings
from k = 1 over the common computed range); unresolved within both
windows would be a blindness finding. Expected resolution ~2 k1 from
the |delta_+| - |delta_-| ~ d^2 magnitude split.

**Verdict rule:** STRUCTURE-FOUND iff at least one of
C1/C2/C3/C4/C6 fires on a target offset and survives (a) exact
digit certification on the digits it cites and (b) the control
classification. Otherwise NEGATIVE, filed with the complete digit
tables. C5 alone never decides.

## Execution facts (what the evidence reproduces)

98 target tables (k1 range 3..13), 404 control tables, 403
admissible controls (the on-lattice (7, 1, 2, -1) excluded). Fires:
C1/C2/C3 zero everywhere; C4 zero pairs in both groups; C6 zero
target groups (no >= 6-base near group either) and 8 control groups
(largest: 20 bases sharing (t* = 0, digits 1, 0, 0) at d-ratio far
above 4 -- the deliberately neighbor-clustered ensemble predicts
prefix/t* sharing, hence a calibration datum with no verdict
weight). C5: targets 2076/4018 zeros vs controls 8478/16523,
z = 0.406. Twin table: 49/49 resolved, first-diff/k1 in [1, 17/8]
with both ends realized (the exact maximum 17/8 = 2.125, at base
(5, 12), was reported truncated as 2.12 in the frozen record).
Digit texture: generic, patternless strings -- the
CF's large partial quotients surface as isolated large digits
exactly where the CF puts them.
