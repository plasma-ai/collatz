---
name: theory/wall/format/L160_windowed_format_recomputation
desc: |
  L160 (windowed format recomputation): independent exact
  recomputation of the windowed level-3 format on U27. Bracket pins
  100477/100488 over 10^5 CONFIRMED in both gauges (gamma_w in
  (0.4393, 0.4495)); the C1 = 0 control (G = -37 booking) with
  gamma(C1=0) >= 64 log2(50331/50000) >= 0.6092 pin-to-pin; the
  additive-budget price (B) >= 0.1597 proved, two-sided
  [0.1597, 0.1708] given L175; the delta reconciliation table;
  tables re-derived from scratch. Proved; map: shortcut T.
tags: []
sources: []
id: L160
statement: |
  Map convention: the shortcut-form sign family T_eps(x) =
  (3x + eps)/2 for odd x, x/2 for even x, eps in {+1, -1} (the shared
  tools package fixes the definitions). The windowed level-3 format
  (the counting format of L130) lives on the 18 unit classes U27 =
  (Z/27)^x: doubling a -> 2a is an 18-cycle; a class a is LIVE at
  sign eps when the shortcut odd-preimage exists and is a unit --
  child class (2a - eps)/3 mod 9 -- and the engine charges an O-edge
  read adversarially over the child's lift trio {b, b + 9, b + 18},
  with window length 40 and O-edge grid cost 27/64 (weight
  q^-(64p + 27) at doubling depth p). All tables are re-derived from
  scratch, including live(+1) = {2, 8, 11, 17, 20, 26} with child
  classes (1, 5, 7, 2, 4, 8), live(-1) = {1, 7, 10, 16, 19, 25}, and
  the mod-27 negation intertwining by enumeration. (i) WINDOWED
  BRACKET, both gauges: the format is feasible at q = 100477/10^5
  (exact positive vector with T u >= u) and infeasible at
  q = 100488/10^5 (one-lift selection plus exact geometric tail
  domination; every exponent 64p + 27 is positive, so infeasibility
  transfers upward to all larger q). Hence gamma_w = 64 log2(sup q)
  lies in (0.4393, 0.4495), in particular above the windowed floor
  7/16 = 0.4375. (ii) C1 = 0 CONTROL: switching the additive channel
  off books the O-edge factor 2/3 at grid exponent G = -37, soundly
  from above -- 2/3 <= 2^(-37/64) and 4/3 <= 2^(27/64) are the same
  integer inequality 3^64 > 2^101. The control is feasible at
  q = 50331/50000 = 100662/10^5 and POINT infeasible at
  q = 100663/10^5, both gauges; hence gamma(C1=0) >=
  64 log2(50331/50000) >= 0.6092 (0.6092 the exact four-place floor
  of the pin). The p = 0 exponent -37 is negative, so the point
  certificate does not transfer upward by weight monotonicity (the
  weight q^37 increases in q, and genuine self-lifts exist: 26 at
  +1, 1 at -1); the upward closure for all q >= 100663/10^5 is the
  theorem of
  [[theory/wall/format/L175_windowed_format_infeasibility/_index|L175]],
  which makes gamma(C1=0) two-sided in [0.6092, 0.6102]. (iii)
  ADDITIVE-BUDGET PRICE: (B) := gamma(C1=0) - gamma_w >=
  64 log2(100662/100488) >= 0.1597 PROVED pin-to-pin (0.1597 the
  tight four-place floor); the upper endpoint 64 log2(100663/100477)
  lies in (0.1707, 0.1708), so given L175 the price is two-sided in
  [0.1597, 0.1708]. (iv) DELTA RECONCILIATION (all exact, each
  quantity on its own named endpoints): A = 7/16 - log2(1307500/10^6)
  in [0.05068, 0.05069] (certified windowed floor minus one-step
  format ceiling; the constant dominates L144's level-3 ceiling pin);
  A' = gamma_w - log2(1307500/10^6) in [0.0522, 0.0632], provably
  exceeding A; B as above; B' = the four decimal differences
  {0.6113, 0.5820} x {0.4393, 0.4495} = {0.1720, 0.1618, 0.1427,
  0.1325}, a range of display distances bracketing B, not one
  quantity; C = 149/256 - theta* with theta* in (407/1024, 51/128),
  = [47/256, 189/1024] exactly, whose lower endpoint exceeds B's
  upper endpoint -- a distinct scale. (v) WINDOW-VIOLATION WITNESS
  FAMILY (c = -1): for every odd q in [3, 31] the chain
  (oddpart(q - 1), 1) violates the window (2^E v_0 = q - 1 < q);
  distinct-value violations occur exactly when q - 1 is not a
  2-power (first at q = 7 with chain (3, 1)); under the any-root
  reading the chain (q - 1, 1) is a distinct violation at every odd
  q, and under the odd-root reading the open set is {q : q - 1 a
  2-power}, whose per-element status is L165's terrain [map:
  shortcut-form windowed counting format on U27; no integer orbits
  are read]
status: proved
tier: 0
depends_on:
  - L144
created: 2026-07-23T22:45:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/format/L160_windowed_format_recomputation

[[theory/wall/format/_index|..]]

