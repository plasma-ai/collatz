---
name: theory/wall/wallb/connector/L331_prepayment_ledger/_proof
title: Proof — L331 (the pre-payment ledger)
desc: |
  Proofs of L331's components: the entry read by one congruence,
  the ramp CP1 as the k = g term of the defining max, the ceiling
  CP2 by a one-step contraction of the shifted value (3^3 < 2^5),
  fixed-shift constancy FS by valuation algebra at the core
  (v_2(core_m + s) = v_2(4sb - a) - 2), the countdown TG from the
  distance identity v_2(4bx + a) = 2 + v_2(x - x_per/4), the ledger
  CC assembled with its exact witness cycle, and the 27/17 pivot
  by CF spine, three-compare bracket, and minimality sweep.
tags: []
sources: []
created: 2026-07-24T00:21:47Z
updated: 2026-10-07T20:37:53Z
---

# Proof — L331 (the pre-payment ledger)

***

Conventions as on the claim page: T is the shortcut map, v_2 the
2-adic valuation, D3_s(x) = max_{k >= 0} (3 v_2(T^k(x) + s) - 2k)
for integer shifts s >= 1 (exact sups throughout, by the certified
stopping rule of Lemma V1 on
[[theory/wall/wallb/connector/L323_s5_bar_verdict/_index|L323]] — the rule
is shift-generic, and the ceiling that drives it is re-proved below
as Lemma CP2). The (19, 30) cell constants are a = 21805902836 and
b = 3^19 - 2^30 = 88519643, with cycle core x_per = -a/b,
gcd(a, b) = 1, and v_2(a) = 2. Machine values are quoted verbatim
from the evidence output.

## The entry read

Everything corridor-specific below enters through one congruence.
A corridor entry is x_tau == -28 mod 2^{N+1}. Since v_2(-28) = 2,
the entry is even with v_2(x_tau) = 2 exactly (N >= 4), so the next
two steps are halvings and the point x_{tau+2} = x_tau / 4 is odd
with x_{tau+2} == -7 mod 2^{N-1}. Hence

v_2(x_{tau+2} + 7) >= N - 1:

the odd core two steps past every entry carries a +7 read of depth
at least N - 1 (the second-germ entry read of bare row L322,
re-derived). At the realized floor N = 30 the read is >= 29.

## Lemma CP1 — the approach ramp

*Claim.* D3_s(x) >= 3 v_2(T^g(x) + s) - 2g for every positive
integer x, every g >= 0, every s >= 1; consequently
D3_7(x_{tau+2-g}) >= 3(N - 1) - 2g for 0 <= g <= tau + 2 at every
corridor entry.

*Proof.* The first inequality is the k = g term of the defining
max. For the second, apply it at the point x_{tau+2-g} with g steps
to the core: T^g(x_{tau+2-g}) = x_{tau+2} and the entry read gives
v_2(x_{tau+2} + 7) >= N - 1. QED.

The ramp floor 3(N - 1) - 2g stays at or above the universal odd
floor — D3_7(x) >= 3 v_2(x + 7) >= 3 at every odd x, since x + 7 is
even — for exactly g <= (3N - 6)/2, strictly above for smaller g and
meeting it at g = (3N - 6)/2, which is 42 steps at N = 30: the s5
potential rises toward every corridor entry for 42 steps before the
core. This is the PRE-PAYMENT: the shift-7 channel of s5 = R_A1 +
beta_7 D3_7 pays the entry bump 3(N - 1) at slope 2 beta_7 per step
along the whole approach, before the orbit arrives.

Two sharpness data pin the slope (machine, on the committed
double-entry witness r_2 — constructed in the FS section below —
and its doubling-ray approach):

- The slope-1 floor 3(N - 1) - g FAILS at interior orbit indices
  i = 9..28 of the witness (the full interior failure set; the
  certified sup sits strictly below the slope-1 line there). The
  true decay rate of the pre-payment is 2 per step, not 1.
- Ramp EQUALITY D3_7(2^g r_1) = 3(N - 1) - 2(g + 2) holds on the
  doubling-ray approach 2^g r_1 into the minimal entry
  r_1 = 2^31 - 28 at g = 0..11: the k = g + 2 core term IS the max
  there — the ramp is attained, not merely bounded.

