---
name: theory/wall/value_floors/L472_mean_lag_floor_cap3/_proof
title: L472 -- proof
desc: |
  Proof of L472 (mean-lag floor at cap 3): the three class
  ceilings (chains exact, the exceptional cell with its soundness
  gap, the ramped composition), the ledger summed and divergence
  pigeonholed, the floor extracted through the (9, 14) floor
  cell, the threshold identity 14(3c-4) - 6c = 4(9c-14), tolls
  and rationing arithmetic, cross-cap monotonicity, and the
  honest not-a-kill close.
tags: []
sources: []
created: 2026-07-23T23:55:00Z
updated: 2026-07-23T23:55:00Z
---

# L472 -- proof

Setting as on
[[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]] with the
cap at 3; c = log2(124/41) exactly, as integer pairs. Note
3c - 4 > 0: it says (124/41)^3 > 2^4, i.e. 124^3 = 1906624 >
1102736 = 41^3 x 2^4. The consumed cap-3 inputs, cited not
re-derived: the ramp 4O <= 3l - 6 on cap-3 inter-chain segments
of lag l >= 2 with the SINGLE exceptional cell l = 3, where
O_max(3) = 1 (L299), and the cap-3 corridor funding floor, whose
minimum funded cell is (O, l) = (9, 14), ramp-tight (L300).

## The three class ceilings

Work past the horizon: all depths <= 3, all values >= 41. The
factor bound is L312's, derived on its proof page: at odd
x >= 41, one odd step multiplies by (3x+1)/(2x) <= 62/41, so a
segment of lag l with O odd steps obeys Delta log2 x <=
O log2(62/41) - (l - O) = O c - l. Multiply by 4:
4 Delta log2 x <= 4 O c - 4 l.

CHAIN (l = 1): one halving exactly, Delta log2 x = -1, so
4 Delta log2 x = -4, exact.

EXCEPTIONAL (l = 3): O_max(3) = 1 (L299's exceptional cell; the
8-word re-derivation: a length-3 segment word opens with its head
coast and the offset-1 letter even, and an entry at offset 2 has
3L <= 4, so the only admissible words are 000 and 001). With
O <= 1: 4 Delta log2 x <= 4(c - 3) = 4c - 12. SOUNDNESS GAP: the
ramp formula at l = 3 would read (3c - 4) x 3 - 6c = 3c - 12,
and (4c - 12) - (3c - 12) = c > 0 -- the true ceiling sits
strictly ABOVE the ramp value by exactly c, so folding the
exceptional class into the ramp is unsound and the class must
carry its own reader term.

RAMPED (l = 2 or l >= 4): the ramp gives 4O <= 3l - 6, and the
factor bound is monotone in O (c > 0), so 4 Delta log2 x <=
(3l - 6) c - 4l = (3c - 4) l - 6c. The l = 2 case is vacuous: an
odd run entering at offset 1 from the coast would need 3L <= 2,
impossible, so O = 0; but then the midpoint m of the segment has
v_m = 0 and D3(m) = max(3 v_m, D3(m + 1) - 2) = max(0, -2) = 0
(the right neighbor is the closing coast), making m a coast and
splitting the segment. The class is retained for formula
completeness only; no existence is implied, and none is realized
(the in-vivo census pins the realized inter-chain lag-2 count at
zero by exactly this exclusion).

## The ledger and the floor

Define R3_J := (3c - 4) L'_J - 6c J'_J - 4 C_J + (4c - 12) E_J
over the first J segments, where L'_J and J'_J are the ramped
class's lag mass and count, C_J the chain count, E_J the
exceptional count. Summing the three ceilings over the first J
segments telescopes the left sides:
R3_J >= 4 log2(x_{s_J} / x_{s_0}). Divergence drives the right
side to +infinity along the cofinal coast subsequence, so
R3_J -> +infinity -- full limit, since every tail of the coast
sequence eventually exceeds any bound.

The floor: funded cap-3 segments need l >= 14 (L300's floor
cell), so they are ramped-class; and they recur -- if only
finitely many segments were funded, the tail's segments would
each end strictly lower than they start, forcing the orbit down
against divergence (the pigeonhole of L312's Theorem ML,
unchanged). Hence J'_J -> infinity. Chains and exceptional cells
only subtract from R3_J (both -4 and 4c - 12 are negative, the
latter since c < 3 by 124 < 328), so
(3c - 4) L'_J - 6c J'_J >= R3_J -> +infinity, and dividing by
(3c - 4) J'_J > 0: limsup_J L'_J / J'_J >= 6c / (3c - 4) =:
tau_3. QED (a), (b)

