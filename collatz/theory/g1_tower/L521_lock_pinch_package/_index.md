---
name: theory/g1_tower/L521_lock_pinch_package
desc: |
  L521 (the lock pinch): window pricing from two exact primitives --
  the germ(-1) depth-value lock 2^v <= x + 1 and the window
  identity. Anchored density floor B^O 2^N <= x_s (3B+1)^O; dip
  finiteness on divergent orbits (with the convergent-orbit
  necessity witness); the funded-window value floor (39-pinch) with
  the [d2] moving-window price; depth-rate ceiling L3 - 1 < 2/3.
  Deep-top not killed; moving windows fenced, not killed. Proved
  arithmetic, verified in vivo.
tags: []
sources: []
id: L521
statement: |
  THE LOCK PINCH (window pricing against the density-deficient
  tower). Setting: q = 3 committed domain; windows [s, s+N] along a
  T-orbit of positive integers; O = number of odd steps in
  [s, s+N); eta~_N = sum over window odd steps of
  log2(1 + 1/(3 x_j)) >= 0; L3 = log2(3). Two exact primitives
  compose -- nothing else: the LOCK (germ(-1) depth-value lock:
  2^{v(x)} divides x + 1, so 2^{v(x)} <= x + 1 with equality iff
  x = 2^{v} - 1) and the IDENTITY (exact integers:
  x_{s+N} 2^N prod_{odd j}(3 x_j) = x_s 3^O prod_{odd j}(3 x_j + 1)).
  (a) ANCHORED DENSITY FLOOR (unconditional -- every positive
  orbit, every window, no hypotheses): if every odd point of the
  window is >= B then B^O 2^N <= x_s (3B + 1)^O, equivalently
  O/N >= delta*_B (1 - (log2 x_s)/N) with
  delta*_B = 1/log2((3B+1)/B); delta*_B < 1/L3 strictly for every
  B, with gap eps_B := 1/L3 - delta*_B > 0 and eps_B -> 0 as
  B -> infinity. (b) DIP FINITENESS ON DIVERGENT ORBITS: on a
  divergent integral T-orbit (unbounded = divergent, consumed:
  L29(i)), for every rational eps > 0 and every fixed anchor s, the
  set of window lengths N with anchored density O/N <= 1/L3 - eps
  is FINITE, with explicit bound
  N <= (log2 x_s + eta~_N)/(eps L3) -- self-consistently finite
  since eta~_N = O(log N) on divergent orbits (consumed: L63(ii));
  a route from (a) alone needs no eta~ input: for eps > eps_B, past
  the last odd point < B (divergence grants finitely many),
  N <= (log2 x_s)/(1 - (1/L3 - eps) log2((3B+1)/B)). The quantifier
  ranges over ANCHORED windows -- all [s, s+N] from one fixed s;
  moving-start windows are NOT in this inventory. NECESSITY of the
  divergence hypothesis: on a convergent orbit the trivial-cycle
  drag (odd density -> 1/2 < 1/L3) realizes PERMANENT anchored
  eps-dips at every eps < 1/L3 - 1/2 -- committed witness
  x_s = 2^20 - 1, whose full 250-step prefix is an eps = 1/10 dip
  with min odd point 1. (c) COROLLARY (the anchored carrier is
  dead): by (b), no divergent integral T-orbit carries a
  linear-rate tower on density-deficient ANCHORED subsequences --
  every anchored inventory of eps-deficit windows is finite for
  every eps; the surviving face is DEEP-TOP (depths diverging with
  liminf anchored density >= 1/L3). (d) FUNDED-WINDOW VALUE FLOOR
  (the 39-pinch; 39 = 24 + 15) + THE MOVING-WINDOW FENCE: for a
  pd-endpoint window [s, s+N] that is Phi-funded
  (Phi_pd(x_{s+N}) >= Phi_pd(x_s)),
  x_{s+N}^24 (x_{s+N} + 1)^15 >= x_s^24 2^{15 v(x_s)} (exact
  integers), so log2(x_{s+N} + 1) >= (8/13) R_M(x_s) with
  R_M = log2 x + (5/8) v, and the log-value drop across ANY funded
  window is bounded UNIFORMLY IN N: Delta log2 x >= -(5/13) C_s,
  C_s := log2 x_s + 1 - v(x_s) >= 0. [d1] At a fixed anchor s*
  that is a pd time of minimal Phi_pd among the orbit's pd times,
  every pd time k > s* satisfies the floor -- post-anchor
  checkpoint values are floored at the anchor's R_M, uniformly.
  [d2] A Phi-funded eps-deficit window from ANY start s has
  N <= ((5/13) C_s + eta~_N)/(eps L3) -- linear in the START'S
  log-value: a density-deficient funded tower window of length N
  costs ~ (13/5) eps L3 N pre-banked bits of log-value at its own
  start, and each checkpoint arrival at depth v additionally costs
  value >= 2^v - 1 by the LOCK, banked before the arrival.
  (e) DEPTH-RATE CEILING (sharpens the 2/3 cap at scale): on EVERY
  window (no hypotheses),
  2^{v(x_{s+N}) + N} prod_{odd j}(3 x_j) <= 2 x_s 3^O
  prod_{odd j}(3 x_j + 1) (exact integers); log form
  Delta v <= C_s + (L3 - 1) N + eta~_N, so the per-step checkpoint
  depth-growth rate is <= L3 - 1 + o(1), and L3 - 1 < 2/3 by the
  certificate 3^3 < 2^5 -- ADDITIVE to the pd-anchored
  3 Delta v <= 2N (weaker at short N via the C_s term, strictly
  tighter at scale). At density exactly delta:
  Delta v <= C_s + (delta L3 - 1) N + eta~_N -- LINEAR depth growth
  at rate rho > 0 forces sustained density >= (1 + rho)/L3. NOT
  claimed (loud): DEEP-TOP is not killed -- nothing here constrains
  depths diverging at liminf density >= 1/L3 beyond (e)'s prices;
  the moving-window tower reading is FENCED by [d2], not killed --
  recurrence of re-anchored deficit windows is not excluded;
  nothing on any bounded-depth face; no cycles claim; q = 3
  everywhere -- the LOCK/IDENTITY/floor/ceiling legs are
  map-generic (they transport to 5x+1 with 5-constants) while the
  funded/Phi leg is 3x+1-specific. [map: T(x) = (3x+1)/2 for odd x,
  x/2 for even; v(x) = v_2(x+1); D3(x) = max_k (3 v(T^k x) - 2k)
  attained; pd iff D3 = 3v; Phi_pd(x) = x^24 2^(15 v(x))]
