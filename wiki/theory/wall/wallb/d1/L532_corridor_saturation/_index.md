---
name: theory/wall/wallb/d1/L532_corridor_saturation
desc: |
  L532 (corridor saturation at depth 4): at BOTH M = 4 and M = 5
  the funded corridor is alive = {11} u {N >= 14} with floor
  (7, 11) ramp-tight twice; N = 12 and 13 die by exact margins
  346946836221952 and 9517440447225856 against caps that coincide
  at both depths; and the floor is ETERNAL -- every M >= 4 has the
  SAME corridor, by cone equality below offset 12, the uncapped
  cone cap at N = 13, and monotonicity in M. FR3's density faces
  (4, 5) and (5, 6) die on the ramp. Proved; map: T, q = 3 only.
tags: []
sources: []
id: L532
statement: |
  q = 3 throughout; no general-q claim. T, v, D3, pd, coast,
  SEGMENT, M_seg as in L299's conventions; FUNDED = the cell
  arithmetic 41^O 2^N <= 124^O (L295's FR1(b) ledger, as consumed
  by L300). THE DEPTH-M CONSTRAINT SET is L299's with the run cap
  at M: offset-1 even (FR0), maximal 1-runs of length L <= M, and
  entry gates 3L <= 2k (RL1); O_max^M(N) = the maximum odd count
  over legal words of length m = N - 1 (exact finite DP, a proof
  per cell); O_max^inf(N) = the same with NO run cap (the cone).
  A cell (O, N) is ramp-admissible at depth M iff O <= O_max^M(N).
  The general-M sharp closed form for all N is NOT filed in this
  corpus and is consumed nowhere below; within the checked range
  the caps display (M+1)O <= M(N-1) - c(M) with c(4) = 5 at
  4 <= N <= 60 and c(5) = 8 at 7 <= N <= 60, tight at the floor
  (5*7 = 35 = 4*11 - 9; 6*7 = 42 = 5*11 - 13).
  COROLLARY RC45 (THE CORRIDOR AT M = 4 AND 5, certificate-level):
  (a) KILL BELOW THE FLOOR: every cell with N <= 10 and
  0 <= O <= O_max^M(N) is integer-killed (41^O 2^N > 124^O) -- and
  the kill holds up to the CONE cap, hence at every depth.
  (b) THE FLOOR (7, 11), TWICE TIGHT: 124^7 >= 41^7 2^11 exact
  (margin 124^7 - 41^7 2^11 = 51909916686336), ramp-TIGHT at BOTH
  depths (O_max^4(11) = O_max^5(11) = 7), and O = 7's minimal
  ramp-admissible N is exactly 11 at both -- the floor closes on
  itself twice. Every priced floor of the narrowing program is
  ramp-tight at its own depth: (17, 27) at M = 2, (9, 14) at
  M = 3, (7, 11) at M = 4 and 5.
  (c) NEAR-FLOOR LADDER: for N = 11..17, ALIVE is exactly
  {11, 14, 15, 16, 17} and DEAD exactly {12, 13}, at BOTH depths;
  the ramp caps at N = 12, 13 coincide at both depths (O = 7, 8),
  so the dead margins coincide too:
  41^7 2^12 - 124^7 = 346946836221952 and
  41^8 2^13 - 124^8 = 9517440447225856.
  (d) OPEN ABOVE THE FLOOR: the floor cell's own certificate
  raised to O-th powers funds any cell with 11 O >= 7 N (seventh
  roots preserve order), the witness O = ceil(7N/11) is
  ramp-admissible and funds at every N = 14..21 by exact DP
  compare and at every N >= 22 by the constructive family
  0 1 0 1 1 0 (1 1 1 1 0)^* (legal at every M >= 4 with
  O >= (4m - 9)/5; the boundary (4N - 13)/5 >= (7N + 11)/11 iff
  N >= 22 is two-sided). With (c): alive = {11} u {N >= 14} at
  BOTH depths.
  (e) THE ETERNAL FLOOR (every M >= 4): no legal run of length
  >= 5 fits inside m <= 11 (the entry gate forces k >= 8 and end
  offset >= 12, exact), so O_max^M(N) = O_max^inf(N) for every
  N <= 12 and every M >= 4; the cone caps at N = 12 and 13 are 7
  and 8 against minimal funded O of 8 and 9, so N = 12, 13 are
  dead at EVERY depth; O_max^M(N) is monotone nondecreasing in M,
  so N >= 14 aliveness inherits upward from M = 4 (funding is
  M-free). Hence every M >= 4 has the SAME corridor
  alive = {11} u {N >= 14} and the SAME floor (7, 11): the
  narrowing program SATURATES at depth 4 -- the floors move
  (17, 27) -> (9, 14) -> (7, 11) and then never again -- and NO
  per-segment deficit of ANY size closes the corridor at any
  M >= 4, because the corridor is already M-stationary.
  (f) FR3 FACES: the minimal density-M/(M+1) face cells FUND
  pre-ramp but are ramp-DEAD -- (4, 5) at M = 4
  (124^4 = 236421376 > 90424352 = 41^4 2^5; O_max^4(5) = 2 < 4)
  and (5, 6) at M = 5 (124^5 = 29316250624 > 7414796864 =
  41^5 2^6; O_max^5(6) = 3 < 5) -- the fourth and fifth instances
  of the pattern ((2, 3) died at M = 2, (3, 4) at M = 3).
  NOT CLAIMED (load-bearing): no kill on (III) at any depth -- the
  row prices and saturates the corridor; the openness is
  structural. No realization claim for any corridor cell or word:
  the corridor is certificate-level arithmetic on the constraint
  set. Caps loud: DP tables N <= 60, cone/monotonicity sweeps
  M <= 12, N <= 40 -- the all-N clauses ride the lemmas (floor
  certificate powers; the constructive family), and the all-M
  clauses ride the cone-equality and monotonicity proofs, never
  the tables. The source study's realized funded-cell battery scan
  (which battery cells enter M_seg <= 4 and 5) is NOT carried
  here; L300's fence and battery conventions govern any in-vivo
  reading. Other fences move the floor: everything is FR1(b) at
  fence 41, q = 3 [map: T, q = 3]
