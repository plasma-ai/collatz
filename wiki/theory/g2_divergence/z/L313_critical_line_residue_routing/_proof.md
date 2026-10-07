---
name: theory/g2_divergence/z/L313_critical_line_residue_routing/_proof
title: Proof of L313 (the critical-line residue routing)
desc: |
  Proof of L313: the residue is exactly the critical line (capped
  words die by the wall's anchored kill plus collar; critical-line
  words are uncapped by the o(m)-vs-linear defect argument); the
  two-split partition is an exact trichotomy; the three routes with
  the corridor straddle certificates derived; the not-capped
  exhibit table with its integer slack identity; the aperiodicity
  corollary; and two folded waypoints -- the face audit and the F2
  routing with the schedule-side interface theorem.
tags: []
sources: []
created: 2026-07-24T01:34:38Z
updated: 2026-10-07T22:42:20Z
---

# Proof of L313 (the critical-line residue routing)

***

The statement being proved is the `statement:` field of
[_index.md](_index.md). Sections 1-8 prove it; appendices A and B
carry the two folded waypoints (provenance and consumption riders
in place).

## 1. Conventions and suppliers

T is the shortcut Collatz map: T(x) = (3x+1)/2 for odd x, x/2 for
even x. The parity word of an orbit records 1 at odd steps, 0 at
even steps; a tail word is the parity word read from some step
onward. L3 = log2 3, irrational (2^a = 3^b forces a = b = 0 by
parity). e(n) = max{j : 3^j <= 2^n} = floor(n/L3). For a length-m
prefix of a word, ones(m) is its ones-count and delta(m) =
m/L3 - ones(m) the prefix defect. A word of length m with k ones is
subcritical iff 3^k <= 2^m, supercritical iff 3^k > 2^m; since
equality is impossible (parity), the two cases are exclusive and
exhaustive. A word is (alpha, D)-upper-capped iff ones(m) <=
alpha m + D for every prefix length m. Following a length-h word w
with q ones through T is the affine map x -> (3^q x + c_w)/2^h,
c_w = sum_i 3^(q-1-i) 2^(j_i) over the ones positions
j_0 < ... < j_(q-1) (first step first).

Wall suppliers, consumed at their committed statements and never
restated as this claim's content (each row is filed in the wall's
[[theory/wall/wallb/d1/_index|wallb/d1]] lane):

- **[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]]**
  (realizer rigidity + sign law): a periodic parity word
  has at most one real realizer, the affine fixed point
  c_w/(2^h - 3^q); positive integral periodic cores live only on
  subcritical schedules for the 3n+1 sign and only on supercritical
  schedules for the 3n-1 sign.
- **[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]]** (the parent row):
  Theorem A (chained defect floor: a
  low-valued integral realization of a rung-adjacent window with d
  defects forces 2^(L-d) <= (D X + c)^(d+1)), Theorem B (the
  profile-uniform positivity floor -- supercritical side only, the
  sign asymmetry), Lemma QC (quasi-cycle value cap, with the scope
  line: supercritical-side windows are F2 terrain), Theorem Z (the
  per-scale zero-entropy kill at committed cells), the CF block
  (ten certified convergents of L3, ending (24727, 15601)), and the
  F1/F2/F3 face naming.
- **[[theory/wall/wallb/d1/L265_run_ledger/_index|L265]]**
  (the anchored discrepancy kill): THEOREM RL3a -- no
  divergent T-orbit's tail word from its anchor is
  (alpha, D)-upper-capped at any rational alpha < 39168/62539 and
  any D >= 1, where L265's cap is factor-wise (every factor of
  length l has at most alpha l + D ones); it implies the prefix cap
  above, not conversely -- plus the vanishing value-floor collar
  extending the kill to every fixed rational subcritical slope, the
  run-depth identity RL1, and the uniform-window impossibility
  witness 0^100.
- **[[theory/wall/wallb/d1/L304_end_to_end_map/_index|L304]]**
  (the anchored divergence dichotomy): every divergent
  T-orbit has an anchor s* from which either H1 (linear tower) or
  H2 (top-density with defect pinched O(log N / N)) holds; the M3
  anchor construction; Theorem AF(i)'s exact value telescope
  x_k 2^N = x_s 3^O prod (3x+1)/(3x) over the odd points of the
  window; the BL4 word-realizability wall.
