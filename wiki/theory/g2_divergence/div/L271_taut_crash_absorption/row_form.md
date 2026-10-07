---
name: theory/g2_divergence/div/L271_taut_crash_absorption/row_form
desc: |
  The welded LP row form built on L271: the row set R1-R7, the three
  assembly lemmas (wedge transport to 3x-1; basin-avoidance dichotomy
  with min-anchored windows and exact masks; window corridor forms
  with their parametric vacuity), and the honest record of the
  28-LP assembly at c = +1 -- all FEASIBLE, no kill obtained.
tags: []
sources: []
created: 2026-07-23T22:30:00Z
updated: 2026-10-07T19:37:53Z
---

# theory/g2_divergence/div/L271_taut_crash_absorption/row_form

[[theory/g2_divergence/div/L271_taut_crash_absorption/_index|..]]

***

This page records how the
[[theory/g2_divergence/div/L271_taut_crash_absorption/_index|L271]]
rows were welded into finite window LPs over basin-avoiding orbits,
the assembly lemmas that make the weld legal, and the honest outcome.
Throughout, a **renewal block** is a maximal run of K climb steps
(K >= 0) followed by its terminating crash of depth D >= 2; from
climb start m the crash value n satisfies 2^K (n + c) = 3^K (m + c),
the depth is D = v2(3n + c), and the block image is
m' = (3n + c)/2^D = (3^{K+1}(m + c) - 2^{K+1} c)/2^{K+D}, exactly.
A **window** is w consecutive renewal blocks of a basin-avoiding
orbit; occupation cells are indexed (K, D, s) with s the slack
stratum, s = floor(log2((3n + 1)/(V 2^D))).

## The row set

- **R1** renewal conservation (occupation masses sum to w).
- **R2** the per-block halving/growth accounting identity (drift
  row; sound-sided with a certified rational enclosure of log2 3
  taken in the direction that only weakens the row).
- **R3** the slack floors -- L271 (iii), the row this claim
  contributes.
- **R4** ghost anchors: K consecutive climbs force the class
  n = -c mod 2^{K+1} (Lemma W below), so the class minimum
  2^{K+1} - 1 floors any K-climb cell at c = +1.
- **R5** the corridor demand (Lemma C below) -- assembled OUT: see
  the vacuity record.
- **R6** the wedge deficit rows: 4e <= 7p - 1 on non-descending
  spans, at c = +1 from
  [[theory/spine_potential/L142_syracuse_wedge_price/_index|L142]] (ii)
  directly (its off-base hypothesis holds on every span of a
  basin-avoiding orbit, which never visits 1), and at c = -1 from
  Lemma T below (which is what makes R6 legal at both signs -- the
  twin gate demands every row hold at c = -1 on the (5, 7) cycle).
- **R7** anti-collision stratum counts for all-distinct windows.

## Lemma T (wedge transport to 3x - 1)

For T_-(x) = (3x - 1)/2^{v2(3x-1)} on odd positive x: every
non-descending span (x_p >= x_0 > 0) of p odd steps with total
halvings e satisfies 4e <= 7p - 1, certified by the single integer
comparison 10^4 = 10000 < 10368 = 3^4 2^7.

*Proof.* 3x - 1 < (10/3) x for every x >= 1 (clear denominators:
9x - 3 < 10x). The cleared-span identity of
[[theory/spine_potential/L142_syracuse_wedge_price/_index|L142]] (i) -- the
identity is map-generic, and L142's own scope section states the
derivation of its part (ii) runs verbatim on (3, -1) -- gives
2^e x_p prod x_j = x_0 prod (3 x_j - 1) < x_0 (10/3)^p prod x_j, so
2^e < (x_0/x_p)(10/3)^p <= (10/3)^p. Raise to the 4th power and
compare 10^{4p} < (3^4 2^7)^p: canceling 3^{4p}, 2^{4e} < 2^{7p},
i.e. 4e <= 7p - 1. QED.

No off-base floor is needed at c = -1: the per-factor bound holds
already at x = 1, unlike 3x + 1 where x = 1 gives the exact factor
4. Scope: this transports the DEFICIT (a constraint on ascents)
only; no convergence content transports, and none is claimed --
3n - 1's non-convergence lives in its cycles, which the deficit row
correctly admits (twin period: 4e = 12 <= 13 = 7p - 1; trivial twin
cycle at 1: e = p, and 4p <= 7p - 1 for p >= 1).