A shift control keeps the ramp honest: on the same ray the shift-5
ledger shows NO ramp (the core class is +7-deep, not +5-deep; at
g = 10 the D3_5 value sits below the +7 ramp floor). The
pre-payment is the second germ's, not a shift-generic artifact.

## Lemma CP2 — the value ceiling

*Claim.* D3_s(x) <= 3 log2(x + s) for every positive integer x and
every s >= 1; exact integer form 2^{D3_s(x)} <= (x + s)^3.

*Proof.* One step of T moves the shifted value x + s as follows.
Even x: T(x) + s = (x + 2s)/2 <= x + s, since x >= 0. Odd x:
T(x) + s = (3x + 1 + 2s)/2 <= (3/2)(x + s), since s >= 1. So
T^k(x) + s <= (3/2)^k (x + s) for every k, and

3 v_2(T^k(x) + s) - 2k <= 3 log2(T^k(x) + s) - 2k
<= 3 log2(x + s) + k (3 L3 - 5) <= 3 log2(x + s),

the last step by 3 L3 < 5, certificate 3^3 < 2^5. Taking the max
over k gives the claim; the integer form follows because D3_s(x)
is an integer. QED.

*Equality at the class floors.* At x = 2^v - 7 (odd and positive
for v >= 3): the k = 0 term reads 3 v_2(x + 7) = 3v, and the
ceiling is 3 log2(2^v) = 3v, so D3_7(2^v - 7) = 3v exactly
(machine: v = 5..40). The ceiling is tight on an infinite family;
its exponent is load-bearing (machine control: the exponent-2 form
2^{D3_7} <= (x + 7)^2 fails at v = 29).

*The funnel.* Combining CP1 and CP2 at a point g steps before a
depth-(N - 1) core: 3 log2(x + 7) >= D3_7(x) >= 3(N - 1) - 2g, so
log2(x + 7) >= (N - 1) - (2/3)g. Deep entries are visible only
from already-large values: at the boundary, a point that reaches a
depth-29 read in g steps satisfies (x + 7)^3 >= 2^{87 - 2g}
(machine: all 510 minimal preimage classes at g = 1..8 — for each
parity word w of length g the approach class is one residue mod
2^{29+g}, transport verified by direct T-iteration).

*Honesty remark (why the funnel is not an orbit wall).* From
below, raw growth dominates the funnel: an odd step multiplies
x + s by at most 3/2, i.e. gains at most L3 - 1 bits, so closing a
value deficit of d bits needs at least d/(L3 - 1) steps — while
the funnel only demands the deficit close at 2/3 bit per step, and
3(L3 - 1) < 2 by the SAME certificate 3^3 < 2^5. Any orbit that
grows fast enough to matter meets the funnel automatically: the
funnel's content is what the s5 potential does on the approach
(instrument-side), not a new constraint on orbits.

## Theorem FS — fixed-shift constancy at the residency ladder

*The ladder.* The residency ladder of the (19, 30) cell (bare row
L322) is the family of rungs r_m == x_per mod 2^{mN+1}, m >= 1 —
the positive integers that agree with the cycle core 2-adically to
depth mN + 1, i.e. sit m full periods deep in the cell. Machine
anatomy (all re-derived from (a, b) alone): r_m =
(-a b^{-1}) mod 2^{mN+1}; r_1 = 2^31 - 28 is the minimal entry
(entry price 2^{N+1} - 28, bare row L307); each rung is an entry
(r_m == -28 mod 2^{N+1}); two halvings give the odd core
core_m = r_m / 4; and the r_2 orbit returns to the entry class
after one period (x_30 == -28 mod 2^31) with 19 odd steps among
the first 30 — the double-entry witness of CC(iv).

*Claim.* For every fixed integer shift s >= 1:
v_2(core_m + s) = v_2(4sb - a) - 2, an m-independent constant, for
every m with mN - 1 exceeding that constant.