- **[[theory/wall/wallb/d1/L295_flat_return_ledger/_index|L295]],
  [[theory/wall/wallb/d1/L296_recert_quantum/_index|L296]]** (the flat-return
  density corridor and its
  re-certification): FR3's corridor [1/log2(124/41), M/(M+1)] with
  M = 1 impossible and M = 2 alive; RC2's funded-cell floor
  (O >= 17, N >= 27). Cited for the routing target's geometry only.
- **[[theory/wall/wallb/d1/L292_three_roads/_index|L292]],
  [[theory/wall/wallb/d1/L293_manufacture_funnel/_index|L293]]** (the three roads
  and the manufacture funnel):
  TR's mass/frequency roads; FN's two horns (unbounded MS-score
  cofinally, or the coast horn). Cited for the component split of
  the (S-ii) route.

Everything else below is re-derived in place.

## 2. The reduced object

### 2.1 The face and its residue

F1 (L261's naming) is the near-critical subcritical near-periodic
face: tail words whose windows are subcritical with density near
1/L3 -- the side the positivity floor cannot read. The value
telescope priced at the wall's certified constants (L304, L265;
section 5) removes from this face every word that is
(alpha, D)-upper-capped at a fixed rational subcritical slope
(section 5 replays the certificates). What survives is the claim's
reduced object: tail words of divergent T-orbits, from the anchor
s* (exists unconditionally, L304), with window density -> 1/L3 and
capped at no fixed rational subcritical slope.

That the survivors are EXACTLY the critical line is a two-line
defect computation, both directions of which are used later:

- **Capped implies linear defect.** If ones(m) <= alpha m + D for
  all m with alpha < 1/L3 fixed rational, then delta(m) =
  m/L3 - ones(m) >= (1/L3 - alpha) m - D: the defect grows
  linearly, and the value telescope plus collar kills the word on
  a divergent tail (section 5). So nothing capped survives.
- **Critical density implies uncapped.** If ones(m)/m -> 1/L3 then
  delta(m) = o(m), so for every fixed (alpha, D) with
  alpha < 1/L3 the demand delta(m) >= (1/L3 - alpha) m - D fails
  for all large m: the word violates every fixed subcritical cap
  eventually. RL3a genuinely does not touch the critical line --
  the reduction below is what addresses it.

### 2.2 The aperiodicity corollary

**Corollary.** No divergent T-orbit's tail word is eventually
periodic.

*Proof.* Suppose the tail word is eventually periodic with period
word w (length h, q ones). By realizer rigidity (L260, pinned) the
only real trajectory following w forever sits at the affine fixed
point x* = c_w/(2^h - 3^q); an integer orbit riding w forever must
therefore eventually equal x*, i.e. the orbit enters a cycle -- and
cycles are bounded, contradicting divergence. (When 3^q > 2^h the
fixed point is negative and no positive orbit rides it at all --
the L260 sign law's supercritical half; either way the divergent
tail is impossible.) QED.

So every reduced-object word is aperiodic: "near-periodic" on this
face always means an aperiodic quasi-periodic schedule, never a
periodic core -- the periodic cores are classified by sign (L260)
and are off the residue.

## 3. The partition is exact

Let w be a reduced-object word (tail form, anchored).

**Split 1** (factor side): either (S) some suffix of w has ALL its
factors subcritical, or (X) supercritical factors occur cofinally.
These are literal negations: "no suffix is all-subcritical" says
every suffix contains a supercritical factor, which is exactly
"supercritical factors occur at unboundedly late positions."

**Split 2** (on branch (S), prefix defect on the all-subcritical
suffix): either (S-i) delta is bounded, or (S-ii) delta is
unbounded. Again literal negation. On the reduced object the
density is critical, so on branch (S-ii) additionally delta(m) =
o(m) (section 2.1).

Every w therefore lands in exactly one of (S-i), (S-ii), (X). Note
delta >= 0 eventually on branch (S): an all-subcritical suffix has
3^(ones) <= 2^(len) on every prefix of the suffix, i.e.
ones(m) <= m/L3 up to the anchor offset -- boundedness questions
are offset-invariant, so measuring delta on the suffix is
well-posed.

## 4. The three routes

