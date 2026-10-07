---
name: theory/wall/wallb/d1/L298_floor_word
desc: |
  L298 (the floor word): inside a segment the parity word alone
  determines v, D3, and the pd set (profile collapse); every
  ramp-tight cell carries EXACTLY ONE admissible word, the
  period-3 head W*(O) = 0 1 (011)^((O-1)/2), which threads every
  committed wall jointly (telescope Sum Q = 2N exact, first-pd
  pin met at offset 2); the census (N <= 45) first branches at
  the non-tight cell (22, 35) = 12 words. The M = 2 escape at
  ramp-tight cells is word-determined and periodic. Proved;
  map: T, q = 3 only.
tags: []
sources: []
id: L298
statement: |
  q = 3 throughout; no general-q claim. T is the 2-branch map
  T(x) = (3x+1)/2 for odd x, x/2 for even x (the shared tools
  package fixes the definitions); v(x) = v_2(x+1); D3(x) =
  max_k (3 v(T^k x) - 2k) (finite by the certified-stopping
  evaluator, L304's conventions); pd time = point with
  D3 = 3v; COAST = pd point with D3 = 0 (even); SEGMENT =
  window between consecutive coasts (N steps, O odd interior
  steps, interior offsets 1..N-1); FUNDED = the cell arithmetic
  41^O 2^N <= 124^O with odd points >= 41 (L295's FR1(b)
  ledger); RAMP constraint set = L296's RC1 at depth cap M = 2
  (offset-1 point even; maximal 1-runs of length <= 2; a run of
  length L entering at offset k has 3L <= 2k). THE FLOOR WORD,
  four acts.
  WD0 (PROFILE COLLAPSE): inside a segment the interior parity
  word alone determines v, D3, and the pd set at every offset:
  v = 0 at every even point; a maximal 1-run of length L
  entering at offset k has entry depth exactly L and depths
  L, L-1, ..., 1 along the run (L265's RL1); and D3 obeys the
  exact backward recursion D3(x_j) = max(3 v(x_j),
  D3(x_{j+1}) - 2) started from 0 at the end coast, which
  computes the TRUE orbit D3 at every in-segment offset (every
  term beyond the end coast is dominated by the coast's own
  certificate). Hence every committed wall becomes a WORD
  predicate.
  WD1 (TIGHT-CELL UNIQUENESS): at every ramp-tight cell -- odd
  O with N = (3O + 3)/2 -- exactly ONE word satisfies the ramp
  constraint set: W*(O) = 0 1 (011)^((O-1)/2) on interior
  offsets 1..N-1. Uniqueness holds at EVERY odd O >= 1, funding
  unused. Funding cuts the ladder at its floor: the tight cell
  is DEAD at every odd O <= 15 and ALIVE at every odd O >= 17
  (exact compares 124^O vs 41^O 2^((3O+3)/2); upward closure
  because the funded margin is affine in O with slope
  log2(124/41) - 3/2, positive by exactly the committed compare
  15376 > 13448, i.e. 124^2 > 41^2 2^3).
  WD2 (THREADING): W*(O)'s WD0 profile passes every committed
  wall jointly at the verified ladder cells: segment-definition
  walls (D3 > 0 at all interior offsets; the start coast
  closes, D3(x_1) = 1 <= 2); eventual-regime walls (first pd at
  offset 2 with v = 1 = floor(4/3) -- the CP1 pin met (L294);
  realized pd-gaps all in {1, 2} <= 3 -- L295's FR2(b)); depth
  cap v <= 2 at every pd time; cone ledger (L296's RC0 hop
  quanta Q = 2 Delta k - 3 Delta v realized in {1, 5}, none
  negative, telescope Sum Q = 2N EXACT -- 54 at the floor
  cell). The profile is pd-SATURATED: every interior odd point
  is present-dominated; the fd points are exactly the interior
  evens; the arrival ladder is the pinned 1, 2, 1, 2, ... .
  WD3 (FIRST-MULTIPLICITY CENSUS; cap N <= 45 LOUD): within the
  cap the funded ramp-admissible cells are the tight ladder
  (17, 27), (19, 30), (21, 33), (23, 36), (25, 39), (27, 42),
  (29, 45) plus the non-tight cells (22, 35), (24, 38),
  (26, 41), (27, 43), (28, 44). Every tight cell carries
  EXACTLY ONE full-wall word; branching first OPENS at the
  first non-tight funded cell (22, 35) (ramp slack
  2N - 3 - 3O = 1) with exactly 12 words; the slack-1 cells
  (22, 35), (24, 38), (26, 41), (28, 44) count 12, 13, 14, 15
  -- arithmetic in O -- and the first slack-2 cell (27, 43)
  jumps to 117.
  FORCED CONSEQUENCE: on any divergent integral T-orbit in the
  pure-(III) regime at depth cap M = 2, eventually every funded
  segment realizes some funded ramp-admissible cell (L296's
  RC2 corridor constraints; the census MAPS those cells only up
  to its N <= 45 fence), and every funded segment realizing a
  ramp-tight cell walks EXACTLY W*(O): the M = 2 escape at the
  corridor floor is WORD-DETERMINED and its schedule PERIODIC.
  NOT CLAIMED (load-bearing): no realization claim -- natural
  batteries realize no funded M_seg <= 2 segment, while L295's
  realized-witness addendum exhibits five engineered integers
  realizing a funded floor segment at the tight cell (19, 30),
  each walking W*(19); whether a divergent tail can walk the
  funded M = 2 corridor is OPEN (L295's fence); the census cap
  N <= 45 is a fence, cells beyond it unexamined (tight-ladder
  uniqueness alone is proved for all odd O); non-tight words are
  COUNTED, not characterized; "eventually" inherits FR2's
  exception horizon -- a word failing an eventual-regime wall is
  killed on the eventual regime only [map: T, q = 3]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T02:00:00Z
updated: 2026-10-07T22:08:35Z
---

# theory/wall/wallb/d1/L298_floor_word

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L298_floor_word/_proof|_proof]]: Proof of L298 (the floor word): WD0 by the run-depth identity
and domination of the backward D3 recursion at the end coast;
WD1 by the disjoint block covering going tight at ramp-tight
cells; WD2 by exact profile verification plus the affine-margin
funding boundary; WD3 by exhaustive census within its fence;
the forced consequence by composing the corridor constraints
with WD1.

[[theory/wall/wallb/d1/L298_floor_word/evidence/_index|evidence/]]: Machine evidence for L298: WD0 collapse against orbit truth on
a fresh battery (with a perturbed-recursion control), WD1
uniqueness by two independent enumeration methods including the
full 3,124,550- and 20,030,010-word brutes, the exact funded
ladder boundary with its slope certificate, WD2 threading
values, and the WD3 census with all counts. Exact integers
everywhere. Quick ~1 s, full ~2 min, exit 0 = green.

***

**Significance.** The door-1 corridor program's crystallization
theorem: at the funded M = 2 corridor floor the escape shape is not
merely narrowed -- it is unique. The corridor arithmetic (L296, prose
cite) had cut the funded depth-cap-2 regime down to a sparse ladder of
cells with floor (17, 27); this claim asks what lives there and
answers: exactly one word per ramp-tight cell, the period-3 head
W*(O) = 0 1 (011)^((O-1)/2), and that word survives every committed
wall jointly. The enumeration problem collapses first (WD0): the walls
read a (word x depth-profile) pair, but the profile is a function of
the word inside a segment, so admissibility is one-dimensional. The
uniqueness (WD1) is then a block-covering argument going tight exactly
at ramp-tight cells, and the census (WD3) locates the first cell where
multiplicity opens, (22, 35), with visible slack-1 arithmetic in its
counts. Downstream, the periodicity of the forced escape word is what
the schedule-cycle bridge
([[theory/wall/wallb/d1/L307_schedule_cycle_bridge/_index|L307]]) prices
against integral realization.

**Conventions.** T-steps throughout; v, D3, pd, coast, segment as in
the statement; the lemma labels FR0/FR1(b)/FR2/FR3 are L295's,
RC0/RC1/RC2 are L296's, CP1 is L294's, RL1 is L265's, the
certified-stopping potential M1 is L304's, and the per-step D3
recursion W2(i) is L241's -- all consumed as definitions and cited in
prose (bare ids), never re-derived here. "Ramp-tight" means the RC1 inequality 3O <= 2N - 3
holds with equality: N = (3O + 3)/2, odd O. "Full-wall" means the
ramp set plus every WD0-collapsed committed wall of WD2's list. Every
committed sign decision is an exact integer comparison.

**Scope.** q = 3, the door-1 committed domain. WD1's uniqueness is
unconditional word combinatorics (funding unused); the funded-ladder
boundary (dead odd O <= 15, alive odd O >= 17) is exact cell
arithmetic; WD2 is certificate-level verification of one word's
profile; WD3 is machine-exhaustive within its loud N <= 45 fence. The
what-is-NOT-claimed block is part of the committed content: in
particular the realization fence -- natural orbit batteries contain no
funded M_seg <= 2 segment, while L295's realized-witness addendum
exhibits five engineered integers (least x_0 = 6,442,450,916) that
realize a funded floor segment at the tight cell (19, 30), each on
the word W*(19) as WD1 requires; whether a divergent tail can walk the
funded M = 2 corridor stays open (L295's not-claimed item (1); see
[[research/wall/wallb/d1/floor_word_l298/doors/floor_realization/_index|the
realization door]]); and the census fence -- beyond N = 45 the
alive/count data is not computed
(see [[research/wall/wallb/d1/floor_word_l298/doors/census_beyond_fence/_index|the
census door]]).

**Area frame.** [[theory/wall/_index|The wall chapter's narrowing carried to
crystallization: at the funded corridor floor the escape shape is not
merely graded but unique — one period-3 word threading every committed
wall jointly — so the face's open realizability question acquires a
single concrete target instead of a class]].

**Standing.** Proved (see [_proof.md](_proof.md)); every load-bearing
numeric is exercised by this claim's evidence in exact integer
arithmetic, including the full brute-force enumerations at (17, 27)
(C(26, 17) = 3,124,550 words) and (19, 30) (C(29, 19) = 20,030,010
words) in the full profile. Two precision points are part of the committed surface,
both instructive: the forced consequence deliberately says "some
funded ramp-admissible cell" rather than "some cell of the census" --
funded segments can be longer than the census fence, so the census
only MAPS the cells it reaches; and the tight-ladder kill is
machine-checked at every odd O <= 15 individually, with the
upward-closure argument spelled (the affine margin's slope positivity
is FR3's own committed compare 15376 > 13448), so no odd O is settled
by interpolation. A consistency observation worth keeping: within the
joint wall set at M = 2, the CP1 pin and the FR2(b) gap cap are
ENTAILED by the segment-definition walls (a non-pd prefix forces
D3(x_1) = 3v(p) - 2(p - 1) in (0, 2], pinning v(p) = floor(2p/3);
runs <= 2 cap pd-free gaps at 3) -- the walls are mutually
consistent, and the pin/gap checks are data fidelity rather than
independent cuts at this depth cap. On 2026-10-07 the Scope paragraph
and the realization Roadmap item were corrected to report L295's five
realized witnesses at (19, 30). On 2026-10-07 the statement's
not-claimed realization clause was corrected from "whether any
integral orbit realizes a funded floor segment is OPEN" to five
engineered integers realizing one at the tight cell (19, 30) on
W*(19), natural batteries realizing none, and only whether a divergent
tail can walk the funded M = 2 corridor OPEN (L295, "Realized
witnesses" addendum and not-claimed items (1) and (4)). On 2026-10-07
the (19, 30) brute count was corrected from 10,015,005 to
C(29, 19) = 20,030,010, the number of words the evidence enumerates, and
the W2(i) recursion was attributed to L241 rather than L304. On 2026-10-07
the same count was corrected from 10,015,005 to 20,030,010 at its remaining
sites, the evidence page's summary (which the evidence row above repeats)
and run note and the evidence script's docstring and check label, as the
script's enumeration over combinations(range(29), 19) fixes; the script's
checks are unchanged.

## Roadmap

- [x] Proved: WD0 profile collapse (walls become word predicates), WD1
  tight-cell uniqueness -- W*(O) = 0 1 (011)^((O-1)/2) at every odd O,
  funding cutting the ladder at odd O >= 17 -- WD2 joint threading,
  and the WD3 census within its loud N <= 45 fence; tier 0,
  author-recorded.
- [x] Evidence green: exact integers throughout, including the full
  brute-force enumerations at (17, 27) and (19, 30) and two
  independent uniqueness methods.
- [ ]
  [[research/wall/wallb/d1/floor_word_l298/doors/floor_realization/_index|floor_realization]]
  -- realization of funded floor segments: L295's addendum exhibits five
  engineered integers realizing one at (19, 30), each walking W*(19) exactly;
  whether a divergent tail can walk the funded M = 2 corridor is open.
- [ ]
  [[research/wall/wallb/d1/floor_word_l298/doors/census_beyond_fence/_index|census_beyond_fence]]
  -- the alive/count census beyond N = 45, and a characterization of the counted
  non-tight (slack-s) words.

**Next:**

1. Work the realization door through the 2-adic entry price of tight
   cells -- the periodicity of W*(O) is exactly what the
   schedule-cycle bridge (L307) prices against integral realization.
2. Characterize slack-s words: test whether the affine slack-1 counts
   (12, 13, 14, 15) persist as closed-form multiplicity or degrade
   chaotically as the corridor widens.
3. Extend the census beyond the N <= 45 fence -- mechanical, with
   growing enumeration cost.

## Research

Approaches and exploratory work concerning L298 are collected in
[[research/wall/wallb/d1/floor_word_l298/_index|its research collection]].
