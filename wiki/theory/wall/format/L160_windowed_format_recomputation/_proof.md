---
name: theory/wall/format/L160_windowed_format_recomputation/_proof
title: L160 -- proof
desc: |
  Proof of L160: level-3 shortcut tables derived from scratch with
  the mod-27 negation intertwining, the windowed operator's
  certificate logic (feasibility vectors, selection + exact tail
  infeasibility, upward monotonicity), the bracket pins in both
  gauges, the C1 = 0 control with grid soundness and the two-scale
  obstruction, the pin-to-pin additive-budget price, the delta
  reconciliation table, and the window-violation witness family.
tags: []
sources: []
created: 2026-07-23T22:42:08Z
updated: 2026-10-07T20:19:07Z
---

# L160 -- proof

***

Setting as on the [index](_index.md): shortcut-form sign family
T_eps, windowed level-3 format on U27 = (Z/27)^x, window length
P = 40, weight q^-(64p + G) at doubling depth p, with G = 27 (additive
channel on) or G = -37 (the C1 = 0 control). Every certificate below
is an exact integer or rational statement; floats appear only in the
searches that produce candidate vectors, never in a verification.

## 1. Tables from scratch

For odd x, the shortcut predecessor along an O-step is the odd u with
(3u + eps)/2 = x, i.e. u = (2x - eps)/3. Working mod 27 on unit
classes: at a in U27 the O-child exists iff 3 divides 2a - eps, and
the engine books it only when the child class c = (2a - eps)/3 mod 9
is a unit. Enumerating the 18 classes:

- live(+1) = {2, 8, 11, 17, 20, 26}, child classes (1, 5, 7, 2, 4, 8)
  in that order;
- live(-1) = {1, 7, 10, 16, 19, 25}, and the negation gauge
  a -> -a mod 27 satisfies live(-1) = -live(+1) and
  child9(-a, -1) = -child9(a, +1) mod 9 (enumeration; this is the
  mod-27 intertwining, so every certificate below transports between
  gauges).

The engine reads the child adversarially among the three mod-27 lifts
{c, c + 9, c + 18} of the mod-9 child class. The six live child
classes at either sign have pairwise disjoint lift trios covering all
of U27. Two structural facts matter later: 26 is live at +1 with
child class 8, and 26 lies in the trio {8, 17, 26} -- a genuine
self-lift; its mirror is 1 at -1.

## 2. The windowed operator and its certificate logic

For a rate q > 1 the windowed operator is

(T_q u)(a) = sum over p < 40 with 2^p a mod 27 live of
q^-(64p + G) * min over t in the child trio of u(t).

FEASIBILITY at q is a positive vector u with T_q u >= u
componentwise; it certifies that the format sustains rate q (value
gamma = 64 log2 q). INFEASIBILITY at q is certified from above: pick
one lift per live class (a selection sigma), which dominates the min,
and a positive integer vector v; if the selection sum plus an exact
geometric dominator of the untruncated tail (all window slots
p >= 40, dominated by the closed form q^-(64*40 + G) * max v /
(1 - q^-64)) is strictly below v componentwise, then no nonzero
nonnegative fixed-point-or-better vector exists at q for the
UNTRUNCATED window either. When G = 27 every exponent 64p + 27 is
positive, so every weight and the tail strictly decrease in q:
infeasibility at q_hi then transfers upward to every q >= q_hi, and
sup{feasible q} is pinned between a feasibility pin and an
infeasibility pin.

## 3. The windowed bracket (channel on)

Fresh certificates in both gauges:

- FEASIBLE at q_lo = 100477/10^5: positive integer vectors u with
  T_q u >= u exactly, one per gauge.
- INFEASIBLE at q_hi = 100488/10^5: selections plus integer vectors
  with strict tail-dominated domination, one per gauge; by the
  positivity of all exponents this closes every q >= q_hi.

Hence sup{feasible q} lies in [100477, 100488]/10^5 and gamma_w =
64 log2(sup q) satisfies the bigint digit bounds: gamma_w > 7/16
(100477^1024 > 2^7 * (10^5)^1024), gamma_w > 27/64 (exponent 4096),
gamma_w > 0.4393 (exponent 640000), and gamma_w < 0.4495
(100488^128000 < 2^899 * (10^5)^128000). So gamma_w in
(0.4393, 0.4495).

## 4. The C1 = 0 control (channel off)

Switching the additive channel off changes the booked O-edge factor
from 4/3 to 2/3. On the 1/64 grid the sound bookings are 27/64 from
above for 4/3 and -37/64 from above for 2/3, and both roundings are
the SAME integer inequality:

- 4/3 <= 2^(27/64) iff 2^128 <= 2^27 * 3^64 iff 2^101 <= 3^64;
- 2/3 <= 2^(-37/64) iff 2^64 * 2^37 <= 3^64 iff 2^101 <= 3^64;

and 3^64 > 2^101 holds. So G = -37 books the true contraction soundly
from above, and the grid coarsening costs at most
27/64 - log2(4/3) = -37/64 - log2(2/3) = (64 log2 3 - 101)/64
<= 0.44/64 < 0.007 of exponent.