### 4.1 (S-i) -> F3: the zero-entropy corner

Bounded delta is the zero-entropy corner: ones(m) = m/L3 + O(1),
the word tracks the critical slope with bounded discrepancy. Its
canonical member is the mechanical word W(n) = e(n+1) - e(n):

**W1 (the exact bracket).** ones(m) = e(m) on every prefix
(telescoping), and 3^e(m) <= 2^m < 3^(e(m)+1) by the definition of
e as a maximum; hence delta(m) = m/L3 - e(m) = the fractional part
of m/L3, in (0, 1) (never 0: irrationality). So W is subcritical on
every prefix with delta bounded by 1 -- the corner's floor model.

The corner routes to F3 by definition: F3 IS the all-scale
continued-fraction condition on exactly this class (L261's Z-block
naming). Its committed per-scale state: Theorem Z (L261) kills the
canonical word at the committed cells, replayed in evidence at the
(84, 53) rung's b0 = 60 cell with the b0 = 1000 no-kill control; in
this corpus the per-scale kill now extends to every value scale
b0 <= 23683
([[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|L441]],
the same census's partial closing theorem -- consumed nowhere in
this proof; cited as the current state of the routed piece). The
all-scale statement is exactly F3's missing content, carried by the
f3_residual door as (R-a) + (R-b) on L441. ROUTED, not closed.

### 4.2 (S-ii) -> H2: the pinch band

Unbounded-but-o(m) defect at critical density is the H2 pinch
terrain: the anchored dichotomy's second horn (L304: top-density
windows with defect pinched O(log N / N)). The named committed
object this branch reduces to is the corridor terrain, and the
geometric contact is CERTIFIED by three integer compares, derived
here:

- **E1 (lower edge).** 1/log2(124/41) < 1/L3 iff L3 < log2(124/41)
  iff 3 < 124/41 iff 123 < 124. TRUE.
- **E2 (upper edge).** 1/L3 < 2/3 iff 3 < 2 L3 iff 2^3 < 3^2 iff
  8 < 9. TRUE.
- **E5 (strict interior witness).** 63/100 separates the critical
  line from the lower edge strictly: 1/log2(124/41) < 63/100 iff
  100 < 63 log2(124/41) iff 2^100 < (124/41)^63 iff
  2^100 * 41^63 < 124^63 (TRUE); and 63/100 < 1/L3 iff 63 L3 < 100
  iff 3^63 < 2^100 (TRUE).

So the critical line lies STRICTLY INSIDE the M = 2 flat-return
density corridor [1/log2(124/41), 2/3] (L295), and corridor-cell
narrowing (L296: funded M = 2 segments need O >= 17, N >= 27)
constrains critical-density corridor walks -- a live committed
attack on this component of the reduced face.

**Component precision** (load-bearing for honesty): the corridor
chain reads the coast component of a divergent walk (the funnel's
second horn, L293); a pinch-band word's non-coast component rides
the mass/frequency roads (L292). The route delivers the pinch band
to the corridor TERRAIN with the contact certified; the pinch
itself remains the named wall (the f1_pinch_closure door). ROUTED,
not closed.

### 4.3 (X) -> F2: the supercritical bulk

Cofinal supercritical factors are F2 terrain by the committed
boundary: Lemma QC's scope line (L261) places supercritical-side
windows in F2, so the face transfer is definitional -- a word in
(X) presents supercritical windows cofinally and its face
membership follows from the committed naming, no new argument.
ROUTED, not closed.

## 5. The killed complement

The reduction does not need to route capped words; they are dead on
divergent tails:

- **The value telescope at the wall** (L304 AF(i)'s identity,
  L265's certified constants): no divergent tail word from the
  anchor is (alpha, D)-capped at any rational
  alpha < 39168/62539. Suppose it is. A divergent orbit visits
  each value at most once (a revisit makes it periodic, hence
  bounded), so take s1 >= s* past its last point < 41; the word
  from s1 is (alpha, D')-capped with D' = D + alpha (s1 - s*).
  Each odd factor (3x+1)/(3x) is at most 124/123 at x >= 41, so the
  telescope gives log2 x_(s1+n) <= log2 x_s1 + O (L3 + c41) - n
  <= log2 x_s1 + (alpha n + D') K_up - n, with
  K_up = 62539/39168 > L3 + c41 and c41 = log2(124/123) (L265's
  certificates N2, N3). As alpha K_up < 1, x_(s1+n) < 1 for large
  n, impossible for a positive integer orbit. (L265's RL3a kills
  the factor-wise cap at this wall; it is not cited here because
  the prefix cap is weaker.) The wall is genuinely subcritical --
  strictly below the critical line:
  **E3:** 39168/62539 < 1/L3 iff 39168 L3 < 62539 iff
  3^39168 < 2^62539. TRUE (the evidence compares the exact powers;
  3^39168 has 62080 bits, 2^62539 has 62540).
- **The vanishing collar** (L265's pricing c(X0) =
  log2(1 + 1/(3 X0))) extends the kill from the wall to EVERY fixed
  rational subcritical slope: for alpha < 1/L3 choose X0 with
  alpha (L3 + c(X0)) < 1 (possible as c(X0) -> 0), take s1 past
  the orbit's last point < X0, and run the same telescope with
  c(X0) in place of c41. The collar of dead slopes below 1/L3
  widens to the full subcritical range as the value floor grows.
  Certified instance replayed:
  **E4:** c(2^20) < 1/8192, in the committed integer form
  (3*2^20 + 1)^8192 < 2*(3*2^20)^8192 -- equivalently, 8192
  odd-step slope surcharges at value floor 2^20 accumulate to less
  than one doubling. TRUE.

With section 2.1's defect computation this pins the residue to the
critical line exactly: capped words die, and uncappedness at every
fixed subcritical slope forces limsup ones(m)/m >= alpha for every
alpha < 1/L3, i.e. limsup density = 1/L3 on branch (S) (where the
all-subcritical suffix bounds it above by 1/L3). The full residue
characterization -- window density -> 1/L3 from below, the pinch
terrain -- is the wall's own residue paragraph (L265's F1-residue
consequence with L261's scope annotation, pinned), consumed as
stated, not re-derived.

## 6. Residue membership: the not-capped exhibits

The corner (S-i) is a REAL residue class, not vacuous: its
canonical member is not capped at certified subcritical slopes.
Two layers:

**The general lemma (one line).** For any fixed rational
alpha = a/b < 1/L3 and any D: e(m) > m/L3 - 1 >= alpha m + D as
soon as (1/L3 - alpha) m > D + 1, so the mechanical word violates
EVERY fixed subcritical cap at all large m.

**The certified table (explicit witnesses with integer slack).**
For the cap (a/b, D), violation at prefix length m* is the integer
inequality e(m*) b - a m* - D b > 0; the slack is that integer.
The five recorded rows, each verified in evidence:

| alpha | D | m* | e(m*) | slack |
| --- | --- | --- | --- | --- |
| 5/8 | 1 | 338 | 213 | +6 |
| 5/8 | 10 | 1856 | 1171 | +8 |
| 41/65 | 1 | 12460 | 7861 | +40 |
| 41/65 | 5 | 37379 | 23583 | +31 |
| 306/485 | 1 | 1042835 | 657955 | +180 |

Each slope is certified subcritical by its own integer power
compare (a/b < 1/L3 iff 3^a < 2^b): 3^5 = 243 < 256 = 2^8;
3^41 < 2^65; 3^306 < 2^485. The 306/485 row also rides the
convergent route: **E6:** 3^15601 < 2^24727 certifies
15601/24727 < 1/L3, and the exact margin identity
15601*485 - 306*24727 = 23 > 0 gives 306/485 < 15601/24727 -- the
recorded derivation path, replayed as stated. The exhibits are
prefix data of the mechanical word itself (ones(m*) = e(m*) by W1),
sitting where the certificates are tight: slopes at or adjacent to
the certified convergent ladder, slacks small.

**Supercritical control (N2).** The cap (2/3, 2) NEVER fires on
the mechanical word: e(m) <= m/L3 < (2/3) m by E2, for every m --
provable outright, machine-checked on the horizon. A cap at a
supercritical slope constrains nothing; the exhibits' content is
specific to the subcritical side.

## 7. Sign ledger

The reduced face lives on the subcritical side -- the side the
committed positivity floor cannot read (L261 Theorem B exists only
on the supercritical side; that sign asymmetry is why F1 is the
hard face). Every routing target is sign-aware: F3's kill mechanism
consumes supercritical rung cores, which are minus-sign objects
(L260's sign law: integrally realized only on the 3n-1 side); the
corridor instruments read the +1 anchor's currencies (v_2(x+1) and
+1-offset value data -- 124 = 3*41 + 1); F2's funnel currencies are
v_2(x+1) and v_2(x). No sign-blind closure is on offer anywhere on
the face; the routing deliberately rests no piece on the one known
sign-blind instrument reading (the mu/V-column's theta = 0 limit --
an instrument-side wall datum, recorded in appendix A).

## 8. Refutation surface

What would refute this claim, exactly: a committed-constant
mismatch in any E-leg (E1-E6 -- each is a single integer compare,
machine-replayed); a divergent tail word (alpha, D)-capped at a
fixed certified-subcritical slope (would refute section 5's
telescope at L265's certified constants -- a tree-level event, not
merely this row); the mechanical word
failing an N-row (would empty the corner's residue membership); a
proof that the corridor excludes 1/L3 (would contradict E1/E2).
The wall's corridor progress or an H2 pinch kill would UPGRADE the
reduction toward a closure -- watch state, not refutation.

***

## Appendix A (folded waypoint): the face audit

*Provenance: this content stood as the lock page's inline FACE
AUDIT row -- an instrument row (informs, never minted). Folded here
because the reduction consumes its face readings; the audit's
per-face missing statements now live on this claim's doors.
Consumption trigger: any load-bearing citation of this appendix
from another claim mints it a row first.*

**Per-face state (as audited, restated against the pins).**

- **F1** -- near-critical subcritical near-periodic words. Closed
  piece: the capped complement (L265; section 5). Residue: the
  critical line (this claim's reduced object). EXACT missing
  statement (the f1_pinch_closure door): for every divergent
  T-orbit with anchor s*, the tail word on [s*, infinity) does NOT
  satisfy the H2 pinch. Jointly with the committed H1 branch this
  closes divergence outright per the anchored dichotomy (L304).
  Touching objects: RL3a + collar (kill the complement), Lemma QC
  (value scale on this face is log2 x + O(log N), never Theta(N)),
  Theorem Z (per-scale corner kill), L260 (aperiodicity; sign
  classification of cores), the corridor chain (the certified
  straddle), BL4 (the pinch class is word-realizable, so value-free
  kills are blocked -- closures need orbit/value input).
- **F2** -- the positive-entropy supercritical bulk. Live corridor
  terrain (appendix B carries the routing and the schedule-side
  interface).
- **F3** -- the all-scale CF condition on the zero-entropy corner.
  Demand side proved (L261 Theorem A); supply side and availability
  now settled per-scale to b0 <= 23683 with the residual named
  (R-a)/(R-b) on
  [[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|L441]].

**Cross-face audit lines (as audited).**

- The V-table theorem state (the into-1 chain shift identity at
  q = 3, closed on every realized class r <= 6 at record time) does
  NOT read any of F1/F2/F3: object-class separation -- its objects
  are finite into-1 odd chains and per-class minima; the faces'
  objects are aperiodic tail words of escaping orbits. Its
  relevance is exactly two lines: the non-enumerability fence on
  the shift identity stands (the infinite union over r is not
  enumerable), and the V-table is the calibration standard for
  theorem-grade per-sign reading that the sign ledgers above are
  held to.
- The realizer row (L260) touches all three faces: F1 through the
  aperiodicity corollary; F2 through the canonical (1,1,0)-power
  word, whose periodic core is integrally realized only at -5
  (minus sign) -- the face's sharpest committed sign datum; F3
  because every supercritical rung core is negative -- the fuel of
  the positivity floor the kill mechanism runs on.
- The collar refinement (L265) is the exact reason F1's residue is
  the critical LINE and not a band (section 5).
- Instrument-side wall datum: the committed mu/V-column is
  sign-blind with theta = 0 exactly in its limit reading -- the
  audit's reason to rest no face's closure on that instrument.

## Appendix B (folded waypoint): the F2 routing and the schedule-side interface

*Provenance: this content stood as the lock page's inline F2
VERDICT row (certified reduction + interface theorem), never
separately minted. The reduction half routes; the interface half is
a small theorem proved here in full. Consumption trigger: any
load-bearing citation of this appendix from another claim mints it
a row first.*

**The F2 routing (routes, does not close).** F2's exact missing
statement is the corridor chain's own closure: the coast-walk
residue -- confinement to funded M = 2 segments at cells
(O >= 17, N >= 27) -- plus the M >= 3 ramp pricing and the nested
quiet-cone re-certification. The residue owners are named, all
wall-side: the corridor chain (L266, L291-L296, filed in the wall's
[[theory/wall/wallb/d1/_index|wallb/d1]] lane), the floor word's
profile collapse / tight-cell uniqueness / threading / multiplicity
census ([[theory/wall/wallb/d1/L298_floor_word/_index|L298]]), the M = 3 ramp pricing
([[theory/wall/wallb/d1/L299_m3_ramp/_index|L299]],
[[theory/wall/wallb/d1/L300_m3_corridor/_index|L300]]), and the
schedule-cycle bridge
([[theory/wall/wallb/d1/L307_schedule_cycle_bridge/_index|L307]]). Nothing
corridor-side is attacked
here (delineation binding; the f2_corridor_closure door states it).

**The schedule-side interface (this lane's own theorem).** The
floor word at the funded floor cell (O, N) = (17, 27) is
W*(17) = 0 1 (011)^8 -- 26 interior letters, 17 ones (the unique
tight word of the cell, L298; rebuilt and matched in evidence).

- **The off-by-one (it flips the mechanism).** As the INTERIOR word
  (26 letters, 17 ones): 3^17 = 129140163 > 67108864 = 2^26 --
  supercritical, so by the sign law (L260) any integral realization
  of that periodic core is a minus-sign object. As the FULL SEGMENT
  PERIOD (coast letter + interior = 27 letters, 17 ones):
  3^17 < 134217728 = 2^27 -- subcritical, and the sign law does not
  bite the schedule reading.
- **The schedule kill (sign-free).** Exact 27-periodicity: an
  integral orbit exactly 27-periodic on the floor-word schedule at
  phase r would realize the fixed point c_r/(2^27 - 3^17) with
  2^27 - 3^17 = 5077565; integrality requires c_r == 0 mod 5077565,
  and NO rotation constant of the 27-letter period satisfies it
  (all 27 residues verified in evidence; minimum residue distance
  from 0 is 121789). Eventual periodicity: dead for any escaping
  orbit by the aperiodicity corollary (section 2.2) -- no sign
  input. Together: the floor-word schedule, the unique escape shape
  of the whole funded tight ladder, is DEAD as an eternal schedule
  for any escaping orbit, by rigidity alone.
- **The consequence (the interface).** An escaping corridor walk
  cannot eventually repeat one tight cell's unique word; it must
  SWITCH words/cells cofinally. The census multiplicity data (L298:
  branching first opens at the non-tight cell (22, 35), 12 words)
  is therefore load-bearing for the corridor endgame: the walk's
  schedule diversity is exactly what the census counts. Within the
  census fence N <= 45, L307 kills every subcritical census cell for
  funded segments (all 12 (22, 35) words among them), so the
  switching that matters runs over supercritical cells. Carried
  onward by the schedule_switching door.
- **The (19, 30) record.** The corridor floor stands at
  (19, 30) (L307); the schedule-side statement is unaffected (it
  reads the word, not the funding), but the off-by-one changes
  character at the new floor: W*(19) = 0 1 (011)^9 has 29 interior
  letters, and the FULL period (30 letters, 19 ones) is
  supercritical -- 3^19 = 1162261467 > 1073741824 = 2^30 -- so the
  sign law bites the schedule reading at the new floor (consistent
  with the bridge's minus-cycle anchoring). The (17, 27) arithmetic
  above stands as filed; the 30-rotation realization scan at
  (19, 30) is open door work, not claimed here.
- **Fences.** The kill is about EXACT eternal periodicity plus the
  aperiodicity corollary's scope (divergent tails); it does NOT
  bound how long a walk may dwell on one cell's word between
  switches -- the quantitative dwell bound is corridor-side
  terrain. The schedule kill is sign-free and is filed as that: it
  cannot serve as a sign-consuming wall datum; the interior-word
  datum is the sign-aware piece.
