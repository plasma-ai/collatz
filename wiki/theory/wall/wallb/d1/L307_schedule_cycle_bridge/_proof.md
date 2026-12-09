---
name: theory/wall/wallb/d1/L307_schedule_cycle_bridge/_proof
desc: |
  Proof of L307 (the schedule-cycle bridge): BR0 by regrouping the
  forced word into a (101)-power and applying prefix rigidity at
  the minus-cycle realizer -7; BR-P by the affine window action
  under subcriticality; BR-K by exact integer arithmetic per word;
  BR-M by the coprimality sum-pair and the tripling induction on
  the denominator gap; BR-C by squaring the tight compare and
  monotonicity; the forced consequence by composition.
tags: []
sources: []
created: 2026-07-24T02:10:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/wall/wallb/d1/L307_schedule_cycle_bridge/_proof

[[theory/wall/wallb/d1/L307_schedule_cycle_bridge/_index|..]]

***

Throughout, q = 3 and T(x) = (3x+1)/2 for odd x, x/2 for even x.
Following a parity word u of length b with k ones acts affinely on the
class realizing it: x_b = (3^k x_0 + c_u)/2^b with c_u = Sum over
1-positions i of 3^(ones after i) 2^i (L261's Theorem B(i); each odd
step contributes its power of 2 scaled by the 3's still to come). Two
committed facts are used as tools: the word-residue bijection -- the
first b parity letters of a T-orbit are constant on residue classes
mod 2^b, and every b-letter word is realized by exactly one class
(L260's T1) -- and prefix rigidity: if the infinite periodic word with
period-window constants (k, c, b) has realizer x* = c/(2^b - 3^k),
then any x agreeing with it for l letters satisfies x == x* mod 2^l
when the denominator is a unit, and in general
2^l <= |den| * x + c-scale (L260's T3 at every length l for a
supercritical word, by T1's word-residue bijection; L261's Theorem
B(ii) states the full-period case l = pR). (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

## BR0: the cylinder floor on the tight ladder

Let a positive integral segment realize the ramp-tight cell (O, N),
N = (3O + 3)/2, odd O >= 3, in the eventual-regime sense. Its letters
at offsets 0..N are forced: offset 0 is the start coast (even), the
interior word on offsets 1..N-1 is W*(O) = 0 1 (011)^((O-1)/2) --
L298's WD1 uniqueness, the only interior word passing the ramp
constraint set at a tight cell -- and offset N is the end coast
(even). So the letter string is u(O) = 0 || W*(O) || 0.

Offsets 0 and 1 both read 0, so x_1 = x_0 / 2 and x_2 = x_0 / 4
exactly: x_0 = 4 x_2. From offset 2 onward the remaining letters are
1 (011)^((O-1)/2) 0, of length N - 1. Regroup:

    1 (011)^m 0 = (101)^m 1 0,   m = (O-1)/2,

which is precisely the length-(N-1) prefix of the periodic word
(101)^inf. That word's period-window constants are k = 2, b = 3,
c = 3 + 4 = 7 (ones at positions 0 and 2: 3^1 2^0 + 3^0 2^2), so its
2-adic realizer is x* = 7 / (2^3 - 3^2) = -7 -- a member of the
integral cycle {-5, -7, -10} of T on the negatives, which is the
minus-sign cycle: L260's transport x -> -x conjugates T on negatives
to the 3n-1 map on positives and carries {-5, -7, -10} to the 3n-1
cycle {5, 7, 10}. The denominator is a unit (|2^3 - 3^2| = 1), so
prefix rigidity pins the class exactly:

    x_2 == -7 mod 2^(N-1).

Multiplying by 4 through the two forced head letters (both even
divisions, exact) gives x_0 == -28 mod 2^(N+1), and positivity yields
the floor x_0 >= 2^(N+1) - 28 = 2^((3O+5)/2) - 28.

The floor is exact as a CYLINDER floor: the minimal class member
2^(N+1) - 28 actually walks the letter string u(O) -- verified by
direct orbit simulation at every odd O in 3..29 (evidence), with
brute-force uniqueness scans below 2^(N+1) at O = 3, 5, 7 confirming
the class is the only one. No smaller positive integer is consistent
with the letters. Whether the minimal member begins an actual segment
(coast conditions D3 = 0 at both ends) is not imposed and not
claimed; the price is a necessary condition, so it holds over a
superset of the true realizers, and every kill derived from it below
is sound.

The anchor statement is the 2-adic limit of the congruences: as O
grows, the nested classes -28 mod 2^(N+1) contract to the single
2-adic integer -28, whose T-orbit is -28 -> -14 -> -7 -> -10 -> -5 ->
-7 -> ... , falling into the minus cycle after two halvings. Worked
O = 3 instance: u(3) = 0010110, minimal realizer x_0 = 2^7 - 28 =
100, orbit 100 -> 50 -> 25 -> 38 -> 19 -> 29 -> 44, and indeed
25 == -7 mod 32.

## BR-P: the subcritical pinch

Over the N-step window starting at x_0 the forced word is
u = 0 || W*(O) (length N, O ones), so x_N = (3^O x_0 + c_u)/2^N
exactly. If the cell is subcritical -- D := 2^N - 3^O > 0 -- then
funding is an upper bound:

    x_N >= x_0  <=>  3^O x_0 + c_u >= 2^N x_0  <=>  x_0 * D <= c_u,

i.e. x_0 <= c_u / D, the forced word's own positive rational fixed
point. Combined with BR0's floor, a funded integral realizer of the
tight cell exists only if (2^(N+1) - 28) * D <= c_u. The same squeeze
applies verbatim to any admissible interior word w at any subcritical
cell, with the word's own cylinder floor (the minimal positive member
of its forced class, by T1) in place of 2^(N+1) - 28 and its own c_w.

## BR-K: the floor-cell kill

At the corridor floor cell (17, 27), with the forced word u(17):

    floor = 2^28 - 28 = 268435428,
    D = 2^27 - 3^17 = 134217728 - 129140163 = 5077565,
    c_u = 2273747284,
    floor * D // c_u = 599450.

The squeeze inequality fails by nearly six orders of magnitude, so
(17, 27) admits no funded integral realizer. Equivalently: funding
caps any subcritical walker of W*(17) at x_0 <= c_u / D, the fixed
point, which lies strictly between 447 and 448, while the cylinder
demands at least 2^28 - 28.

The kill closes over the admissible words: at a tight cell there is
exactly one (WD1); at the two subcritical multiplicity cells of
L298's census the full enumerated sets are run word-by-word --
all 12 admissible words at (22, 35) die with minimum integer margin
floor * D - c_w = 16711986441890037760, and all 117 at (27, 43) die
with minimum margin 231190447133024445267968. Words outside the
admissible sets at these cells are already excluded by the committed
walls in the eventual regime, so no funded realizer escapes through
them.

Corollary, within the census fence N <= 45: the subcritical funded
ramp-admissible cells are exactly (17, 27), (22, 35), (27, 43) --
BR-C's compares below -- and all three are realization-dead. The
realized funded M = 2 corridor is therefore supercritical only, and
its realized floor moves to the first supercritical tight cell
(19, 30), entry price 2^31 - 28 = 2147483620 (BR0 at O = 19).

## BR-M: the extremal-core integrality ladder

The depth-M core (0 1^M)^inf has period window 0 1^M: b = M + 1
letters, k = M ones at positions 1..M, so

    c = Sum_(i=1..M) 3^(M-i) 2^i = 2 * Sum_(j=0..M-1) 3^j 2^(M-1-j)
      = 2 (3^M - 2^M)

(the geometric telescope (3 - 2) Sum 3^j 2^(M-1-j) = 3^M - 2^M), and
the realizer is x_M = 2 (3^M - 2^M) / (2^(M+1) - 3^M).

Lowest terms: (3^M - 2^M) + (2^(M+1) - 3^M) = 2^M, so any common
divisor of the numerator's odd part and the denominator divides 2^M;
the denominator is odd, so the divisor is odd, hence 1, and the
factor 2 is likewise coprime to the odd denominator.

(a) x_M is an integer iff the denominator is a unit:
|2^(M+1) - 3^M| = 1. At M = 1 the denominator is 4 - 3 = +1, x_1 =
+2, and T cycles 2 -> 1 -> 2: the trivial plus cycle, subcritical
(2^2 > 3). At M = 2 the denominator is 8 - 9 = -1, x_2 = -10, the
minus cycle {-5, -7, -10} -- transported, the 3n-1 cycle {5, 7, 10}
-- supercritical (3^2 > 2^3). For M >= 3 set g_M = 3^M - 2^(M+1).
Then g_3 = 27 - 16 = 11 and

    g_(M+1) = 3^(M+1) - 2^(M+2) = 3 g_M + 3 * 2^(M+1) - 2^(M+2)
            = 3 g_M + 2^(M+1) > 3 g_M,

so by induction g_M >= 11 * 3^(M-3) > 1 for all M >= 3: the
denominator never returns to a unit, and the ladder's integral rungs
are exactly M in {1, 2}. The sign of x_M is the sign of
2^(M+1) - 3^M, so the realizer flips from plus to minus exactly where
the core crosses criticality -- and the two integral rungs sit
adjacent to the crossing.

(b) For M >= 3 the core's realizer is a strictly rational minus-side
value with denominator g_M >= 11 * 3^(M-3) in lowest terms. If an
integral orbit eventually read the periodic core, its tail integer
would equal the realizer (L260's T1 rigidity: eventually-periodic
words have unique 2-adic realizers, and an integer tail is its own
realizer) -- impossible for a non-integer. So no integral orbit on
either sign eventually realizes a depth->=3 core. The M = 3
instance: x_3 = 2(27 - 8)/(16 - 27) = -38/11, and under the
transport the denominator-11 rational 3n-1 4-cycle {19/11, 23/11,
29/11, 38/11} (machine-verified on Q). Prefix pricing at M = 3, by
L260's T3 at denominator 11: following any rotation of (1110)
for l letters costs 2^l <= 11x + c with c the rotation's window
constant, c in {19, 23, 29, 38} by phase -- so phase-uniformly
2^l <= 11x + 38. This is the steer datum for the M = 3 ramp pair
(L299/L300), whose extremal ramp word cruises on the same (1110) core;
neither page cites it. BR-M itself prices only the infinite cores.

## BR-C: the criticality census and the CF corner

Supercriticality of a cell is 3^O > 2^N (equality is impossible: one
side is odd). On the tight ladder N = (3O + 3)/2, so squaring gives
the integer form 9^O > 2^(3O+3) = 8^(O+1), i.e. (9/8)^O > 8; the
left side strictly increases in O, so the compare flips once: machine
verification gives 9^17 < 8^18 and 9^18 > 8^19, so 9^O > 8^(O+1) iff
O >= 18, and on odd O the crossing is O >= 19. L298's funded tight
ladder starts at O = 17, so (17, 27) is the unique subcritical funded
ramp-tight cell over ALL odd O -- no fence on this branch; the
monotone compare settles every O beyond the machine range.

The non-tight alive cells of L298's census split by the same compare:
(22, 35) subcritical with margin 2^35 - 3^22 = 2978678759, (27, 43)
subcritical with margin 2^43 - 3^27 = 1170495537221, and (24, 38),
(26, 41), (28, 44) supercritical. With BR-K, the surviving (un-killed)
set within the fence is the supercritical tight ladder {odd O >= 19}
plus the three supercritical non-tight cells. Entry prices: on tight
cells BR0 gives 2^(N+1) - 28; on the non-tight cells the price is the
minimum cylinder floor over the admissible words -- 100801134564 at
(24, 38), 171798691812 = 2^37 + 2^35 - 28 at (26, 41) (the -28 core
tail surfacing again), 3671995711460 at (28, 44) -- every price
exceeding 2^(N-5) within the fence.

The CF corner is context, not a new claim: the tight-ladder slope
N/O = 3/2 + 3/(2O) descends toward 3/2 as O grows, and the floor
cell's 27/17 sits immediately above the continued-fraction convergent
65/41 of log2(3) -- integer compare 27 * 41 = 1107 > 1105 = 65 * 17 --
the same 41 that anchors FR1(b)'s funding constant. The corridor
floor lives in the CF ladder's last subcritical gap; the first
surviving rung (19, 30) is the first tight cell past the crossing.

## The forced consequence

On a divergent integral T-orbit in the pure-(III) regime at depth cap
M = 2, eventually every funded segment realizes some funded
ramp-admissible cell (L296's RC2). If the cell is ramp-tight: by
BR-C's O-uniform compare, either it is (17, 27) -- killed by BR-K --
or it is supercritical; the segment therefore realizes a
supercritical tight cell and pays BR0's exact entry price
2^(N+1) - 28 plus a nonnegative multiple of 2^(N+1), with its start
point 2-adically pinned, at depth N + 1, in the basin of the
transported 3n-1 cycle {5, 7, 10}. If the cell is non-tight and
within the census fence N <= 45: the two subcritical possibilities
(22, 35) and (27, 43) are killed word-by-word, so the realized cell
is supercritical. Non-tight subcritical cells beyond the fence are
not enumerated here and are not killed; that pinch is the claim's
open door. The two branches deliberately carry different scopes --
the tight branch is unbounded, the non-tight branch is fenced -- and
they cannot be merged without overclaiming.
