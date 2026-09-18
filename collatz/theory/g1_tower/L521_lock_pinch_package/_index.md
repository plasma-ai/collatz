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
  log2(1 + 1/(3 x_j)) > 0; L3 = log2(3). Two exact primitives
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
  L29(1)), for every rational eps > 0 and every fixed anchor s, the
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
  C_s := log2 x_s + 1 - v(x_s) >= 0. [d1] At a fixed anchor s*,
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
  certificate 3^3 < 2^5 -- ADDITIVE to the unconditional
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
tier: 0
depends_on: [L29, L63]
created: 2026-07-23T22:05:00Z
updated: 2026-09-18T05:17:27Z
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
drops log-value by at most (5/13) C_s uniformly in its length
([d1]), so a funded density-deficient window must have pre-banked
~ (13/5) eps L3 N bits at its own start ([d2]) -- the re-anchoring
price of a moving-window tower. Clause (e) tightens the
depth-growth ceiling from the combinatorial 2/3 to L3 - 1 + o(1)
in elapsed-step terms, and quantifies that linear depth growth at
rate rho demands sustained density >= (1 + rho)/L3.

Consumers: [[theory/g1_tower/L308_tower_ledger/_index|L308]] consumes the
L3 - 1 elapsed-clock ceiling (its TL3) and scopes its kill verdict
against this row; [[theory/g1_tower/L309_tower_forge/_index|L309]] scopes
its wall classification with it; the atlas narrative of
[[theory/g1_tower/L305_arrival_depth_atlas_ii/_index|L305]] uses the
package as its pricing frame, and L305's killshapes-reopening door
reads the [d2] price line. The map-generic/3x+1-specific split in
the NOT-claimed block documents that the package kills nothing a
5x+1 divergence would need (5x+1's typical density 1/2 exceeds its
critical density, certificate 5 > 4): no proves-too-much exposure.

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

Proved, author-recorded at tier 0: the battery below is the author's
own machine evidence, and no report, grade or verification record of
an independent review of this claim is retained in this repository.
Clauses (a), (d), (e) are unconditional exact arithmetic;
clause (b) consumes exactly two external facts, cited in the
statement (L29(1): unbounded = divergent; L63(ii): eta~_N = O(log N)
on divergent orbits -- and the eps > eps_B route needs neither);
clause (c) is a direct corollary of (b). Both consumed rows stand in
the wall area ([[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]]
and [[theory/wall/drift/L63_quantified_drift_floor/_index|L63]]; both
read tier 1 in the live ledger, L63 on the refutation review filed
under its `evidence/verify/`), so
the depends_on edges resolve in-tree;
the consumption is also
carried inline in the statement so clause (b) reads
self-contained; the L29(1)
reading is also the divergence dichotomy
[[theory/g1_tower/L308_tower_ledger/_index|L308]] cites at its quantifier
fence. The battery verifies every
display in vivo and the necessity witness pins the hypothesis
boundary: the first-recorded draft of this package quantified over
ALL positive orbits and was refuted before circulation by its own
machine leg (the trivial-cycle drag realizes permanent anchored
dips on convergent orbits); the divergence-hypothesis form here is
the repaired, verified statement, and the witness x_s = 2^20 - 1 is
committed in the evidence so the repair stays load-bearing.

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

- [x] Proved, author-recorded at tier 0: clauses (a)/(d)/(e)
  unconditional exact arithmetic; (b) consumes exactly L29(1) and
  L63(ii) (both tier 1, read live), both in-tree; the battery
  replays every clause with frozen counts reproduced.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; no such review of this claim is described or
  recorded here.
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
   start-value bill is the named instrument, and L305's
   killshapes-reopening door already reads it.
2. Work the deep-top face through (e)'s density trade: linear depth
   growth at rate rho forces sustained density >= (1 + rho)/L3.