*Proof.* From r_m == x_per mod 2^{mN+1} and v_2(x_per) = 2 (as a
2-adic integer: v_2(a) = 2, b odd), core_m = r_m / 4 satisfies
core_m == x_per / 4 mod 2^{mN-1}. Hence core_m + s ==
x_per/4 + s mod 2^{mN-1}, and the valuation of the nonzero
rational on the right (x_per is not an integer, so x_per/4 + s is
never 0) is

v_2(x_per/4 + s) = v_2((4sb - a) / (4b)) = v_2(4sb - a) - 2,

b being odd. Whenever this constant is < mN - 1, the congruence
pins v_2(core_m + s) to it exactly. QED.

*The table.* At s = 7: 28b - a = -2^31 * 9, so the constant is
31 - 2 = 29 = N - 1 — the deep column IS the second germ's entry
read at the core, restated as the statement
"x_per == -28 mod 2^{N+1}" read at the core. At every other odd
s <= 15 the constant is <= 3 (machine: s = 1, 3, 5, 9, 11, 13, 15
read 1, 2, 1, 1, 2, 1, 3).

*Consequence.* The residency index m is invisible to every
fixed-integer-shift germ: D3_7 — and every enrichment of the
committed stack by fixed integer shifts — reads the same
3(N - 1) = 87 entry bump at every rung of a ladder whose value
floor grows by more than 2^N per rung. Residency is FREE in the s5
ledger.

## Corollary TG — the third germ, the countdown

The residency datum migrates one level up. Since b x_per + a = 0,
the rational-shift germ measures 2-adic distance to the cell's odd
core x_per/4:

v_2(4bx + a) = v_2(b (4x - x_per)) = 2 + v_2(x - x_per/4),

so reading the germ v_2(4bx + a) at an orbit point reads how deep
the point still agrees with the periodic core — REMAINING
residency. On the r_m orbit at the i-th core (orbit index 2 + iN,
i = 0..m-1), the point has m - i periods of agreement left, and
the reads confirm the countdown (machine, on computed orbit points,
not constructed residues):

v_2(4b x_{2+iN} + a) >= N(m - i) + 1,

exact reads 61/31 at m = 2, 92/62/32 at m = 3, 121/91/61/31 at
m = 4 — a near-exact countdown in steps of N = 30. A perturbation
control pins core-specificity: the wrong-core shift a + 4b (reading
x_per/4 - 1 instead of x_per/4) is shallow at the deep rungs
(v_2(4bx + a + 4b) < 91 at the m = 3 first core).

The instrument class that prices residency therefore carries the realized cores'
RATIONAL shift menu {a_cell / (4 b_cell)} — the lane's shift-set thesis at the
rational level — and every realized core is a minus-side rational, so the menu
is sign-consuming there. No such instrument is registered by this row: a
rational germ instrument (an s6) runs the full admission bar before any theory —
the
[[research/wall/wallb/connector/prepayment_ledger_l331/doors/s6_residency_reader/_index|s6_residency_reader]]
door records the staged protocol.

## Theorem CC — the ledger, assembled

(i) PRE-PAYMENT is CP1 at the entry read, with the germ(-1)
contrast making it a confrontation: on the witness, the committed
first-germ stack reads both cores as generic shallow data (D3 = 3
at both) while the shift-7 channel reads 87 and 90 — the approach
is invisible at shift 1 and pre-paid at shift 7.

(ii) FUNDING is CP2: log2(x + 7) >= D3_7(x)/3 pointwise, so every
pre-paid value is funded by the value itself, and the from-below
reading is growth-dominated (the honesty remark) — the ledger
never claims an orbit wall.

(iii) RESIDENCY SPLIT is FS against the ladder anatomy: the +7
entry bump is the constant 3(N - 1) at every rung while the
residency pin deepens as mN + 1 — s5 taxes entries, not
residency; the residency ledger is readable only at the rational
shifts (TG).

