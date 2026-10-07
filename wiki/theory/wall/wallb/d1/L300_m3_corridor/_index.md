---
name: theory/wall/wallb/d1/L300_m3_corridor
desc: |
  L300 (the corridor at M = 3): funded + ramp force
  (O, N) >= (9, 14); the kill table N <= 13 is exhaustive; the
  floor cell (9, 14) funds exactly (margin 1567162698576281600)
  and is ramp-tight at the tight residue; N = 15 and 16 are dead
  by exact margins; N = 17..23 all alive; every N >= 24 alive by
  the floor cell's own certificate raised to O-th powers -- the
  corridor is STRUCTURALLY OPEN above its floor. Proved; map: T,
  q = 3 only.
tags: []
sources: []
id: L300
statement: |
  q = 3 throughout; no general-q claim. T, v, D3, pd, coast,
  SEGMENT, M_seg as in L299's conventions (the shared tools
  package fixes the definitions); FUNDED = the cell arithmetic
  41^O 2^N <= 124^O with odd points >= 41 (L295's FR1(b)
  ledger); the M = 3 RAMP is L299's RM3 cap: O <= O_max(N) =
  floor((3N - 6)/4) for N >= 4 and N = 2, O_max(3) = 1. RM3 +
  FR1(b) are the ONLY inputs.
  COROLLARY RC3 (THE CORRIDOR AT M = 3, certificate-level): on a
  pure-(III) divergent tail with depth cap M = 3, eventually
  every FUNDED segment satisfies both FR1(b) and the ramp, and
  the exact integer arithmetic of the pair forces O >= 9 and
  N >= 14.
  (a) KILL TABLE: every cell (O, N) with N <= 13 and
  0 <= O <= O_max(N) is integer-killed (41^O 2^N > 124^O; O = 0
  dead by 2^N > 1).
  (b) FLOOR: the first surviving cell is (O, N) = (9, 14):
  124^9 >= 41^9 2^14 exact (margin 124^9 - 41^9 2^14 =
  1567162698576281600), ramp-TIGHT (4*9 = 36 = 3*14 - 6) at the
  tight residue N = 14 == 2 mod 4 -- mirroring the M = 2 floor
  (17, 27)'s ramp-tightness -- and O = 9's minimal
  ramp-admissible N is ceil((4*9 + 6)/3) = 14 exactly: the floor
  closes on itself.
  (c) O-FLOOR: every O <= 8 fails funding at N =
  ceil((4O + 6)/3), its minimal ramp-admissible N for O != 1 (at
  O = 1 the minimal one is the exceptional N = 3, O_max(3) = 1,
  and the cell (1, 3) is dead in the kill table (a):
  41 * 2^3 = 328 > 124), and deadness is monotone upward in N
  (2^N grows, the other factors are fixed) -- O >= 9 forced.
  (d) NEAR-FLOOR LADDER: N = 15 DEAD (at its ramp cap O = 9:
  41^9 2^15 - 124^9 = 3796662914534375424, exact); N = 16 DEAD
  (at its ramp cap O = 10: 41^10 2^16 - 124^10 =
  20224849900967362560, exact); N = 17..23 ALL ALIVE (exact
  integer checks at the per-N minimal funded O).
  (e) OPEN ABOVE THE FLOOR: EVERY N >= 24 is alive -- for
  N >= 24 there is an integer O with 14 O >= 9 N and
  4 O <= 3 N - 6, and any such O funds by the floor cell's own
  certificate raised to the O-th power (ninth roots preserve
  order on positive integers; the interval [9N/14, (3N - 6)/4]
  has length (3N - 42)/28 >= 1 exactly when N >= 24). With (d):
  the alive set at M = 3 is exactly {14} u {N >= 17} within the
  checked range and provably all N >= 24 -- the corridor is
  STRUCTURALLY OPEN above its floor. CONTRAST: at M = 2 the
  survivors near the floor form a sparse ladder; at M = 3 the
  corridor fills in completely from N = 17.
  (f) FR3 FACE: FR3's density-3/4 aliveness cell (3, 4) FUNDS
  pre-ramp (124^3 = 1906624 > 1102736 = 41^3 2^4) but is
  RAMP-DEAD (4*3 = 12 > 6 = 3*4 - 6) -- as FR3's density-2/3
  cell (2, 3) died at M = 2: the narrowing is real at every
  priced depth.
  FORCED CONSEQUENCE: on any divergent integral T-orbit in the
  pure-(III) regime at depth cap M = 3, eventually every funded
  segment is >= 14 steps long and carries >= 9 odd steps with
  its head cone-pinned (offset-1 even; entry gates 3L <= 2k; no
  length-3 run before offset 5); every M_seg <= 3 segment with
  N >= 2, N != 3 pays the six-unit head deficit 3N - 4O >= 6,
  funded or not; and funded segments recur infinitely often
  (L295's FR1(c)).
  THE FENCE (battery datum): no funded M_seg <= 3 segment exists
  in the examined battery (every realized funded 41-fenced
  segment has maximal run length >= 4) -- so the ramp's in-vivo
  calibration runs on UNFUNDED realized segments and this
  corridor is CERTIFICATE-LEVEL arithmetic, never an orbit
  exhibit. A fence-bounded "not found" is a fence datum, never
  non-existence.
  NOT CLAIMED (load-bearing): NO kill on (III) at M = 3 -- the
  row NARROWS (minimum gauge N >= 14, O >= 9, plus the six-unit
  per-segment head tax); it does not close, and the openness is
  structural. Whether a divergent integral orbit realizes any
  alive cell along its tail is OPEN (single funded segments at
  the alive cell (19, 30) are realized: L295's realized-witness
  addendum); no realization claim on any word. "Eventually"
  inherits FR2's exception horizon. Caps loud: ladder table
  N <= 23, witness table N <= 60 -- the all-N >= 24 clause rides
  the LEMMA (proved), not the tables [map: T, q = 3]
status: proved
tier: 0
depends_on:
  - L299
created: 2026-07-24T02:00:00Z
updated: 2026-10-07T20:12:58Z
---

# theory/wall/wallb/d1/L300_m3_corridor

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L300_m3_corridor/_proof|_proof]]: Proof of L300 (the corridor at M = 3): the kill table and
ladder by exhaustive exact integer comparison; the O-floor by
monotonicity of deadness in N; openness above the floor by the
floor cell's own certificate raised to O-th powers, with the
interval-length boundary at N = 24; the forced consequence by
composing RM3 with FR1(b)'s eventual clauses.