## Lemma S (dichotomy, min-anchored windows, exact masks)

(i) **Dichotomy.** Every basin-avoiding T_c-orbit is exactly one of:
**type P** -- eventually periodic; **type D** -- all odd values
pairwise distinct. (A repeated value makes a deterministic orbit
periodic from the first repeat; a bounded orbit repeats by
pigeonhole.)

(ii) **Selection.** For every w: a type-P orbit has a w-block window
starting at a cycle-minimal block boundary (non-descending, since
every later block start is at least the cycle minimum). A type-D
orbit at c = +1 is unbounded, and -- consuming the corpus refinement
that unbounded c = +1 orbits tend to infinity
([[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]] (i), tier 1,
stated on the charter map C: unbounded iff n_k -> infinity; the
bridge to T is one line -- a T-orbit's values are exactly the charter
orbit's odd terms, so only finitely many T-values sit below any bound
once the charter orbit tends to infinity) -- has a tail running-minimum
block boundary from which every w-block window is non-descending and
all-distinct. So every basin-avoiding orbit of either type possesses,
for every w, a window whose occupation vector satisfies rows R1/R2/R6
(plus R7 for type D): case-LP infeasibility would kill the case
outright.

(iii) **No all-climb escape at c = +1 (Lemma W).** K consecutive
climb steps force the start into the class -c mod 2^{K+1} (the
crash-table machinery of L271 (i) applied to depth-1 steps); a
positive integer with n = -1 mod 2^{K+1} for ALL K would be -1 in
the 2-adic integers, impossible for a finite binary expansion -- so
every c = +1 orbit renews forever. At c = -1 the all-climb orbit is
exactly {1}, inside the basin, outside the LP's hypothesis.

(iv) **Exact masks.** Cell (K, D, s) membership and the stratum-aggregated block
transitions are nonemptiness statements of one-residue-class-AP intersections
with exact integer intervals, derived from the block identities above plus the
stratum pins V 2^s <= image < V 2^{s+1}; each mask is decided by a finite
integer computation. (The kappa_D mod-3 image class is deliberately DROPPED from
the transition masks -- a sound relaxation; refining it back in is the mod-3
half of the
[[research/g2_divergence/div/taut_crash_absorption_l271/doors/occupation_refinements/_index|occupation
refinements door]].)

## Lemma C (window corridor forms; the parametric vacuity)

For an all-distinct window of p odd steps with start value x_start
and window-relative prefix ratios R_j = 3^j / 2^{e_j}:

(i) At c = +1: max_{j<p} R_j > (2p - 1)/(x_start (1649/1000)
p^{1/6}), hence > p^{5/6} (1000/1649)/x_start. The derivation
consumes the window-relative renormalized-increase identity
([[theory/spine_potential/L92_renormalized_value_identity/_index|L92]] (i'),
tier 0, author-recorded, at (a, b) = (3, 1) with x_0 = x_start -- the
factors 1 + 1/(3 x_j) exceed 1, so the y_j increase), the
distinct-odd-value packing bound
([[theory/wall/drift/L63_quantified_drift_floor/_index|L63]] (ii), tier 1:
E_p <= 1/2 + (1/6) log k_p on pairwise-distinct odd values -- the
all-distinct window supplies the hypothesis), and the
certified enclosure e^{1/2} < 1649/1000 (one integer comparison,
e < 2.719201; the corridor lineage this row replays is filed at
[[theory/g2_divergence/b1/L189_regime1_window_discrepancy/_index|L189]] and
[[theory/wall/wallb/d1/L225_bs4_corridor_bar/_index|L225]]): the renormalized values
y_j = x_start prod_{i<j} (1 + 1/(3 x_i)) increase and are capped by
the packing bound y_j <= x_start e^{1/2} p^{1/6}, while p distinct
odd positive values contain one >= 2p - 1, so 2p - 1 <= max x_j =
max R_j y_j <= (max R_j) x_start (1649/1000) p^{1/6}.

(ii) At c = -1 (sharper, no packing loss): y_j decreases, so
max_{j<p} R_j >= (max x_j)/x_start >= (2p - 1)/x_start.

(iii) **Vacuity in occupation coordinates -- PARAMETRIC, not structural.** The
demand divides by x_start, and basin-avoidance bounds x_start only from below.
An earlier reading of this clause -- "identically vacuous; windows cannot see
the origin" -- was WRONG and is repaired here: the LP's window class is
min-anchored (Lemma S (ii)), and on a min-anchored window x_start is at most
every in-window block image, so x_start < V 2^{s_min + 1} with s_min the least
OCCUPIED stratum -- an upper bound that occupation coordinates DO see. A sound
occupation-form corridor row therefore exists with no new lemma (per
occupied-stratum threshold t: the window's positive-drift mass, which
upper-bounds max_j log2 R_j, must exceed a certified lower bound of
log2((2w - 1)/((1649/1000) w^{1/6} V 2^{t+1})) whenever any mass sits in
strata <= t). What that row lacks is BITE: it first goes nonvacuous when
w^{5/6} > (1649/1000) 2V, i.e. w ~ 2^40.5 at V = 2^32, far beyond any
exactly-solvable window; at every window the assembly used it is vacuous with
enormous room (exact-integer exhibit even at the minimal start x_start = V:
demands of order 2^45 / 2^55 / 2^65 against supply 2^196). Dropping the row only
RELAXES the LPs, so the all-FEASIBLE verdict below stands a fortiori. The door
this leaves open is a mechanism with bite at feasible window sizes:
[[research/g2_divergence/div/taut_crash_absorption_l271/doors/corridor_anchoring/_index|corridor
anchoring]].

## The assembly record: no kill obtained

The 28 registered c = +1 LPs (V in {2^32, 2^40}; two pre-declared
assembly variants -- aggregate cells, and stratum-aggregated
transition flow; orbit types P and D welded as the honest union
polytope; windows w in {16, 64, 256}; plus a closed cycle stratum)
were ALL FEASIBLE, each verdict carried by an exact-rational ghost
point and independently re-verified from the serialized bytes; a
floating-point hunter agreed with the exact decision on every
instance. Controls ran mechanically BEFORE any c = +1 verdict was
read: the (5, 7) twin occupation point was verified row-by-row on
every c = -1 type-P LP (no wall violation), and the ghost-anchor
rows were shown equality-attained by convergent family members
(2^{K+1} - 1 climbs exactly K and converges) -- ghost rows price
climb, never refute convergents.

The surviving open-window ghost is the constant-itinerary
single-cell spiral (K, D, s) = (1, 2, 0) -- climb 1, crash 2, image
in [V, 2V) -- exactly the
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] S*
ghost-ray shape (the link is the recognition: the LP's survivor is
the corpus's own scale-covariant ghost schedule, not new structure).
Its entire pricing reduces to cell-existence floors: elementary AP
arithmetic carrying the ghost-class minima conjoined with the
elementary V-floor of L271 (iii). R2 carries slack ~0.1699 per
block at the ghost; R6 carries slack 2 - 1/w per block; R7 rows
cannot bind where cell counts vastly exceed w; R5 is vacuous at
every assembled window (Lemma C (iii)). The closed-stratum ghost is
a drift-balanced two-cell mix whose R2-closure margin is exactly
1/10594047737 -- minimal by construction, never zero (the row
carries the lower enclosure endpoint, the mix balances at the upper,
and log2 3 is irrational); that stratum reproduces the Eliahou-type
fractional-cycle pipeline and is control, not claim.

**Disposition.** The weld adds no new pricing at the ghost: in
window-occupation coordinates the row set R1-R7 cannot separate the
signs, and the honest record is that this assembly obtained no kill.
The full verdict is
[[theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/_index|L278]]. One named
family is not an independent row at all: the wedge-at-floor-V row
(n5) collapses into R2 exactly, since 3 + 1/V = 3(1 + 1/(3V)) gives
log2(3 + 1/V) = log2 3 + log2(1 + 1/(3V)). The genuinely distinct
surviving families are recorded as this claim's doors, each with its
exact margin and its honest limitation.