status: proved
tier: 1
depends_on: [L29, L63]
created: 2026-07-23T22:05:00Z
updated: 2026-09-19T01:30:00Z
---

# theory/g1_tower/L521_lock_pinch_package

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L521_lock_pinch_package/_proof|_proof]]: Complete proofs of the lock-pinch package: the window identity by
one telescoping product, then clauses (a), (b) (both routes), (c),
(d) with [d1]/[d2], and (e) as short exact-arithmetic
compositions of the identity, the depth-value lock, and the Phi
pd-compare. Conventions as in the claim statement.

[[theory/g1_tower/L521_lock_pinch_package/evidence/_index|evidence/]]: Evidence estate for L521 (the lock pinch): exact-integer replay
of the two primitives and the priced clauses on a battery of
convergent prefixes and engineered climbers, reproducing the
frozen counts (20,325 floor windows; 17,362 funded of 45,514 pd
pairs + 6,458 anchored; 30,000 ceiling prefixes), the necessity
witness, and the 5x+1 map-genericity control.

***

## Significance

The lock pinch is the pricing frame for the checkpoint-tower gap:
it converts the two cheapest exact facts about the map -- that
depth is capped by value (the LOCK) and that a window's endpoint
value is an exact product over its odd steps (the IDENTITY) -- into
four priced constraints that any tower-shaped divergence scenario
must pay.

Clause (a) is the unconditional floor: window odd-density below
1/L3 is possible only by an amount that shrinks with the window's
minimum odd point, and the whole deficit is billed to the start's
log-value. Clause (b) turns that bill into a kill on divergent
orbits: from any fixed anchor, density-deficient windows of every
deficit eps die out after an explicitly bounded length -- and the
divergence hypothesis is necessary, because convergent orbits park
in the trivial cycle at odd density 1/2 and dip forever. Clause (c)
is the carrier consequence: the anchored density-deficient tower is
arithmetic-dead on divergent orbits, leaving DEEP-TOP -- depths
diverging at liminf anchored density >= 1/L3 -- as the live face.
Clause (d) prices what (b) leaves alive: any Phi-funded window
drops log-value by at most (5/13) C_s uniformly in its length, so
a funded density-deficient window must have pre-banked
~ (13/5) eps L3 N bits at its own start ([d2]) -- the re-anchoring
price of a moving-window tower -- and from a pd anchor of minimal
Phi_pd among the orbit's pd times every later pd time is floored
at the anchor's R_M ([d1]). Clause (e) tightens the
depth-growth ceiling from the combinatorial 2/3 to L3 - 1 + o(1)
in elapsed-step terms, and quantifies that linear depth growth at
rate rho demands sustained density >= (1 + rho)/L3.