status: proved
tier: 0
depends_on:
  - L299
  - L300
created: 2026-07-24T17:50:00Z
updated: 2026-10-07T20:41:04Z
---

# theory/wall/wallb/d1/L532_corridor_saturation

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L532_corridor_saturation/_proof|_proof]]: Proof of L532 (corridor saturation at depth 4): the ramp caps at
M = 4 and 5 by exact finite DP over the constraint set; the kill
table, twice-tight floor (7, 11), ladder and dead margins by
exhaustive integer comparison; openness above the floor by the
floor certificate raised to powers plus a constructive extremal
word family; and the eternal floor by the cone-equality lemma
(no run of length 5 fits below offset 12), the uncapped cone cap
at N = 13, and monotonicity of the ramp cap in M.

[[theory/wall/wallb/d1/L532_corridor_saturation/evidence/_index|evidence/]]: Machine evidence for L532: the ramp DP validated against L299's
proved closed form, the cone-equality and monotonicity sweeps
with the m = 16 falsifier boundary, the kill table up to the
cone caps, the twice-tight floor with exact margin, the ladder
with both dead margins, the open-above witness table with the
constructive family at every truncation, the O-floor, the FR3
face compares, the M = 3 falsifier, and falsifier controls.
Exact integers in every verdict path. Exit 0 = green.

***