[[theory/wall/wallb/d1/L300_m3_corridor/evidence/_index|evidence/]]: Machine evidence for L300: the exhaustive kill table N <= 13,
the (9, 14) floor with its exact margin and triple tightness,
the near-floor ladder with exact dead margins at N = 15 and 16,
the open-above witness table (N <= 40 quick, N <= 60 full), the
O-floor, the FR3 face compares, a fresh battery fence scan, and
falsifier controls. Exact integers in every verdict path. Quick
and full both ~0.1 s, exit 0 = green.

***

**Significance.** The funded corridor one depth past M = 2, and the
first depth where the narrowing program's teeth visibly stop: the
kill table and the O-floor force (O, N) >= (9, 14), the floor cell
is ramp-tight at the tight residue exactly as the M = 2 floor
(17, 27) was, and then -- unlike M = 2's sparse near-floor ladder --
the corridor fills in completely from N = 17 and is provably alive
at every N >= 24 by a certificate the floor cell itself supplies:
raise 124^9 >= 41^9 2^14 to the O-th power and take ninth roots. The
structural openness is the door datum (see
[[research/wall/wallb/d1/m3_corridor_l300/doors/corridor_above_floor/_index|the
corridor door]]): a bounded per-segment deficit narrows but cannot
close the depth-cap-3 regime. L472, the mean-lag floor at M = 3,
consumes this row's floor constants directly (consumer note below).

**Conventions.** T-steps throughout; segment machinery and lemma
labels as on [[theory/wall/wallb/d1/L299_m3_ramp/_index|L299]]'s page: FR0,
FR1(b), FR1(c), FR2, FR3 are L295's, RC0/RC1/RC2 are L296's, RL1 is
L265's -- consumed as definitions, cited in prose, never re-derived.
The only mathematical inputs to the corollary are L299's RM3 and
FR1(b); L296 enters this page as CONTRAST only (the M = 2 floor and
its sparse ladder), never as an input. Every committed sign decision
is an exact integer comparison; near-miss percentages are display
only and appear in no verdict.