Consumers: [[theory/g1_tower/L308_tower_ledger/_index|L308]] consumes the
L3 - 1 elapsed-clock ceiling (its TL3) and scopes its kill verdict
against this row; [[theory/g1_tower/L309_tower_forge/_index|L309]] scopes
its wall classification with it; the atlas narrative of
[[theory/g1_tower/L305_arrival_depth_atlas_ii/_index|L305]] uses the
package as its pricing frame, and L305's killshapes-reopening door
reads the funded-window value floor of (d). The
map-generic/3x+1-specific split in the NOT-claimed block documents
that the package kills nothing a 5x+1 divergence would need (5x+1's
typical density 1/2 exceeds its critical density, certificate
5 > 4): no proves-too-much exposure.

## How to verify

Read [[theory/g1_tower/L521_lock_pinch_package/_proof|_proof.md]]: every
clause is a short exact-arithmetic composition of the LOCK and the
IDENTITY (plus the Phi pd-compare for (d)); the proofs are
self-contained. Then run the evidence
(`evidence/main.py`, ~5 s, exit 0 = green): LP0 pins the named
integer certificates, LP1-LP2 verify the primitives exactly (sweep
plus engineered members), LP3-LP6 replay the four clauses on a
battery of convergent prefixes and engineered climbers (frozen
counts 20,325 floor windows, 17,362 funded of 45,514 pd pairs,
6,458 anchored pd times, 30,000 ceiling prefixes), LP7 documents
the map-genericity split on 5x+1, and LP9 replays the committed
witnesses (the funded ladder 121 -> 182 -> 91, the unfunded
saturated hop 61 -> 23, the 27-orbit depth-5 germ descent).

## Current standing

