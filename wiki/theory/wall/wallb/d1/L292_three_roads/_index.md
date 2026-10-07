---
name: theory/wall/wallb/d1/L292_three_roads
desc: |
  L292 (the joint three-roads theorem, F2 round-3): THEOREM TR — at
  every pd anchor and every integer level D, ONE exact integer
  compare splits D-CLEAN (the bounded-dip event conclusions hold AT
  that anchor with B = D) from D-DIPPED (the dip refines in exact
  integers: mass > D/2 or launch depth > D/30); COROLLARY TR-c — on
  any divergent tail at least one of the frequency, mass, and depth
  roads runs at unbounded scale, tied by the (1, 1/2, 1/30) constant
  system. Proved; map: T, q = 3 only.
tags: []
sources: []
id: L292
statement: |
  q = 3 throughout; no general-q claim. T, v, D3, pd, Phi, the parity
  word, factor excess, and the settlement machinery exactly as at
  [[theory/wall/wallb/d1/L265_run_ledger/_index|L265]] and
  [[theory/wall/wallb/d1/L266_every_horizon_demand/_index|L266]]; Phi_min(a),
  the forward Phi-dip Delta(a), dip segments, and DL0-DL3c exactly as
  at [[theory/wall/wallb/d1/L291_dip_ledger/_index|L291]] (one evaluator
  stack; the shared tools package fixes the definitions);
  K_up = 62539/39168 and the demand wall 39168/62539 are L265's
  certified constants. Every committed sign decision is an integer
  power comparison; all decimals are display-only.
  THEOREM TR (POINTWISE CLEAN-OR-DIPPED TRICHOTOMY): divergent
  T-orbit, s0 past its last point < 41, rational alpha < 39168/62539,
  a ANY pd time >= s0, D in Z_{>=1}. EXACTLY ONE of the two cases
  holds — the split is the single exact integer compare Phi(x_a) vs
  2^D Phi_min(a), with the boundary going to clean — and each case
  carries its conclusion:
  (i) a is D-CLEAN (Delta(a) <= D). Then for EVERY S in Z_{>=0}, with
  m_D(alpha, S) := the least integer m with 24 (1 - alpha K_up) m >
  D + (15 + 24 K_up) S and k' := the first pd time > a + m_D: the
  window (a, k'] contains a pd time of depth > S or the word on
  [a, k') has a factor of excess > S; k' - (a + m_D) <=
  (3/2) v(x_{k'}) + 1; hence EITHER an event of size > S lies within
  G_D := m_D + floor(3S/2) + 1 steps of a, OR v(x_{k'}) > S — the
  settlement point is itself the deep event, its distance priced by
  its own depth. These are DL2's conclusions AT the single anchor a
  with B = D: the one new step is the PER-ANCHOR RESCOPING — DL1's
  proof uses only Delta(a) itself, never any other anchor's dip, so
  the anchor's own cleanliness is the only hypothesis needed.
  (ii) a is D-DIPPED (Delta(a) > D). Then the segment (a, b*) to the
  forward argmin b* (attained and pd; b* > a) is a dip segment with
  d := Delta(a) > D, and DL3c refines through d > D in EXACT
  INTEGERS: EITHER 15 Delta_v >= -d/2 and the segment carries
  sub-critical mass 24 n - 24 O L3 >= d/2 > D/2 (integer forms
  3^{48O} Phi(x_a) <= 2^{48n} Phi(x_{b*}) and 2^{48n} > 3^{48O} 2^D),
  OR 15 Delta_v < -d/2 and the anchor itself is deep:
  v(x_a) > d/30 > D/30 (integer forms Phi(x_{b*}) 2^{30 v(x_a)} >
  Phi(x_a) and 30 v(x_a) > D).
  COROLLARY TR-c (THE THREE ROADS, global form): on any divergent
  T-orbit tail (s0, alpha as above), AT LEAST ONE of:
  (R1 FREQUENCY ROAD) some finite rational B bounds every dip
  (Delta(a) <= B at every pd a >= s0), and then DL2/DL2c hold
  verbatim — events of EVERY size recur from EVERY pd anchor with
  the explicit B-constants (m_B, G = m_B + floor(3S/2) + 1, and the
  P_C partition floor on depth-capped stretches);
  (R2 MASS ROAD) dip segments of unbounded sub-critical mass
  24 n - 24 O L3 occur — ones-density below the critical 1/L3 by
  (d + 15 Delta_v)/(24 n L3), the RL-defer manufacture terrain;
  (R3 DEPTH ROAD) pd anchors of unbounded germ(-1) depth occur,
  realized as launch points of dips. The pigeonhole runs at the
  INTEGER level D0 := floor(max(2 M0, 30 V0)) + 1 — TR quantifies D
  over Z_{>=1}, and max(2 M0, 30 V0) itself need not be an integer.
  THE CONSTANT SYSTEM: the TR triple (1, 1/2, 1/30) in log2-Phi
  units ties the roads through one level parameter — a dip of size D
  forces mass > D/2 or launch depth > D/30, and a dip profile
  bounded by D yields R1's constants at B = D (m_D, G_D, P_C).
  WITNESSES AND CONFRONTATION (calibration, finite engineered grids):
  the G4 witness x_0 = 2^100 (3 2^300 - 1) isolates the R2 mechanism
  in pure form — 0^100 pd-free all-even, settlement depth exactly
  300 at k = 100, the deferral-ledger identity EXACT in vivo
  (3*300 = 2*100 + 700 with carried head D3(x_0) = 700), interior
  Phi drop exactly 2^1400 (the deferral dips Phi transiently; DL1c
  prices the delay). The deep-launch family eng(t, 1) = 3 2^t - 1
  fires the depth horn at every member (pd at index 0 with v = t
  exactly; launch depths unbounded along the family). The
  construction-side deep-schedule tower (the 250-letter 1^j 0^3
  stretch with its nine funded hops, replayed by this cluster's own
  stack at L291) reads the same three roads from the construction
  side: its cash points alternate with GROWING paying counts
  (2, 3, 5, 6, 8, 10, 11, 13) — R1's cadence; every funded hop buys
  its depth by deferral at the 2/3 exchange (O = N - 3, OL1) — R2's
  micro-mechanism; its settlement depths strictly increase 8..40 —
  R3's growth. The engineered tower realizes all three roads at
  FINITE scale; a genuine divergent tail must carry at least one at
  UNBOUNDED scale.
  WHAT IS NOT CLAIMED: (1) NO unrealizability claim — TR-c says
  every divergent tail walks at least one road, NOT that any
  integral orbit can sustain one; (2) the roads are NOT exclusive
  (an orbit may walk several; the battery's horn split — 3,047 mass
  / 675 depth on this folder's battery — is data, not structure:
  independent evaluator stacks over their own batteries realize
  different splits); (3) TR(i)'s conclusion is conditional on the
  anchor's OWN cleanliness only — that is the theorem's point — but
  DL2c's re-anchoring chain still needs the profile bound along the
  chain; nothing here strengthens DL2c; (4) the split value Delta(a)
  is TAIL-GLOBAL (its exact computation needs the infinite forward
  orbit); in-window checks are sound ONE WAY — window-DIPPED
  certifies dipped outright, window-CLEAN certifies only the settled
  in-window checks (the realized settlement drop <= the window dip
  <= the true tail Delta); (5) witness families are finite
  engineered grids — calibration of the horn logic, never divergence
  evidence; (6) the deferral reading of the mass road is ONE
  mechanism, not exhaustive — sub-critical mass also accrues on
  zero-deferral coast zones (the coast horn, L293). Every
  quantitative leg above is machine-checked in exact integer
  arithmetic by this claim's evidence [map: T, q = 3]
status: proved
tier: 0
depends_on: [L265, L266, L291]
created: 2026-07-24T02:10:00Z
updated: 2026-10-07T19:33:14Z
---

# theory/wall/wallb/d1/L292_three_roads

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L292_three_roads/_proof|_proof]]: Proof of L292: the trichotomy split by integer-order trichotomy on
one exact compare; the clean case by rescoping DL2 to the single
anchor (DL1's proof uses only Delta(a) itself); the dipped case by
chaining DL3c through d > D into two exact integer refinements;
TR-c by pigeonholing at the integer level
D0 = floor(max(2 M0, 30 V0)) + 1.

[[theory/wall/wallb/d1/L292_three_roads/evidence/_index|evidence/]]: Machine evidence for L292: the m_D constant grid with headline pins
and delay bracket, the pointwise trichotomy sweep (split exactness,
per-anchor clean conclusions on settled cells, both dipped
D-refinements in exact integers), the integer-D0 pigeonhole with
its gap witness, the G4 mass-road witness with the exact in-vivo
ledger identity, the deep-launch depth-road family under the pinned
selector, and the confrontation columns. Exact arithmetic; quick
~0.5 s, full ~1 s; exit 0 = green.

***

**Significance.** L291 names the dip dichotomy — bounded dip profiles
give explicit event recurrence, unbounded dips force the mass-or-depth
machinery — and leaves it as terrain. This claim is F2 round-3: the
dichotomy upgraded to a proved trichotomy, POINTWISE at every pd
anchor and every integer level, with the constant system explicit.
The upgrade costs exactly one new proof step: DL2's hypothesis is
per-anchor. Its event conclusion invokes DL1 at the single anchor a,
and DL1's proof uses only Delta(a) itself — never the dip profile at
any other anchor — so "Delta(a) <= D at this one anchor" already
buys the full event-lag-disjunction package there. Everything else is
assembly: the D-DIPPED case chains DL3c through d > D into two exact
integer refinements, and the global corollary pigeonholes a
level parameter through the trichotomy. The result ties the lane's
three terminal terrains — recurring events with explicit gaps,
unbounded sub-critical mass, unbounded launch depth — through one
integer D, and the construction-side tower realizes all three at
finite scale, sharpening the realizability question the trichotomy
routes but does not answer (the door).

**Conventions.** T is the 2-branch map, q = 3 committed domain (the
shared tools package fixes the definitions); step counts are T-steps.
Divergence means unbounded (consumed in T-orbit form; proved for the
charter map C as L29(i) with kernel-closed transport). The anchor
machinery — D3's attained max with certified stopping, the pd
predicate, the strengthened min-Phi attainment (M3) — is L304's
terrain, consumed as stated; pd-recurrence (OL0) and the per-step
ledger (W2) are
[[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]]'s; the base
objects at the proof layer — D3's attained max, the pd predicate,
and the potential Phi(x) = x^24 2^{5 D3(x)} — are consumed as
defined objects from the amortization interface shell, which has no
claim of its own: its content is a pointer to a proof artifact, not a
stated proposition; a kernel warrant for these objects, when one
lands, flows through the corpus audit manifest. From
[[theory/wall/wallb/d1/L265_run_ledger/_index|L265]] this claim consumes
RL1, RL-defer, and the N1-N3 certificates with K_up and the wall;
from [[theory/wall/wallb/d1/L266_every_horizon_demand/_index|L266]] it
consumes MF1 (anchor-agnostic self-pricing) and MF2 via DL2; from
[[theory/wall/wallb/d1/L291_dip_ledger/_index|L291]] it consumes the whole
dip machinery — Delta(a), DL0, DL1, DL2, DL2c, DL3, DL3c — as
committed, re-deriving none of it. The deferral-ledger identity
3 dep = 2 g + carried-D3-head is L305's content, exercised here
exactly in vivo on the G4 witness. Phi-comparisons are exact integer
comparisons of x^24 2^{5 D3(x)}.

**Scope.** q = 3, integral T-orbits, tail statements at odd points
>= 41. D, S, M0, V0 are explicit parameters; nothing here asserts
which road any orbit walks. The trichotomy is pointwise and its
clean case is anchored: no claim propagates cleanliness from one
anchor to another, and the frequency road's full chain (DL2c) still
requires the profile bound at every chain anchor. The
construction-lane exploration clauses this row confronts are
consumed as data through the deep-schedule table replayed by this
cluster's own evaluator stack; the funded gaps of that engineered
schedule (9..37) sit an order of magnitude inside DL2c's coarse
floor (P_C = 93 at C = 40, alpha = 53/100, S = 1, with B = 63 the
stretch's realized dip bound) — the floor's coarseness is the price
of universality, not an error term.
Calibration convention, pinned: the depth-horn d-floor list
(16, 0, 15, 39, 47, 55, 62, 70) along eng(t, 1), t = 8..64 step 8,
selects the dip segment endpoint as the FIRST pd time k >= t with
Phi(x_k) < Phi(x_0) (the full-climb segment). An independent
recomputation under a different natural selector (forward argmin
over a bounded window) reproduces six of the eight entries (t = 16
and t = 24 differ) while preserving the strict growth on t >= 24 —
the list is convention-sensitive calibration data, never a verdict
input; the horn certificates themselves are selector-independent.

**Area frame.** [[theory/wall/_index|The wall chapter's grading sharpened to a
pointwise trichotomy: one exact integer compare per anchor and level
separates the clean case from the dipped refinements, tying the lane's
three terminal terrains through one constant system — with realizability
at unbounded scale the honest open door]].

**Standing.** Proved (see [_proof.md](_proof.md)); every certificate,
exact constant, witness, and confrontation column in the statement is
exercised by this claim folder's evidence in exact integer
arithmetic, and the whole trichotomy chain — the split's exactness,
the per-anchor rescoping, both D-refinements, and the repaired
pigeonhole — was independently re-derived at verification with no
gap found; no record of that verification is retained in this tree,
so it warrants no tier and the card stays at tier 0
(author-recorded). Two statement subtleties are instructive
mathematics, not history: (1) TR-c's pigeonhole must be run at an INTEGER level — TR
quantifies D over Z_{>=1} while max(2 M0, 30 V0) can be a proper
fraction (at M0 = 1/3, V0 = 1/45 it is 2/3, where TR simply does not
apply), so the corollary sets D0 := floor(max(2 M0, 30 V0)) + 1,
which is admitted by the quantifier, strictly exceeds the max, and
makes both contradiction inequalities strict. A first draft applied
TR at the raw max; the quantifier-domain mismatch was a real gap,
found by re-deriving the corollary from scratch, and the integer
step closes it. (2) The window soundness of the clean case runs ONE
WAY and the direction matters: Delta(a) is tail-global, so a window
can certify DIPPED outright (the window dip already exceeds D) but
never clean-for-the-tail — the settled in-window checks are sound
because the case-(i) proof needs only the realized settlement drop,
which the window dip dominates. A draft fence stated the ordering
backwards; the corrected reading is on the statement and the
machine-leg fences. The machine record this row historically
summarized carried a stale executed-check count in its display; a
recorded recount fixed it at 15 strict-PASS legs, exit 0 —
the corrected count is primary, and no verdict was scoped by the
display; the evidence re-homed into this folder runs 16 checks.
The dependency set above is rebuilt from the verification record's
itemized upstream reads (the frozen compressed line carried
an unresolved placeholder; the in-cluster edges are L265, L266,
L291, with L304, L241, L29(i), L305 cited bare and the amortization
interface shell, which has no claim of its own, see the conventions
above — L304's verification-time mitigation provenance is recorded on
L265 — and the construction-lane exploration clauses consumed as
confrontation data). The machine leg is restated by content and
re-homed into this folder, self-contained per the area's evidence
law. The open face is a door: realizability — which road can an
integral orbit sustain at unbounded scale.

## Roadmap

- [x] Proved as stated: the pointwise trichotomy TR (one exact
  integer compare per anchor and level, both D-refinements exact)
  and the three-roads corollary TR-c with the (1, 1/2, 1/30)
  constant system, every leg machine-checked in exact integer
  arithmetic (quick ~0.5 s, full ~1 s, exit 0).
- [x] Tier 0 (author-recorded): the whole trichotomy chain was
  independently re-derived at verification with no gap, with no
  verification record retained in this tree; the first draft's
  integer-pigeonhole gap and the backwards draft fence are both
  repaired on the statement, and the re-homed evidence runs 16
  checks.
- [x] The construction-side tower realizes all three roads at
  finite scale, so no finite-scale obstruction exists.
- [ ] The realizability gap —
  [[research/wall/wallb/d1/three_roads_l292/doors/realizability/_index|realizability]]:
  whether any positive-integer orbit can sustain any of the three
  manufacture demands at unbounded scale.

**Next:**
1. Attack one road's realizability at unbounded scale on its own
   terrain: R2's zero-deferral coast mechanism is worked at L293
   and onward (its deferral mechanism is already priced exactly by
   the L305 ledger identity); R3 is the germ(-1) consumption
   question of the construction lane's spectrum combinatorics.
2. Strengthen the frequency road's chain: TR(i) is per-anchor by
   design, but DL2c still needs the profile bound along the whole
   chain — closing that gap would make R1's recurrence
   unconditional on clean tails.

## Research

Approaches and exploratory work concerning L292 are collected in
[[research/wall/wallb/d1/three_roads_l292/_index|its research collection]].