**Scope.** q = 3, the door-1 committed domain. The corollary is
certificate-level cell arithmetic on the constraint set -- which
(O, N) survive the exact conjunction of funding and ramp -- plus the
openness lemma; no orbit is exhibited anywhere. The eventual clauses
on divergent tails inherit FR2's exception horizon with no
uniformity over the orbit head. The fence is the row's own honesty
datum: the examined battery contains no funded segment with
M_seg <= 3 (this claim's evidence pins its battery's counts: 17
segments at the 41 fence, 2 funded, minimum funded max-run 5), so
nothing here is an orbit realization of the corridor. Outside that
battery, single funded segments at an alive cell do exist:
[[theory/wall/wallb/d1/L295_flat_return_ledger/_index|L295]]'s
realized-witness addendum records five engineered integers whose
orbits carry a funded M_seg = 2 segment at (19, 30), alive here
(19 <= O_max(30) = 21). The statement's open realization question
is therefore read as realization along a divergent tail (noted
2026-10-07).

**Consumer note.** L472 (the mean-lag floor at M = 3, in the wall
area's value-floors terrain) consumes this claim as a bare id and
writes the segment length as l where this page writes N (l = N): its
bound tau_3 < 14 is the (9, 14) corridor floor's own certificate,
and its rationing arithmetic is built on the floor cell and its
funding certificate 124^9 > 41^9 2^14 exactly as stated here; it
does not read the ladder above the floor.

**Area frame.** [[theory/wall/_index|The wall chapter's honesty about where
teeth stop: the kill table and floor arithmetic are exhaustive, and the
corridor's structural openness above the floor is filed as the door
datum itself — a bounded per-segment deficit narrows the depth-cap-3
regime but provably cannot close it]].

**Standing.** Proved (see [_proof.md](_proof.md)); every load-bearing
numeric -- the kill table, the floor margin 1567162698576281600, the
dead margins 3796662914534375424 (N = 15) and 20224849900967362560
(N = 16), the alive ladder, the openness boundary (3N - 42)/28 >= 1
iff N >= 24 with its witness family O = ceil(9N/14), the O-floor,
and the FR3 face compares -- is exercised by this claim's evidence
in exact integer arithmetic. The corridor one depth deeper is
filed: [[theory/wall/wallb/d1/L532_corridor_saturation/_index|L532]]
extends this corollary to M = 4 and 5 and proves the floor ETERNAL
at every M >= 4 -- the corridors at M = 4 and 5 coincide with
common floor (7, 11), so the M = 3 floor (9, 14) filed here is the
last floor that moves. Not a dependency of anything claimed here.
On 2026-10-07 the statement's (c) was corrected from naming
ceil((4O + 6)/3) as every O's minimal ramp-admissible N to excepting
O = 1, whose minimal admissible N is 3 (O_max(3) = 1, RM3 of
[[theory/wall/wallb/d1/L299_m3_ramp/_index|L299]]) with the cell
(1, 3) dead in the kill table (a), and the proof's (c) step was
repaired to match. On 2026-10-07 the statement's realization clause
was corrected from "whether an integral orbit realizes any alive
cell is OPEN" to the same question along a divergent tail, since
L295's realized-witness addendum realizes single funded segments at
the alive cell (19, 30).

## Roadmap

- [x] Proved: the exhaustive kill table N <= 13, the floor (9, 14)
  ramp-tight with exact funding margin, the near-floor ladder (N = 15
  and 16 dead by exact margins, N = 17..23 alive), and every N >= 24
  alive by the floor cell's own certificate -- the corridor
  structurally open above its floor; tier 0, author-recorded.
- [x] Evidence green: exact integers in every verdict path; the fence
  scanned (no funded M_seg <= 3 segment in the examined battery).
- [x] Consumers wired: L472 reads the floor constants exactly;
  [[theory/wall/wallb/d1/L532_corridor_saturation/_index|L532]] extends the
  corollary to M = 4 and 5 and proves the floor eternal at M >= 4.
- [ ]
  [[research/wall/wallb/d1/m3_corridor_l300/doors/corridor_above_floor/_index|corridor_above_floor]]
  -- the filled band above (9, 14) cannot be closed by cell arithmetic or any
  bounded per-segment deficit.
- [ ] Realization at M = 3 is open: whether a divergent integral orbit
  realizes alive cells along its tail is not settled (single engineered
  funded segments at the alive cell (19, 30) are L295's realized
  witnesses; the fence datum is never non-existence).

**Next:**

1. Find a read beyond cell arithmetic for the depth-cap-3 regime above
   the floor -- the door's stated question; the six-unit head tax is
   provably insufficient there.

## Research

Approaches and exploratory work concerning L300 are collected in
[[research/wall/wallb/d1/m3_corridor_l300/_index|its research collection]].