Proved at tier 1. The statement as it now stands, frozen on
2026-09-18T23:06:10Z, was reviewed under the refutation charge by a
fresh-context reviewer (fresh-context session, Claude Fable 5.1) and
graded by a separately spawned fresh-context grader (Claude Fable
5.1), neither the author; the record is filed under
[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]]
(`report.md`, `grade.md`, the reviewer's two programs, the grader's
check, nine planted controls as diffs against the frozen evidence
beside the unmodified copy's log, and the outputs captured at filing).
The verdict is **refutation-failed**: every display of the LOCK, the
IDENTITY, (a), (b) with both routes and the necessity witness, (c),
(d) with [d1] and [d2], (e) and the map bracket was re-derived and
held, the consumed premises were used within their statements, and
the evidence reran green in both modes with its frozen counts and
failed on the planted defects. The grade is **PASS** with tier 1
asserted, in the grader's words: "a PASS grade on a refutation-charge
whole-claim review whose verdict is refutation-failed is the tier-1
acceptance. This grade is that acceptance for the statement bytes of
L521 as of 2026-09-18T23:06:10Z. The card records tier 1 citing this
grade and asserts none of its own." The card asserts no tier of its
own and the filing supplied none; the acceptance covers the statement
bytes as of 2026-09-18T23:06:10Z, which are the current bytes -- the
statement field, `_proof.md`, `evidence/_index.md` (outside its
`verify/` row) and `evidence/main.py` are the reviewed text. No tier 2
is asserted: L521 has no Lean declaration. The record was filed by an
integrator distinct from author, reviewer and grader, against the
ledger regenerated at that landing.

The reviewer's ten findings, none load-bearing, stand as recorded on
the record page and none is applied here; the grade classes them and
rules the verdict warranted. (1) Minor, evidence only: LP0's
certificate 372^24 < 2^39 123^24 in `evidence/main.py` certifies
delta*_41 > 8/13, not delta*_41 < 1/L3 as its label says (an
evidence-label defect; the statement never cites it). (2) Minor,
evidence only: the evidence docstring's LP5 failing input "swapping
the 39-pinch exponents (24, 15) -> (15, 24)" fails LP5 only as the
right-hand-side swap; the left-side and both-sides swaps pass on all
4,498,500 funded pairs s, k < 3000, and dropping the funding filter is
a clean failing input (an evidence-label defect). (3) Minor: (e)'s
asymptotic glosses ("rate <= L3 - 1 + o(1)", "strictly tighter at
scale") need eta~_N = o(N), granted on divergent orbits by L63(ii) and
by the growth hypothesis itself through the LOCK and L29(i), which the
proof does not say; on the trivial cycle from x_s = 1 the (e) bound at
N = 4000 is 0.7925 N against the pd cap 0.667 N (a precision defect to
disclose and repair, not a counterexample; the integer and log
displays are unconditional). (4) Minor: the forcing sentence holds in
its "sustained" reading and not per window (x_s = 2, N = 1:
Delta v = 1 at density 0; the same class). (5) Minor: [d2]'s gloss
"linear in the START'S log-value" describes the C_s term only, the
eta~_N term carrying the bound on the trivial cycle (the same class).
(6) Minor, wording: Route 2's display writes x_s for the re-anchored
start. (7) Minor, presentation: (c)'s "linear-rate tower",
"density-deficient anchored subsequences" and "DEEP-TOP" are
undefined, its auditable content being (b) plus liminf O/N >= 1/L3.
(8) Note: the pd-endpoint hypothesis in (d) is unused, the claim
weaker than what is proved. (9) Note: LP5's anchored leg anchors
within the capped window rather than among the orbit's pd times, and
the proof's Route 1 parenthetical names a weaker mechanism than the
packing bound (an evidence-coverage note). (10) Note, disclosed: no
divergent orbit exists to sample, so (b)'s finiteness rests on the
proof (an evidence-coverage note). Each stands on the Roadmap as a
statement, proof or evidence edit to be disclosed when made. Under the
frozen-statement rule (`wiki/verification.md`, Grading and claim
standing) a statement edit is a new frozen subject this record does
not warrant at any tier, while a proof or evidence correction confined
to reviewed bytes outside the statement field, made as the grade
specifies and disclosed here, leaves the acceptance in force. The
reviewer disclosed no exposure and the grader found none: "No exposure
occurred and none is disclosed. The review qualifies as independent."

History by revision. The statement as frozen on 2026-09-18T14:25:53Z
was reviewed under the same charge by a fresh-context reviewer (Claude
Fable 5.1) and graded by a separately spawned fresh-context grader
(Claude Fable 5.1), neither the author; the record is filed under
[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]
(`report.md`, `grade.md`, the reviewer's two programs and three
planted controls, the grader's check, the outputs captured at that
filing). Its verdict was **refuted-as-stated** on clause [d1] alone:
the frozen sentence "At a fixed anchor s*, every pd time k > s*
satisfies the floor" defined s* nowhere and carried no hypothesis on
it, and it is false -- on the T-orbit of 3 the indices 0 (x = 3) and 5
(x = 1) are both pd times and the floor reads 2^15 >= 3^24 2^30. The
proof proved the sentence only for s* of minimal Phi_pd among the pd
times, and the evidence's anchored leg encodes that hypothesis, which
is why the battery passes while the frozen sentence fails (the planted
control `mut_lp5_firstpd.py`, anchoring at the first pd time instead,
fails LP5). Its grade was **PASS** with no tier asserted: a
refuted-as-stated verdict warrants none, that PASS was not a tier-1
acceptance, and the claim stayed author-recorded at tier 0 for its
surviving clauses until the review of 2026-09-18T23:06:10Z. Every
other clause survived that review: the LOCK and IDENTITY, (a), (b)
with both routes and the necessity witness, (c) in its auditable
reading (liminf anchored density >= 1/L3 on a divergent orbit), (d)'s
floor and uniform drop bound, [d2], and (e)'s exact display and log
form; the LP5 triple 45,514 / 17,362 / 6,458 was reproduced by a
structurally different forward pd computation.

Both records were filed on 2026-09-18, the day the repair below was
made, and the earlier record read the unrepaired text. The repair that
grade specified was made at that filing, so the text
reviewed on 2026-09-18T23:06:10Z -- the current text -- differs from
the text reviewed on 2026-09-18T14:25:53Z by exactly the following
edits, each one that grade names. In the statement: [d1] carries the
hypothesis that s* is a pd time of minimal Phi_pd among the orbit's pd
times, under which it is an immediate corollary of (d) (finding 1);
the setting sentence's eta~_N > 0 reads >= 0, a window with no odd
step having eta~_N = 0 (finding 8); (e)'s comparison cap
"unconditional 3 Delta v <= 2N" reads "pd-anchored", the cap failing
on 14 -> 7 and holding from pd anchors by the definition of pd
(finding 4); and the consumed clause label L29(1) reads L29(i)
(finding 9). In `_proof.md`: the [d1] hypothesis is stated in the
statement's words; Route 2's transfer back to the original anchor is
the eps shift -- a dip from s of length m + N' is an eps'-dip from the
shifted anchor for any eps' < eps once N' is large, so the bound at
eps' applies -- in place of the incorrect "finitely many windows
crossing the shift" (finding 3); and the same two label repairs are
made. The reviewed mathematics is otherwise unchanged. The grader of
2026-09-18T23:06:10Z read that record's `grade.md` and
found this characterization accurate. That review's remaining findings
were left as recorded and recur in the review of 2026-09-18T23:06:10Z
where they concern the current text: (e)'s forcing sentence (its
finding 7; Findings 3 and 4 above), the LP0 label (its finding 11;
Finding 1 above), (c)'s undefined terms (its finding 10; Finding 7
above) and LP4 as data, not verification, for (b) (its finding 6;
Finding 10 above); D3 attainment in the map bracket (its finding 2,
proved by that reviewer and re-derived by the grader of
2026-09-18T23:06:10Z) and the `d3_profile` upper seed (its finding 5)
stay prior-record items on the Roadmap.

