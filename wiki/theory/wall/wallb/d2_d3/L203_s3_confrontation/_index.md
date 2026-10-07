---
name: theory/wall/wallb/d2_d3/L203_s3_confrontation
desc: |
  L203 (the s3 confrontation): potential-indexed schedules
  delta(x) = delta_r(R(x)) never open the fixed-template MARF
  class. Positive delta_r subsumes into L202 a fortiori; the
  level-degenerate variant collapses by dichotomy — either an
  explicit family window violates, or (alpha, B0, B1) = (0, 0, 0)
  exactly, where the base-family value test, the pure-gamma cycle
  kill, or a routing to the region door finishes. Lemma V (the
  family start-value formulas) is proved here. Map: T, q = 3.
tags: []
sources: []
id: L203
statement: |
  q = 3 throughout; T is the 2-branch map T(x) = (3x+1)/2 for odd
  x, x/2 for even x (the shared tools package fixes the map
  definitions; general-q displays use T_q(x) = (qx+1)/2 for odd x,
  q odd >= 3, L_q = log2 q, and carry no general-q claim). MARF
  class over a template (K, m, U) as in L167, K >= 2, U = U_PRIMARY
  = {x, x+1, x-1, x+3, 3x+1} committed, general finite U under the
  genericity proviso of L167's proof section "General finite U:
  genericity, correctly scoped" as a hypothesis; block aggregates
  B1 (forms c(x+1)), B0 (forms cx); E_C := alpha*K*(L3 - 1) -
  K*B1, E_D := -K*(alpha + B0). s3 = potential-indexed
  schedules: delta(x) = delta_r(R(x)) for a function delta_r on
  R's value range ("the requirement vanishes as the potential
  falls").
  LEMMA V (family start-value formulas; proved here): for
  t >= K + m + 6, DESC members x_0 = 2^t(2w+1) have R(x_0) =
  alpha*log2 x_0 + B0*t + c_D and CLIMB anchor members (x_0 =
  2^t(2j+1) - 1 at q = 3) have R(x_0) = alpha*log2 x_0 + B1*t +
  c_C, where every rest-form valuation in c_D, c_C is PINNED via
  the family's 2-adic limit (x* = 0 for DESC, -(q-2)^{-1} for
  CLIMB; u(x*) != 0 under the genericity proviso): at q = 3 on
  U_PRIMARY, DESC pins every non-block form at 0 and CLIMB pins
  x-1, x+3, 3x+1 all at 1. Jump starts are pinned constants plus
  alpha*log2 x_0 (the jump lives in the window response, not the
  start value). Value recessions: alpha + B0 (DESC) and alpha + B1
  (CLIMB) in the t-direction, alpha in the w-direction.
  THEOREM (the s3 confrontation; verdict: the shape never opens
  the class). (a) POSITIVE CASE, SUBSUMPTION: if delta_r > 0 on
  R's value range over {n >= n0}, the composition x |->
  delta_r(R(x)) is a pointwise-positive schedule and L202 applies
  A FORTIORI — no MARF is delta_r(R(.))-valid above n0. Quantifier
  note, stated so the instantiation is visible: L202 quantifies
  over ALL pairs (schedule, R); testing R against its OWN induced
  schedule is a legitimate instantiation, since the schedule
  quantifier is universal and carries no shape hypothesis the
  composition could violate. Potential-indexing changes what the
  REQUIREMENT reads, never what R reads. (b) LEVEL-DEGENERATE
  VARIANT (delta_r = 0 at or below a level r_0, positive above),
  NON-STRICT reading (windows below the level demand non-strict
  decrease): (b1) COLLAPSE DICHOTOMY — for every MARF, EITHER one
  of the four families exhibits an explicit window with
  Delta R > 0 (violating even the non-strict requirement), OR
  (alpha, B0, B1) = (0, 0, 0) EXACTLY and E_C = E_D = 0; no
  alpha != 0 survives. (b2) COLLAPSED RESIDUAL, base-family value
  test — at (0, 0, 0) every deep CLIMB/DESC window has
  Delta R = 0 exactly and Lemma V pins the start values to
  constants c_C, c_D; a constant above the level is a one-member
  violation. Honesty caveat, part of the claim: jump-window
  responses at the collapsed point are Delta-gamma constants
  g_F <= 0 which CAN satisfy a strict requirement — the test uses
  ONLY the two exactly-zero-response base families. (b3)
  PURE-GAMMA SUB-CASE, complete closure at the congruence level —
  if additionally every rest-form coefficient vanishes, R is a
  gamma table on Z/2^m; the K-window transition on Z/2^m is a
  finite digraph computed by COMPLETE 2^(m+K) enumeration (every
  edge realized by a full residue class mod 2^(m+K), hence above
  every n0); gamma telescopes to 0 around any realized cycle, so
  one above-level residue on a cycle gives a finite-certificate
  violation; if NO residue exceeds the level the schedule IS the
  zero schedule — vacuous, a hole, not a door. Committed grid
  K in {2, 4, 8}, m in {0, 2, 4}, where the digraphs are strongly
  connected (re-established independently). (b4) REST-FORM
  RESIDUAL with both base constants at or below the level: the
  strict region {x : R(x) > r_0} excludes the committed terrain —
  ROUTED to the region-restricted door with NO claim about that
  door's class; the interface any such treatment must read is
  Lemma V's value map (which families a sublevel region can
  exclude is controlled by the recessions alpha, alpha + B0,
  alpha + B1). (c) REQUIREMENT-OFF reading (no constraint at or
  below the level): region-restricted validity BY DEFINITION,
  routed as (b4); for alpha > 0 the L202 kill RE-FIRES inside the
  region (deep members of all four families sit above any fixed
  level by the adverse bound alpha*log2 x_0 >= alpha*(bitlen - 1),
  and the far-CLIMB violation lands at those members).
  Binding fences: G1 — (a) needs positivity on R's RANGE over
  {n >= n0} only; G2 — (b3) complete closure on the committed
  digraph grid only, general-(K, m) strong connectivity NOT
  claimed; G3 — (b4)/(c) are ROUTING verdicts, not kills; G4 —
  K >= 2, q = 3 committed, mechanism machine-checked at
  q in {3, 5, 9}; G5 — other zero-set semantics (non-sublevel
  zero sets, stochastic or measure readings) are region-door
  terrain outright.