**Significance.** The depth-cap narrowing program's terminal datum:
the corridor question at M = 4 and 5 was expected to extend
[[theory/wall/wallb/d1/L300_m3_corridor/_index|L300]]'s pattern one depth
at a time, and instead the arithmetic CLOSES THE WHOLE LADDER --
the two corridors coincide, their common floor (7, 11) is
ramp-tight at both depths, and the cone-equality argument (no
length-5 run fits below offset 12) makes the floor eternal at
every M >= 4. The M = 3 floor (9, 14) filed on L300 is therefore
the LAST floor that moves. The saturation sharpens the program's
standing expectation (L300: "a bounded per-segment deficit narrows but
cannot close the depth-cap-3 regime") into an exact statement: no
deficit of any size closes the corridor at M >= 4, because the
corridor never moves again -- the growing per-depth deficit prices
deep-N density, never the floor. The supercriticality of this floor
is structural: 3^7 = 2187 > 2048 = 2^11 -- the floor cell, the whole
witness family O = ceil(7N/11) (density 7/11 > 1/log2(3)), and every
alive ladder cell sit on the supercritical side, unlike M = 2's
subcritical witness line 17/27 < 1/log2(3).

**Conventions.** T-steps throughout; segment machinery and lemma
labels as on [[theory/wall/wallb/d1/L299_m3_ramp/_index|L299]]'s page:
FR0, FR1(b), FR2, FR3 are L295's, RL1 is L265's, RC2 is L296's --
consumed as definitions, cited in prose, never re-derived. The
mathematical inputs are the depth-M constraint set (FR0 + RL1 +
the run cap) and FR1(b); L296 and L300 enter as the program's
earlier floors (contrast and pattern), L300 additionally as the
funding-ledger consumption shape this row extends. Every committed
sign decision is an exact integer comparison.

**Scope.** q = 3, the door-1 committed domain, fence 41. The
corollary is certificate-level cell arithmetic on the constraint
set plus the saturation lemmas; no orbit is exhibited anywhere.
Eventual clauses on divergent tails inherit FR2's exception
horizon exactly as on L300. The general-M sharp ramp form for all
N (the earlier record's second, max-plus route to these caps) is
not filed in this corpus: this row's caps are exact finite DP
within stated ranges plus the constructive lower-bound family, and
nothing here consumes the unfiled closed form.

**How to verify.** [_proof.md](_proof.md) carries the saturation
argument in full: the DP (validated against L299's proved M = 3
closed form before it is consumed), the exact tables, the funding
and admissibility lemmas, the cone-equality lemma, and
monotonicity. `evidence/main.py` (both modes ~0.1 s) re-runs
everything in exact integer arithmetic: the DP validation, the
cone-equality and monotonicity sweeps with the m = 16 falsifier
boundary, the kill table up to the CONE caps, the twice-tight
floor with its exact margin, the ladder with both dead margins,
the witness table with the constructive family's legality and
count at every truncation, the O-floor, the FR3 face compares, the
M = 3 falsifier (the saturation statement is FALSE there), and
named falsifier controls.

**Area frame.** [[theory/wall/_index|The wall chapter's terminal datum for a
narrowing program: the corridor saturates — every depth cap M >= 4
carries the same corridor with the same twice-ramp-tight floor — so the
standing expectation that a bounded deficit cannot close the regime
becomes an exact statement, with independent scrutiny the one move
left]].

**Standing.** Proved (see [_proof.md](_proof.md)); every
load-bearing numeric -- the kill table, the floor margin
51909916686336, the coinciding caps (7, 8) at N = 12, 13 with dead
margins 346946836221952 and 9517440447225856, the alive ladder,
the witness family, the cone caps, and the FR3 face compares -- is
exercised by this claim's evidence in exact integer arithmetic.
Recorded by its author in this corpus; tier 0 until an independent
fresh-context adversarial verification re-earns the scrutiny
grade. The source study's companion datum -- the realized funded
battery cells at depths 4 and 5 -- is fence-bounded existence data
of a committed orbit battery, not corridor mathematics, and is
deliberately not carried: nothing here is an orbit realization of
any corridor cell. On 2026-10-07 the statement's deficit display was
corrected from the whole checked range to 4 <= N <= 60 at M = 4
and 7 <= N <= 60 at M = 5: the exact DP of `evidence/main.py` puts
N = 2, 3 above the line at both depths and N = 6 above it at M = 5
(O_max^5(6) = 3, clause (f), gives 6*3 = 18 > 17), with the matching
change in [_proof.md](_proof.md) section 1; the display is consumed
nowhere.

## Roadmap

- [x] Proved: the corridors at M = 4 and 5 coincide -- alive =
  {11} u {N >= 14}, floor (7, 11) ramp-tight at both depths -- and
  the floor is ETERNAL at every M >= 4 (cone equality below offset
  12, the uncapped cone cap at N = 13, monotonicity in M): the
  narrowing program saturates at depth 4.
- [x] FR3's density faces (4, 5) and (5, 6) die on the ramp -- the
  fourth and fifth instances of the pattern.
- [x] Evidence green: exact integers in every verdict path, the DP
  validated against L299's proved closed form, the M = 3 falsifier
  and named falsifier controls.
- [ ] Tier 0, author-recorded: an independent fresh-context
  adversarial verification would re-earn the scrutiny grade.

**Next:**

1. Independent adversarial verification -- the mathematics is
   terminal on its own terms (the corridor is M-stationary at every
   M >= 4, so no deeper depth remains to price), leaving scrutiny as
   the one move.