Clauses (a), (d), (e) are unconditional exact arithmetic; clause (b)
consumes exactly two external facts, cited in the statement (L29(i):
unbounded = divergent; L63(ii): eta~_N = O(log N) on divergent
orbits -- and the eps > eps_B route needs neither); clause (c) is a
direct corollary of (b). Both consumed rows stand in the wall area
([[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]] and
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]]; both read
proved, tier 1 with no stale mark in the live ledger at the filing of
the `refutation_review_2/` record (`collatz/standing.md` as of
2026-09-19T01:21:48Z, the tip that filing builds on, and as
regenerated at that landing), as that record read them on
2026-09-18T23:06:10Z and its grader on 2026-09-19T00:15:11Z, and as
the earlier record read them on 2026-09-18T14:25:53Z; each on the
refutation review filed under its own `evidence/verify/`), so the
depends_on edges resolve in-tree; the consumption is also carried
inline in the statement so clause (b) reads self-contained; the L29(i)
reading is also the divergence dichotomy
[[theory/g1_tower/L308_tower_ledger/_index|L308]] cites at its
quantifier fence. The grade is written conditional on
those two rows (its second condition), so the `wiki/verification.md`
"Grading and claim standing" sentence governs the acceptance: if L29
or L63 later falls to tier 0 for want of a retained record rather than
by refutation, the acceptance stays in force and this card discloses
the premise's live standing, the grade being governed by its
condition; a refutation of L29(i) or L63(ii) would make L521 stale.
The battery verifies every display in vivo and the necessity witness
pins the hypothesis boundary: the first-recorded draft of this package
quantified over ALL positive orbits and was refuted before circulation
by its own machine leg (the trivial-cycle drag realizes permanent
anchored dips on convergent orbits); the divergence-hypothesis form
here is the repaired, machine-checked statement, and the witness
x_s = 2^20 - 1 is committed in the evidence so that repair stays
load-bearing. Consumers read the package by clause: as their pages
state it, L308 consumes (a), (b), (c), the [d2] fence price and the
(e) ceiling, L309 reads the (e) ceiling, and L305's
killshapes-reopening door reads the funded-window value floor of (d);
none reads [d1], as the grade of 2026-09-18T14:25:53Z found from this
card's consumer paragraph, so the refutation of the frozen [d1]
touched no consumer's reading; the grade of 2026-09-18T23:06:10Z finds
that every clause they read survived, so no consumer reassessment
follows (its fourth condition).

The frozen record also cross-checked floor/ceiling verdicts against
a separately-custodied window checker; that checker is not part of
this corpus, so the leg is not carried -- the displays are instead
re-verified directly by exact integer comparison on every battery
window here.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this
claim on the structure line as the pricing frame: the two exact
primitives whose clauses floor, fence, and ceiling every
tower-shaped divergence scenario the ledger and forge confront]].

## Roadmap

- [x] The refutation-charge review of the statement frozen on
  2026-09-18T14:25:53Z is filed under
  `evidence/verify/refutation_review/` with its report,
  grade, legs and planted controls; its refutation of the frozen
  [d1] is repaired in the statement and proof and disclosed in
  Standing.