status: proved
tier: 0
depends_on: [L202]
created: 2026-07-24T03:58:00Z
updated: 2026-10-07T20:03:03Z
---

# theory/wall/wallb/d2_d3/L203_s3_confrontation

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L203_s3_confrontation/_proof|_proof]]: Proof of the s3 confrontation: Lemma V (start values pinned via
each family's 2-adic limit), the subsumption of positive
potential-indexed schedules into L202, the collapse dichotomy by
the zero-slack system on the cancellation identity, and the
finishing legs at the collapsed point — base-family value test,
pure-gamma cycle kill, and the region-door routings.

[[theory/wall/wallb/d2_d3/L203_s3_confrontation/evidence/_index|evidence/]]: Fresh machine evidence for L203 on the shared harness: the
enclosure selftest, Lemma V's 1296 start profiles pinned on the
(q, K, m) grid, the 10-instance collapse-dichotomy battery
dispatched exactly as the case map, 9 complete 2^(m+K) digraph
enumerations (strong connectivity + cycles through every
residue), and the above-level re-kill (8 members). Runtimes:
--quick ~0.1 s (q = 3 profiles, 6 digraphs); full ~0.1 s.
Exit 0 = green.

***

**Significance.** The vanishing-schedule door's third charge:
schedules that read the potential itself. The positive case dies by
the cleanest mechanism in the lane — subsumption into the
schedule-uniform kill
[[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_index|L202]], whose
universal schedule quantifier accepts the induced composition with no
shape hypothesis to violate. The level-degenerate variant is the
shifted-potential alias shape in schedule clothing, and its
disposition is re-proved here self-contained: the zero-slack system
collapses every non-degenerate MARF before any positivity is demanded
— even MARGIN ZERO closes everything but the single point
(alpha, B0, B1) = (0, 0, 0), the format's one order-consuming atom
stripped. What remains at the collapsed point is finished by reading
VALUES instead of increments (Lemma V), by complete congruence
enumeration (pure gamma), or is routed honestly out of this door.
Lemma V is the piece that outlives the verdict: the value map is the
interface between this format's terrain and any region-restricted
treatment — what survives the door is an interface, not a candidate.

**Conventions.** Map convention T (shortcut), q = 3 fixed; general-q
displays (L_q = log2 q) are mechanism notes at q in {3, 5, 9}, never
a general-q claim. Exact arithmetic only; verdict words spelled out;
no inequality displayed in decimals. Sign decisions on limit
expressions a + b*L3 route through the certified enclosure ladder
p/s < L3 < (p+1)/s re-proved from big-int powers at every evidence
run — fail-loud, never guessed. Window corrections enter only through
the one-sided rational bounds of Lemmas E1/E2 (proved on the
[[theory/wall/wallb/d2_d3/L201_threshold_table/_proof|L201 _proof.md]]),
always on the adverse side. The family system (CLIMB, DESC, JUMP_X1,
JUMP_X) and the cancellation identity E_C + (L3 - 1)*E_D = -K*B1 -
K*(L3 - 1)*B0 are as stated on
[[theory/wall/wallb/d2_d3/L201_threshold_table/_index|L201]] and
[[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_index|L202]] (each
page self-contained by lane convention).

**The case map.** Five branches, total by construction: (a) positive
delta_r — subsumption; (b1) non-collapsed MARF — an explicit named
family window with Delta R > 0; (b2) collapsed with a base constant
above the level — one-member value violation; (b3) collapsed pure
gamma — cycle kill or vacuous; (b4)/(c) — routed to the region door.
The two dichotomy horns are exhaustive by the zero-slack linear
system: B1 <= 0, B0 <= 0, E_D <= 0, E_C <= 0 force both sides of the
cancellation identity to vanish, pinning (alpha, B0, B1) = (0, 0, 0)
— [[theory/wall/wallb/d2_d3/L203_s3_confrontation/_proof|_proof.md]]
spells the system out. An adversarial verification hunted for a
configuration escaping all five branches and found none — the horns
are exhaustive by the LP, not by enumeration.

**Fences.**

- G1 — the subsumption needs delta_r positive on the RANGE of R over
  {n >= n0}, not on all of the reals.
- G2 — (b3)'s complete closure is claimed on the committed digraph
  grid (K in {2, 4, 8}, m in {0, 2, 4}, q = 3), where the
  enumeration IS the proof; general-(K, m) strong connectivity is
  NOT claimed (see the general_km_connectivity door).
- G3 — (b4) and (c) are ROUTING verdicts: nothing here asserts the
  region-restricted class lives or dies (see the
  region_restricted_exit door; the region-door rows are cited bare
  as L204/L205/L249/L302/L303 terrain, with the refuted rows'
  successors L571/L572).
- G4 — K >= 2, q = 3 statement; mechanism machine-checked at
  q in {3, 5, 9}; no general-q theorem.
- G5 — other zero-set semantics (zero sets that are not sublevel
  sets, stochastic or measure-relaxed readings) are region-door
  terrain outright.
- A fence-bounded not-found is a fence datum, not a non-existence
  datum.

**Scope.** The MARF class, the four families, and the genericity
proviso are L167's (cited bare; the proviso is inherited as a
hypothesis exactly as on
[[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_index|L202]]). The
alias disposition is re-proved self-contained here — the historical
governance ruling on the shifted-potential shape is context, not a
load-bearing citation. In-cluster: leg (a) consumes L202 (the
subsumption target); Lemma V is proved here and cited in-cluster by
L202. The door-2 growing-window stratum (L301, L246, L247,
L248 in this lane) is disjoint terrain — there the window length
grows with the start; here the window is fixed at K and only what
the requirement READS moves.