[[theory/wall/format/L160_windowed_format_recomputation/_proof|_proof]]: Proof of L160: level-3 shortcut tables derived from scratch with
the mod-27 negation intertwining, the windowed operator's
certificate logic (feasibility vectors, selection + exact tail
infeasibility, upward monotonicity), the bracket pins in both
gauges, the C1 = 0 control with grid soundness and the two-scale
obstruction, the pin-to-pin additive-budget price, the delta
reconciliation table, and the window-violation witness family.

[[theory/wall/format/L160_windowed_format_recomputation/evidence/_index|evidence/]]: Machine evidence for L160: tables from scratch with the mod-27
intertwining; fresh feasibility vectors and infeasibility
selections at the windowed pins 100477/100488 over 10^5 and the
C1 = 0 pins 100662/100663 over 10^5, both gauges, exact; grid
soundness 3^64 > 2^101; the digit-bound bigints (0.4393/0.4495,
0.6092, 0.1597, 0.1707/0.1708); the delta table brackets; the
window-violation family. Quick ~2 s; full ~9 s.

***

**Significance.** The exact audit of the windowed level-3 format's
numbers. Three quantities near 0.05, 0.16, and 0.18 circulated as
"the level-3 delta", each computed on different endpoint pairs; this
claim recomputes every one of them exactly on named endpoints and
proves the reconciliations (A' strictly exceeds A; C sits strictly
above B's range). The centerpiece is the C1 = 0 control: switching
the additive channel off and re-pricing the format isolates the
additive budget's contribution as a certified interval, (B) in
[0.1597, 0.1708], measured by direct exact computation rather than
inferred from float displays. The windowed bracket pins themselves
are confirmed independently in both gauges from tables re-derived
from scratch, so the confirmation is a genuine recomputation, not a
re-run.

**Conventions.** Shortcut map throughout: T_eps(x) = (3x + eps)/2 on
odd x, x/2 on even x (the shared tools package fixes the
definitions); eps = +1 is the Collatz side. The windowed format reads
backward ancestry on unit classes mod 27: the odd preimage of x is
(2x - 1)/3 at eps = +1 (exists iff x == 2 mod 3) and (2x + 1)/3 at
eps = -1 (exists iff x == 1 mod 3), and the engine books only unit
children, adversarially over the mod-27 lift trio of the mod-9 child
class. Feasibility at rate q means a positive vector u on U27 with
T_q u >= u componentwise, where T_q sums q^-(64p + G) over live
window slots p < 40; G = 27 books the additive channel on (grid cost
27/64 per O-edge), G = -37 books it off. The negation gauge a -> -a
mod 27 carries the eps-tables onto the (-eps)-tables (checked by
enumeration); certified rates are sign-free at this level.

**Scope.** gamma(C1=0) is a format-value calibration, not a
counting-floor theorem: with the additive channel off the O-edge
factor 2/3 contracts, no stopped-forest induction runs, and nothing
here claims a growth floor at exponent 0.61 for any object -- the
number prices the format with the channel switched off. The grid
coarsening is quantified: booking 2/3 at -37/64 instead of the true
log2(2/3) costs at most 0.44/64 < 0.007 of exponent, inside the
stated bracket widths. The point infeasibility pin at 100663/10^5 is
exactly that -- a point datum; its upward closure (and with it the
two-sidedness of gamma(C1=0) and of (B)) is
[[theory/wall/format/L175_windowed_format_infeasibility/_index|L175]]'s
theorem, cited where used. The odd-root open instances of the
window-violation family are another claim's terrain (L165).

**Area frame.** [[theory/wall/_index|The wall chapter frames the
recomputation as the windowed-format family's audit brick: the
exact bracket pins and the C1 = 0 control that price the additive
budget]].

**Standing.** Proved (see [_proof.md](_proof.md)); the pins, the
control, the price certificates, and the reconciliation table are
all exact-rational or bigint statements. The one-step ceiling
constant in quantity A dominates the certified level-3 ceiling pin
of [[theory/wall/wallk/L144_ancestry_rate_recomputation/_index|L144]]. The
machine evidence re-derives the tables from scratch, produces fresh
feasibility vectors and infeasibility selections in both gauges at
all four pins, and verifies every displayed digit bound by bigint
powers; evidence green in quick and default modes, exact arithmetic
in every certificate.

## Roadmap

- [x] Proved: the bracket pins, the C1 = 0 control, the price
  certificates, and the reconciliation table are all exact-rational or
  bigint statements ([_proof.md](_proof.md)).
- [x] Machine evidence green in quick and default modes; tables
  re-derived from scratch, so the confirmation is a genuine
  recomputation, not a re-run.
- [x] Two-sidedness of gamma(C1=0) and of (B) rests on
  [[theory/wall/format/L175_windowed_format_infeasibility/_index|L175]]'s
  upward-closure theorem, cited where used.
- [ ] Independent fresh-context adversarial verification -- recorded at
  tier 0 by its author, while L175 already consumes the pins here, so
  provisional standing propagates to its consequence brackets.

**Next:**

1. Send the card through an independent adversarial verification: the
   tier trigger has fired -- L175 cites this card's pins -- and
   verification here firms L175's consequences (i)-(ii).