(iv) CYCLE LEDGER (machine, exact, at the r_2 witness): over the
double-entry cycle from the first core x_2 to the second core
x_32 (N = 30 steps), the value gain is one tight period,
19 L3 - 30 in (1/9, 1/8), certified by the two power compares
x_32^72 > x_2^72 2^8 and x_32^8 < x_2^8 2^1; the order reads are
Delta D3 = 0 (3 -> 3) and Delta D3_7 = +3 (87 -> 90); and the s5
response at beta_7 = 5/272 is POSITIVE by one integer compare at
the common denominator 816 (816 = lcm(24, 272); ledger shift
170 dD3 + 15 dD3_7 = +45 LCD units; the compare
x_32^816 2^45 > x_2^816 decides it). A same-cell corridor cycle
moves s5 UP by its raw value gain plus the small ledger shift —
no residency tax, consistent with (iii). The witness's second-core
read is deeper than the class pin (the congruence pins >= 29; the
witness reads 30, whence D3_7(x_32) = 90 = 3 * 30): witness data,
disclosed as such.

NAMED CONSEQUENCE. Corridor-resident divergence pays the s5
pre-payment at every entry and is residency-taxed by no
fixed-integer-shift functional. What closes the corridor lane must
read the realized-core rational shift menu {a_cell / (4 b_cell)},
minus-side. This is a pointer, not a registration.

## Addendum PV — the 27/17 pivot

Let c = log2(124/41), the rate constant of the corridor mean-lag
wall ([[theory/wall/value_floors/L310_blindness_boundary/_index|L310]],
[[theory/wall/value_floors/L311_cone_nesting_death/_index|L311]],
[[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]]). Note
L3 < c (the c-side certificate
below and 3^17 < 2^27 give L3 < 27/17 < c).

*The spine.* The continued fraction of L3 begins
[1; 1, 1, 2, 2, 3, ...]: the convergents 1, 2, 3/2, 8/5, 19/12,
65/41 alternate around L3, each side certified by one integer
power compare (3 > 2; 3 < 4; 9 > 8; 3^5 < 2^8; 3^12 > 2^19;
3^41 < 2^65; and the next-term witness 3^53 > 2^84 for 84/53).
Running the standard recurrence p_k = a_k p_{k-1} + p_{k-2} on the
certified terms lands the convergents at (19, 12) and (65, 41) and
the intermediate (semiconvergent) fractions between them at
(27, 17) and (46, 29) — so 27/17 is the first upper semiconvergent
of L3 past 8/5, and 3^17 < 2^27 certifies 27/17 > L3.

*The bracket.* 30/19 < L3 < 27/17 < c holds by three integer power
compares: 3^19 > 2^30, 3^17 < 2^27, and 124^17 > 41^17 2^27. The
tight ladder N/O = 3/2 + 3/(2O) crosses L3 exactly at this
semiconvergent: the cell (17, 27) is subcritical (3^17 < 2^27) and
dead as a realizer (the killed floor of bare row L307), while
(19, 30) is supercritical (3^19 > 2^30) and realized.

*Minimality.* For each denominator q < 17 there is exactly one
candidate separator: the minimal p with 2^p > 3^q (L3 is
irrational, so no tie). Machine sweep: every such p/q fails
p/q < c (the compare 41^q 2^p >= 124^q holds for all q < 17), so
no rational with denominator below 17 lies in (L3, c): 27/17 is
the minimal-denominator separator. 46/29 and 65/41 also separate
(124^29 > 41^29 2^46; 3^41 < 2^65 with 124^41 > 41^41 2^65); 27/17
is canonical by minimality, not uniqueness.

*Consequences.* (a) The admission verdict's absorption margin
K(L3 - 27/17) (Lemma AB of
[[theory/wall/wallb/connector/L323_s5_bar_verdict/_index|L323]], exact
identity 13/8 - 5/136 = 27/17) measures s5's deep-face response
against the dead cell's ratio from BELOW. (b) The mean-lag
threshold arithmetic sits on the same rational from ABOVE: the
pair identity 27(2c - 3) - 3c = 3(17c - 27) is a linear identity
in c (both sides are 51c - 81), so the two threshold forms are one
statement, decided by the certificate 124^17 > 41^17 2^27. (c)
That certificate is pure integer arithmetic — it needs no realizer
at (17, 27), so the (17, 27) kill does not touch it: the mean-lag
wall's arithmetic is sound with the dead cell dead. Both walls
meter distance to the tight ladder's criticality crossing, and the
crossing sits at the canonical separator of L3 from c: the
interaction is structural, not numerological.