## The threshold identity

14 (3c - 4) - 6c = 42c - 56 - 6c = 36c - 56 = 4 (9c - 14), the
pair identity (-56, 36). So tau_3 < 14 iff 14 (3c - 4) > 6c iff
9c > 14 iff 124^9 > 41^9 2^14 -- exactly the big-integer compare
that certifies the (9, 14) floor cell is funded (L300). The
corridor minimum clears the cap-3 mean-lag line, with room:
one length-14 floor segment carries reader value
14 (3c - 4) - 6c = 4 (9c - 14) > 0 -- the per-segment slack.
QED (c)

## Tolls

The toll of a re-issue is the ramp's deficit priced in c: a
ramped segment of lag l admits at most O_max(l) =
floor((3l - 6)/4) odd steps, so on the 4O-vs-3l ledger it runs a
deficit d(l) = 3l - 4 O_max(l) against the break-even line, i.e.
a growth-ceiling toll of d(l) c / 4 bits. Exactly,
d(l) = 6 + ((3l - 6) mod 4) for l >= 4,
minimized at d = 6 exactly when l == 2 mod 4 -- including
the floor cell l = 14. Per re-issue the minimum toll in bits of
growth ceiling is therefore 6c/4 = 3c/2 (the cap-2 analogue was
deficit 3 on the 3O-vs-2l ledger, toll 3c/3 = c). The exceptional
cell tolls (12 - 4c)/4 = 3 - c bits, positive iff c < 3 iff
124 < 41 x 2^3 = 328: cheaper per event than a ramped re-issue,
yet rationed harder (next section) -- it consumes three steps of
lag mass with no ramp credit. QED (d)

## Rationing at the floor

Period arithmetic with the floor segment's pair 4 (9c - 14) =
(-56, 36). Chains: n floor segments plus one chain carry
n (-56, 36) + (-4, 0); at n = 3 the pair (-172, 108) is positive
(124^27 > 41^27 2^43) and at n = 2 the pair (-116, 72) is
negative (124^18 < 41^18 2^29): one chain per three floor
segments is affordable and one per two is not. Exceptional cells:
n floor segments plus one l = 3 cell carry n (-56, 36) +
(-12, 4); at n = 4 the pair (-236, 148) is positive (124^37 >
41^37 2^59) and at n = 3 the pair (-180, 112) is negative
(124^28 < 41^28 2^45): one exceptional cell per four floor
segments, not per three. (The cap-2 chain rationing was 1-per-7 /
1-per-6, on L312.) QED (e)

## Cross-cap monotonicity

tau_2 - tau_3 = 3c/(2c - 3) - 6c/(3c - 4) has numerator
c (3 (3c - 4) - 6 (2c - 3)) = c (6 - 3c) over the product of two
positive denominators (2c - 3 > 0 by 15376 > 13448, 3c - 4 > 0 by
1906624 > 1102736). The pair (6, -3) is positive iff c < 2 iff
124 < 41 x 4 = 164 -- true. So tau_2 > tau_3: a deeper cap
LOWERS the mean-lag floor. One committed integer compare carries
the monotonicity. QED (f)

## Not a kill

The floor is a necessary condition on divergence at cap 3, not a bound on
integral orbits: the reader prices re-certification, it does not confront it. A
kill through R3_J needs an integral upper wall -- the cap-3 analogue of the
question on L312's
[[research/wall/value_floors/mean_lag_floor_l312/doors/integral_upper_wall/_index|integral_upper_wall]]
door; none exists and none is claimed. No cap-3 sup-lag round is run: whether a
bounded-lag certificate stream threads the committed cap-3 clauses (the analogue
of L312(i)) needs the cap-3 clause inventory beyond the ramp, which is sibling
terrain. M >= 4 constants are not claimed; the per-cap toll shape is recorded as
conjecture on the
[[research/wall/value_floors/mean_lag_floor_cap3_l472/doors/general_caps/_index|general_caps]]
door. In vivo, the realized aggregate R3 pair on the documented transparent
battery is POSITIVE -- its 41-fenced windows are chain-poor, and a control datum
on finite realized data carries no sign claim in either direction; the
battery-stable anatomy leg is the lag-2 exclusion. QED (g)