Fresh certificates in both gauges: FEASIBLE at 50331/50000 =
100662/10^5 (positive integer vectors), and POINT INFEASIBLE at
100663/10^5 (selection + tail certificates). Hence gamma(C1=0) >=
64 log2(50331/50000) >= 0.6092, with 0.6092 the exact four-place
floor of the pin (100662^640000 lies between 2^6092 and 2^6093 times
(10^5)^640000).

Why the point pin is only a point: at G = -37 the p = 0 slot has
exponent -37 < 0, so its weight q^37 INCREASES in q -- the operator
is no longer entrywise monotone decreasing in q, and the upward
transfer argument of Section 2 fails. The obstruction is real, not an
artifact: the self-lift classes (26 at +1, 1 at -1) carry a bare
label loop whose booked weight grows with q. Closing the gap -- no
feasible vector at ANY q >= 100663/10^5, both gauges -- is the
theorem of
[[theory/wall/format/L175_windowed_format_infeasibility/_index|L175]], whose
proof conjugates the operator back to monotonicity. Given L175,
gamma(C1=0) is two-sided in [0.6092, 0.6102].

## 5. The additive-budget price

Define (B) := gamma(C1=0) - gamma_w. Subtracting pins (never display
decimals) and rounding once:

- PROVED lower bound: (B) >= 64 log2(100662/100488), and
  100662^640000 >= 2^1597 * 100488^640000, so (B) >= 0.1597; the
  floor is tight at four places (the same ratio is < 2^1598).
- Upper endpoint: 64 log2(100663/100477) lies in (0.1707, 0.1708) by
  the mirrored bigint pair. This endpoint binds once L175 closes the
  control's ceiling, making (B) two-sided in [0.1597, 0.1708].

The lower bound subtracts the C1 = 0 FEASIBILITY pin against the
channel-on INFEASIBILITY pin, and the upper endpoint the C1 = 0
infeasibility pin against the channel-on feasibility pin -- each
difference pairs certificates pointing in opposite directions, which
is what makes the interval valid.

## 6. The delta reconciliation

Five quantities circulate near "the level-3 delta"; each is computed
exactly on its own named endpoints (log brackets of width 10^-5 by
one bigint power per constant).

| # | quantity (endpoints) | exact value/bracket |
| --- | --- | --- |
| A | 7/16 - log2(1307500/10^6) (certified windowed floor minus one-step format ceiling) | [0.05068, 0.05069] |
| A' | gamma_w - log2(1307500/10^6) (format value minus one-step ceiling) | [0.0522, 0.0632]; provably > A |
| B | gamma(C1=0) - gamma_w (additive-budget price) | >= 0.1597 proved; [0.1597, 0.1708] given L175 |
| B' | decimal display distances {0.6113, 0.5820} x {0.4393, 0.4495} | {0.1720, 0.1618, 0.1427, 0.1325} -- a range bracketing B, not one quantity |
| C | 149/256 - theta*, theta* in (407/1024, 51/128) | [47/256, 189/1024] = [0.18359375, 0.1845703125] |

The constant 1307500/10^6 dominates the certified level-3 one-step
ceiling pin 1307498765/10^9 of
[[theory/wall/wallk/L144_ancestry_rate_recomputation/_index|L144]], so A and
A' subtract a valid ceiling. The reconciliations proved: A' > A (the
two 0.05-scale quantities are distinct -- a floor-to-ceiling
difference is not a value-to-ceiling difference); C's lower endpoint
47/256 exceeds B's upper endpoint 0.1708 (the 0.18-scale quantity
lives on a different baseline and cannot be a confirmation of B); B'
is four decimal differences of displayed endpoints, useful only as a
sanity range. Every load-bearing comparison is an exact rational
inequality.

Placement against the literature value: the certified control
interval [0.6092, 0.6102] (given L175) sits strictly below the
published level-3 value gamma_3 = 0.6112620, printed in the k = 3 row
of
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Krasikov-Lagarias's
Table 2]] (preprint p. 16; numerical lower-bound data the paper takes
from Applegate-Lagarias, quoted not re-derived): by arithmetic on that
printed constant, the additive budget accounts for most but not all of
the format-to-published gap at level 3.

## 7. The window-violation witness family (c = -1)

For odd q >= 3 write q - 1 = 2^e * v_0 with v_0 odd. The pair
(v_0, 1) is a valid backward chain at sign c = -1 (one step:
q * 1 - 1 = q - 1 = 2^e v_0), and it violates the window bound W
(2^E v_0 = q - 1 < q). Its two values are distinct exactly when
v_0 != 1, i.e. when q - 1 is not a 2-power; in the range [3, 31] the
2-power cases are exactly q in {3, 5, 9, 17}, and the first
distinct-value violation is q = 7 with chain (3, 1). Under the
any-root reading (root parity unrestricted) the chain (q - 1, 1) is a
distinct-value violation at EVERY odd q >= 3, leaving nothing open;
under the odd-root reading the family refutes the window exactly on
{q : q - 1 not a 2-power}, and the residual set {q : q - 1 a 2-power}
is open terrain tracked at L165.

## Kill surface

An error in the table derivation or operator implementation (defense:
the from-scratch discipline -- a verifier should re-derive the live
sets and re-run both exact legs); a demonstration that the C1 = 0
control does not measure the additive budget (the grid-coarsening
cost < 0.007 quantified above bounds the obvious route); a certified
value for the control falling outside [0.6092, 0.6102] (given L175's
theorem this would contradict one of the four pin certificates).