**Area frame.** [[theory/wall/_index|The wall chapter's routing honesty: the
case map is total by construction — subsumption, explicit family
violation, value test, pure-gamma cycle kill, or an honest routing out
of the door — and what survives the verdict is an interface (Lemma V's
value map), never a candidate]].

**Standing.** Proved; the evidence re-derives every load-bearing
numeric (Lemma V's 1296 pinned start profiles on the (q, K, m) grid,
the 10-instance dichotomy battery dispatched exactly as the case
map, the 9 complete digraph enumerations with strong connectivity
and cycles through every residue, and the above-level re-kill with 8
members certified). The claim survived an independent adversarial
verification charged to refute it (frozen report, cited by author):
the case map's TOTALITY was attacked — a configuration escaping all
five branches was hunted and none exists, the two horns being
exhaustive by the zero-slack LP; the pure-gamma cycle death was
re-derived; and the erratum-scoping of the general-U proviso was
verified. Old-world verification history does not transfer as tier:
filed tier 0, the area verification ceremony re-grades. On 2026-10-07 the
statement's locator for the genericity proviso was corrected from
"L167's Blocks note", which no L167 page carries, to the L167 proof
section that states it; the mathematics is unchanged.

## Roadmap

- [x] Proved: the s3 verdict — positive potential-indexed schedules
  subsume into L202 a fortiori; the level-degenerate variant
  collapses by the zero-slack dichotomy to (alpha, B0, B1) =
  (0, 0, 0) and is finished by the value test, the pure-gamma cycle
  kill, or an honest routing.