- [x] Tier 1: the fresh blind refutation-charge review of the
  statement as repaired after 2026-09-18T14:25:53Z ([d1] carrying the
  minimality hypothesis, with the three label repairs), frozen on
  2026-09-18T23:06:10Z, is filed under
  `evidence/verify/refutation_review_2/` with its report (subject
  date, paths, scope, verdict, independence section, parts (a)-(e)), a
  distinct grader's grade, legs and planted controls; verdict
  refutation-failed, grade PASS, tier 1 asserted; the card records
  tier 1 on it and asserts none of its own.
- [ ] The (e) asymptotic glosses and forcing sentence (Findings 3 and
  4 of the `refutation_review_2/` review; finding 7 of the
  `refutation_review/` review): say that the o(1) in "rate <= L3 - 1 +
  o(1)" is (C_s + eta~_N)/N, o(1) on divergent orbits by L63(ii) and
  supplied by the growth hypothesis itself (unbounded depth forces
  unbounded value by the LOCK, hence divergence by L29(i)), and state
  "LINEAR depth growth at rate rho > 0 forces sustained density >= (1
  + rho)/L3" explicitly as a liminf statement along the growth -- it
  is false per window (x_s = 2, N = 1 has rho = 1 at density 0; 14 ->
  7 has rho = 3 at density 0); a statement and proof edit to be
  disclosed when made, which under the frozen-statement rule
  (`wiki/verification.md`, Grading and claim standing) refreezes the
  statement and needs its own review.
- [ ] Statement and proof wording the `refutation_review_2/` review
  found, each an edit to reviewed bytes to be disclosed when made
  under the same rule: [d2]'s gloss "linear in the START'S log-value"
  describes only the C_s term (Finding 5); Route 2's display should
  name the value at the shifted anchor rather than x_s (Finding 6);
  (d)'s "pd-endpoint" hypothesis is unused and may be dropped (Finding
  8); clause (c)'s "linear-rate tower" and "density-deficient anchored
  subsequences" are undefined in the statement (Finding 7; finding 10
  of the `refutation_review/` review), its auditable content being (b)
  plus liminf O/N >= 1/L3; and the proof's Route 1 parenthetical ("the
  odd points are eventually large") names a weaker mechanism than the
  packing bound it cites (Finding 9).
- [ ] Evidence wording the reviews found, edits to reviewed bytes the
  grade permits without touching the statement, to be disclosed in
  `evidence/_index.md` and here when made: relabel LP0's certificate
  372^24 < 2^39 123^24 as delta*_41 > 8/13 (Finding 1; finding 11 of
  the `refutation_review/` review; it does not certify delta*_41 <
  1/L3, which is 124 > 123); rewrite the docstring's LP5 failing input
  so that only the right-hand-side swap (24, 15) -> (15, 24), or
  dropping the funding filter, is named (Finding 2); say that LP5's
  anchored leg anchors within the capped window and that its funding
  check is tautological there (Finding 9); and record why the
  `d3_profile` upper seed 3 bit_length(x_L + 1) bounds D3(x_L)
  (finding 5 of the `refutation_review/` review: 3 v(x_k) - 2k <= 3
  log2(x_0 + 1) + (3 L3 - 5) k, 3 L3 - 5 < 0).
- [ ] The map bracket asserts D3 attained without proof (finding 2 of
  the `refutation_review/` review); the tail bound above proves it,
  and the grade of 2026-09-18T23:06:10Z re-derives it; a statement
  edit to be disclosed when made.
- [x] The divergence hypothesis of (b) is pinned necessary by the
  committed witness x_s = 2^20 - 1; the repair stays load-bearing in
  the evidence.
- [x] No proves-too-much exposure: the 5x+1 map-genericity split is
  documented and machine-checked.
- [ ] Deep-top is not killed: nothing here constrains depths
  diverging at liminf anchored density >= 1/L3 beyond (e)'s prices.
- [ ] The moving-window tower reading is fenced by [d2], not killed:
  recurrence of re-anchored deficit windows is not excluded.

**Next:**

1. Price the recurrence of re-anchored deficit windows -- the [d2]
   start-value bill is the named instrument; L305's
   killshapes-reopening door poses the recurrence question (its
   shape (B)) and reads clause (d), whose drop bound the bill is
   priced from.
2. Work the deep-top face through (e)'s density trade: linear depth
   growth at rate rho forces sustained density >= (1 + rho)/L3.
