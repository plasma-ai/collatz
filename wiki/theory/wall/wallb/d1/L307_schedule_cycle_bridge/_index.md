---
name: theory/wall/wallb/d1/L307_schedule_cycle_bridge
desc: |
  L307 (the schedule-cycle bridge): realizing a ramp-tight cell
  (O, N) forces x_0 == -28 mod 2^(N+1) -- entry price
  2^(N+1) - 28, the class 2-adically anchored at the transported
  3n-1 minus cycle {5, 7, 10}; the subcritical pinch kills the
  corridor floor cell (17, 27) (quotient 599450 exact) and every
  subcritical census cell, moving the realized floor to (19, 30)
  supercritical; the core integrality ladder (0 1^M)^inf ends at
  M = 2. Proved; map: T, q = 3 only.
tags: []
sources: []
id: L307
statement: |
  q = 3 throughout; no general-q claim. Conventions of L295/L296/
  L298 bind unchanged: T is the 2-branch map T(x) = (3x+1)/2 for
  odd x, x/2 for even x (the shared tools package fixes the
  definitions); T_- is the 3n-1 companion (3x-1)/2 / x/2 on
  positive rationals; SEGMENT, FUNDED = 41^O 2^N <= 124^O with
  odd points >= 41 (L295's FR1(b)), RAMP-TIGHT cell = odd O with
  N = (3O + 3)/2, W*(O) = 0 1 (011)^((O-1)/2) (L298's WD1 word),
  and "realize" is the eventual-regime sense of L296's RC1
  constraint set (inside FR2's exception horizon nothing here
  applies). Following a parity word u acts affinely:
  x_b = (3^k x_0 + c_u)/2^b with k = ones(u), b = len(u), c_u =
  Sum over 1-positions i of 3^(ones after i) 2^i (L261's Theorem
  B display; L260's T1/T2 give the word-residue bijection and the
  sign transport). THE SCHEDULE-CYCLE BRIDGE, four acts plus a
  census.
  BR0 (CYLINDER FLOOR ON THE TIGHT LADDER): a positive integral
  T-orbit segment realizing the ramp-tight cell (O, N) carries
  the forced letters u(O) = 0 || W*(O) || 0 at offsets 0..N, and
  x_0 == -28 mod 2^(N+1), hence x_0 >= 2^(N+1) - 28 =
  2^((3O+5)/2) - 28 -- the ENTRY PRICE of the tight cell. The
  minimal class member realizes u(O) (machine, every odd O in
  3..29), so the floor is exact AS A CYLINDER FLOOR: the price is
  a necessary-condition floor from the letter string alone --
  coast conditions at the segment ends are NOT imposed, so the
  floor holds over a superset of the realizers and every kill
  built on it is sound; whether the minimal member starts an
  actual segment is not claimed. As O grows the classes contract
  2-adically to -28, whose T-orbit falls into the minus cycle
  {-5, -7, -10} -- under L260's sign transport, the 3n-1 cycle
  {5, 7, 10}: the tight escape ladder is 2-adically ANCHORED two
  halvings above the minus-sign cycle. Worked O = 3 instance:
  x_0 = 100 = 2^7 - 28, orbit 100 -> 50 -> 25 -> 38 -> 19 -> 29
  -> 44, with 25 == -7 mod 32.
  BR-P (SUBCRITICAL PINCH): on a SUBCRITICAL cell (3^O < 2^N)
  funding is an exact upper bound -- x_N >= x_0 iff
  x_0 (2^N - 3^O) <= c_u, the forced word's own positive rational
  fixed point. Against BR0's floor this is a two-sided integer
  squeeze: a funded integral realizer exists only if
  (2^(N+1) - 28)(2^N - 3^O) <= c_u.
  BR-K (FLOOR-CELL KILL): the corridor floor cell (17, 27) admits
  NO funded integral realizer -- floor = 2^28 - 28 = 268435428,
  D = 2^27 - 3^17 = 5077565, c_u = 2273747284, and the squeeze
  fails with kill quotient floor * D // c_u = 599450 EXACT;
  funding caps any walker of W*(17) at x_0 <= c_u/D, the forced
  word's fixed point, which lies in (447, 448) -- far below the
  cylinder floor 2^28 - 28. The same
  per-word test kills EVERY admissible word at the two
  subcritical multiplicity cells of L298's census: all 12 words
  at (22, 35) (min integer margin floor * D - c_u =
  16711986441890037760) and all 117 at (27, 43) (min margin
  231190447133024445267968). COROLLARY (within the census fence
  N <= 45): every subcritical funded ramp-admissible cell is
  realization-DEAD for funded segments; the REALIZED funded
  M = 2 corridor is SUPERCRITICAL only, and its realized floor
  moves to the first supercritical tight cell (19, 30), entry
  price 2^31 - 28 = 2147483620.
  BR-M (EXTREMAL-CORE INTEGRALITY LADDER): the depth-M ramp core
  (0 1^M)^inf -- the periodic tail of the M-extremal ramp word --
  has 2-adic realizer x_M = 2 (3^M - 2^M) / (2^(M+1) - 3^M) IN
  LOWEST TERMS (the numerator-denominator pair sums to 2^M and
  the denominator is odd, so they are coprime). Hence: (a) x_M is
  integral iff |2^(M+1) - 3^M| = 1 iff M in {1, 2} -- M = 1 gives
  x_1 = +2, the trivial PLUS cycle {1, 2}, subcritical; M = 2
  gives x_2 = -10, the MINUS cycle {5, 7, 10}, supercritical. The
  integral core ladder TERMINATES AT M = 2, its last rung is the
  minus cycle, and the realizer's sign flips exactly where the
  ladder crosses criticality (2^(M+1) - 3^M = +1 at M = 1, -1 at
  M = 2). (b) For M >= 3 the core is a strictly RATIONAL
  minus-side cycle with odd denominator 3^M - 2^(M+1) >=
  11 * 3^(M-3) (induction: g_(M+1) = 3 g_M + 2^(M+1), machine
  M <= 60 with the step law to M = 200): NO integral orbit on
  either sign eventually realizes a depth->=3 core (L260's T1
  rigidity -- an eventually-periodic word makes the tail integer
  equal the realizer). The M = 3 instance: realizer -38/11, the
  denominator-11 rational 3n-1 4-cycle {19/11, 23/11, 29/11,
  38/11}; prefix price 2^l <= 11x + c with c in {19, 23, 29, 38}
  by phase -- phase-uniform 2^l <= 11x + 38. BR-M prices CORES
  (infinite periodic tails), not finite ramp words.
  BR-C (CRITICALITY CENSUS + CF CORNER; exact compares):
  supercritical iff 3^O > 2^N; on tight cells this reads
  9^O > 8^(O+1), true iff O >= 18 ((9/8)^O strictly increases, so
  the O = 18 instance settles every larger O), hence odd O >= 19:
  (17, 27) is the UNIQUE subcritical funded ramp-tight cell over
  ALL odd O. L298's alive non-tight cells split (22, 35) SUB
  (margin 2978678759) / (24, 38) SUPER / (26, 41) SUPER /
  (27, 43) SUB (margin 1170495537221) / (28, 44) SUPER. With
  BR-K, the SURVIVING set (un-killed; no realization asserted)
  within the fence is {tight, odd O >= 19} u {(24, 38), (26, 41),
  (28, 44)} -- all supercritical -- with exact entry prices:
  tight cells 2^(N+1) - 28; non-tight minima over admissible
  words 100801134564 at (24, 38), 171798691812 = 2^37 + 2^35 - 28
  at (26, 41), 3671995711460 at (28, 44); every price > 2^(N-5)
  within the fence. CF corner (context): the floor cell's 27/17
  sits immediately above the convergent 65/41 (integer compare
  27 * 41 = 1107 > 1105 = 65 * 17) -- the same 41 that anchors
  FR1(b)'s funding constant.
  FORCED CONSEQUENCE: on any divergent integral T-orbit in the
  pure-(III) regime at depth cap M = 2, eventually (i) every
  funded segment realizing a RAMP-TIGHT cell realizes a
  supercritical one -- the tight ladder's only subcritical cell
  is its floor (17, 27), O-uniformly over ALL odd O, and BR-K
  kills it -- and pays the exact entry price x_0 = 2^(N+1) - 28
  plus a nonnegative multiple of 2^(N+1), 2-adically anchored at
  depth N + 1 on the transported 3n-1 cycle {5, 7, 10}; (ii)
  every funded segment realizing a NON-TIGHT cell WITHIN THE
  N <= 45 CENSUS FENCE realizes a supercritical one. Non-tight
  subcritical cells BEYOND the fence are not enumerated and not
  killed -- the beyond-fence pinch is open terrain.
  NOT CLAIMED (load-bearing): (1) NO existence claim at any
  supercritical cell -- the entry prices are necessary-condition
  floors (cylinder + funding arithmetic only; coast conditions
  not imposed); L295's realized-witness addendum exhibits five
  engineered integers realizing a funded floor segment at the
  tight cell (19, 30), natural batteries realize none, and
  whether a divergent tail can walk the funded M = 2 corridor is
  OPEN (L295's fence). (2) BR-K's corollary
  inherits the N <= 45 fence: subcritical funded cells beyond it
  are killed only where the per-word pinch is actually run; the
  TIGHT ladder is killed at its every subcritical cell -- exactly
  (17, 27) -- O-uniformly. (3) BR-M prices cores, not finite
  words; the finite-M corridor pricing at M = 3 is L299/L300's
  lane. (4) "Eventually" inherits FR2's exception horizon. (5)
  q = 3 committed domain; general-q core ladders not computed
  [map: T, q = 3]
status: proved
tier: 0
depends_on:
  - L298
created: 2026-07-24T02:10:00Z
updated: 2026-10-07T22:43:23Z
---

# theory/wall/wallb/d1/L307_schedule_cycle_bridge

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L307_schedule_cycle_bridge/_proof|_proof]]: Proof of L307 (the schedule-cycle bridge): BR0 by regrouping the
forced word into a (101)-power and applying prefix rigidity at
the minus-cycle realizer -7; BR-P by the affine window action
under subcriticality; BR-K by exact integer arithmetic per word;
BR-M by the coprimality sum-pair and the tripling induction on
the denominator gap; BR-C by squaring the tight compare and
monotonicity; the forced consequence by composition.

[[theory/wall/wallb/d1/L307_schedule_cycle_bridge/evidence/_index|evidence/]]: Machine evidence for L307: lift and affine soundness with
controls, the cylinder floor 2^(N+1) - 28 at every odd O in
3..29 with brute uniqueness scans, the exact (17, 27) kill
(quotient 599450, margins pinned), the per-word pinch over the
12 + 117 census words, the integrality ladder to M = 200, the
criticality census with exact prices, and the in-vivo prefix
price. Exact arithmetic everywhere. Quick ~0.2 s, full ~0.4 s,
exit 0 = green.

***

**Significance.** The bridge from schedule combinatorics to cycle
arithmetic: L298 proved the M = 2 corridor's escape schedule at
ramp-tight cells is one periodic word, and this claim prices that word
against integral realization. The price is not generic congruence data
-- BR0 identifies the realizer classes as the minus-sign cycle's basin
seen at finite 2-adic depth (the classes contract to -28, two halvings
above the transported 3n-1 cycle {5, 7, 10}), and BR-M shows integral
core anchors exist ONLY at that cycle: the depth-M ladder of ramp
cores holds an integer at M = 1 (the trivial plus cycle) and M = 2
(the minus cycle) and never again. So any functional that prices the
M = 2 corridor floor is reading the sign of the affine constant --
the same sign-consuming object L260 named, now carrying exact value
floors indexed by 2-adic depth. The pinch is the working end: funding
caps a subcritical walker at the word's own rational fixed point
(around 447 at the floor cell), while the cylinder floor demands
2^28 - 28, and the gap -- quotient 599450 -- kills the corridor floor
cell (17, 27) outright. The realized corridor is supercritical-only
with floor (19, 30), and the M = 3 core instance (-38/11, with its
phase-uniform prefix price 2^l <= 11x + 38) is the steer datum for
the M = 3 ramp pair
([[theory/wall/wallb/d1/L299_m3_ramp/_index|L299]],
[[theory/wall/wallb/d1/L300_m3_corridor/_index|L300]]), whose extremal
ramp word cruises on the same (1110) core; neither page cites it.

**Conventions.** T-steps throughout; segment, funded, ramp-tight, and
W*(O) as in [[theory/wall/wallb/d1/L298_floor_word/_index|L298]] (whose WD0
collapse, WD1 uniqueness, and WD3 census this claim consumes); the
lemma labels FR1(b)/FR2 are L295's, RC1/RC2 are L296's, RL1 is
L265's, the realizer/word-residue bijection T1/T2, the sign
transport and the prefix rigidity at every length (T3) are L260's, and
the affine display with its full-period floor (Theorem B(i)/(ii)) is
L261's -- all cited in prose (bare ids), never re-derived here. The M = 3 corridor itself is L299/L300's lane; this
claim reads only the CORES. Every sign decision is an exact integer
comparison; decimals are display only.

**Scope.** q = 3, the door-1 committed domain. BR0's floor is scoped
to the CYLINDER: a necessary-condition price from the forced letter
string, exact as a congruence floor, with segment attainment (coast
conditions at both ends) deliberately not imposed -- the floors hold
over a superset of realizers, which is what makes every kill sound.
BR-C's surviving set is "surviving (un-killed)", not "realized-alive":
no realization is asserted anywhere (L295's fence). The census-side
kill inherits L298's N <= 45 fence; the beyond-fence pinch is the
named open door (see
[[research/wall/wallb/d1/schedule_cycle_bridge_l307/doors/beyond_fence_pinch/_index|the
beyond-fence door]]). The tight-ladder branch carries no fence: BR-C's
monotone compare settles every odd O.

**Area frame.** [[theory/wall/_index|The wall chapter's sign separator given
exact value floors: the unique escape schedule's realizer classes are
2-adically anchored at the transported minus-sign cycle, so any
functional that prices the corridor floor is reading the sign of the
affine constant — the same consumed datum the rigidity theorem named,
now carrying entry prices indexed by depth]].

**Standing.** Proved (see [_proof.md](_proof.md)); every load-bearing
numeric -- the forced residue and entry prices, the kill constants
5077565 / 2273747284 / 599450, the per-word margins, the ladder
denominators, the census split, the CF compare -- is exercised by this
claim's evidence in exact arithmetic. Two precision points are part of
the committed surface, both instructive. First, the forced consequence
is deliberately TWO branches with different scopes: the tight-ladder
branch is O-uniform and unbounded (one subcritical cell exists on the
whole ladder, by monotonicity, and it dies), while the non-tight
branch holds only within the census fence -- collapsing them into one
unbounded clause would overclaim by exactly the unenumerated
beyond-fence cells. Second, the kill data are pinned as exact integers
(the quotient 599450, the two min margins), not as order-of-magnitude
bounds: the evidence recomputes each from its pieces, and the
corollary check is likewise recomputed from the census split plus the
per-cell deaths plus the (19, 30) compares rather than asserted, so
no check in the chain can pass vacuously. On 2026-10-07 the
statement's BR-K reading of the fixed point was corrected from
"c_u/D in (447, 448) -- the only value scale at which a funded walker
of W*(17) could live, and it holds no integer" to "funding caps any
walker of W*(17) at x_0 <= c_u/D, which lies in (447, 448) -- far below
the cylinder floor 2^28 - 28", since funded walkers fill the integers
up to 447 and the kill is the floor exceeding that cap (BR-P's funding
inequality, _proof.md "BR-P" and "BR-K"); the same sentence in
_proof.md "BR-K" was amended to match. On 2026-10-07 the statement's
not-claimed item (1) was corrected from "whether any integral orbit
realizes a funded supercritical cell is OPEN" to L295's five engineered
integers realizing a funded floor segment at (19, 30), natural
batteries realizing none, and only whether a divergent tail can walk
the funded M = 2 corridor OPEN (L295, "Realized witnesses" addendum and
not-claimed item (1)); each of the five lies in BR0's class
-28 mod 2^31.

## Roadmap

- [x] Proved: BR0's cylinder floor on the tight ladder (x_0 == -28 mod
  2^(N+1), entry price 2^(N+1) - 28, anchored at the transported 3n-1
  cycle {5, 7, 10}); the subcritical pinch BR-P with BR-K's kills --
  (17, 27) dead (quotient 599450 exact) and every subcritical census
  cell dead, the realized funded M = 2 corridor supercritical-only
  with floor (19, 30); BR-M's core integrality ladder terminating at
  M = 2; BR-C's criticality census with exact entry prices; tier 0,
  author-recorded.
- [x] Evidence green: exact arithmetic everywhere -- the closed-form
  kill constants recomputed from pieces, the per-word pinch over the
  12 + 117 census words, the ladder to M = 200.
- [ ]
  [[research/wall/wallb/d1/schedule_cycle_bridge_l307/doors/beyond_fence_pinch/_index|beyond_fence_pinch]]
  -- non-tight subcritical funded cells beyond the N <= 45 census fence are
  unenumerated and unkilled; the supercritical-only verdict is fenced on its
  non-tight branch.
- [ ] No existence claim stands at any supercritical cell: the entry
  prices are necessary-condition floors; L295's realized-witness
  addendum exhibits five engineered integers realizing a funded floor
  segment at (19, 30), and whether a divergent tail can walk the funded
  M = 2 corridor is open (L295's fence).

**Next:**

1. Run the per-word pinch beyond the fence: extend the census past
   N = 45 and test whether every subcritical funded cell dies there
   too -- the one open branch of the forced consequence.
2. Attack supercritical realization: the surviving set's exact entry
   prices (every price > 2^(N-5) within the fence, 2-adically anchored
   at the transported minus cycle) are the leverage this row hands any
   realize-or-exclude verdict at the moved floor (19, 30).

## Research

Approaches and exploratory work concerning L307 are collected in
[[research/wall/wallb/d1/schedule_cycle_bridge_l307/_index|its research collection]].