- [x] Lemma V proved here — the value map that outlives the verdict,
  cited in-cluster by L202.
- [x] Evidence leg green: 1296 pinned start profiles on the
  (q, K, m) grid, the 10-instance dichotomy battery, 9 complete
  digraph enumerations, the above-level re-kill.
- [x] Adversarially hardened: case-map totality by the zero-slack
  LP is a survived attack surface; no prior scrutiny transfers as
  tier.
- [ ]
  [[research/wall/wallb/d2_d3/s3_confrontation_l203/doors/region_restricted_exit/_index|region_restricted_exit]]
  — the (b4)/(c) residuals and all G5 semantics are the region door's terrain,
  routed with Lemma V's value map as the priced interface; no claim here that
  the routed class lives or dies.
- [ ]
  [[research/wall/wallb/d2_d3/s3_confrontation_l203/doors/general_km_connectivity/_index|general_km_connectivity]]
  — (b3)'s complete closure holds on the committed digraph grid only; the
  all-(K, m) strong-connectivity statement is unclaimed.
- [ ] Tier re-grade: filed tier 0; Lemma V is already consumed
  in-cluster.

**Next:**

1. Area verification ceremony — Lemma V is load-bearing for L202's
   zero-set routing, and the frozen report's totality hunt is a ready
   refutation script.
2. Region-door work on the routed residuals consumes Lemma V's value
   map (recessions alpha, alpha + B0, alpha + B1); record outcomes
   on the region rows, not here.
3. Extend the pure-gamma closure per-template by re-running the
   2^(m+K) enumeration wherever a new (K, m) is needed; for the
   all-(K, m) statement, the 2-adic mixing the door wants already
   stands theorem-grade in-lane:
   [[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199's window
   bijection (class mod 2^(k+d) = parity word plus endpoint
   congruence)]] at (k, d) = (K, m) would give connectivity at every
   template — the route is recorded on the general_km_connectivity
   door.

## Research

Approaches and exploratory work concerning L203 are collected in
[[research/wall/wallb/d2_d3/s3_confrontation_l203/_index|its research collection]].
