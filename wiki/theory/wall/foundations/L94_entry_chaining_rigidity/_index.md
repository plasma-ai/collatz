---
name: theory/wall/foundations/L94_entry_chaining_rigidity
desc: |
  L94 (entry chaining and height rigidity): the exact two-germ
  structure of deep arrivals at rational germs of C -- sharp follow
  horizon with per-step 2-adic ledger; two-germ ultrametric
  decomposition (min at non-ties, >= lead + 1 at ties); height
  obstruction (in-horizon arrival beyond the local height happens
  exactly at tie steps); same-cycle clause; run decomposition into
  phase-matches / ties (any non-matching phase, same-cycle included)
  / exhaustion-priced cold re-entries. Proved; map: C.
tags: []
sources: []
id: L94
statement: |
  Charter map C on Z_2 (odd x -> 3x + 1, even x -> x/2; the shared
  tools package fixes the definition; v_2 extends to rationals with
  odd denominator). Let w be a realizable golden-mean word with
  periodic point x_w as in L65, z_t = C^t(x_w) its rational cycle
  (z_t depends only on t mod p), and e_w(t) the number of even
  symbols among the first t symbols of w^inf (e_w(0) = 0). Let
  y in Z_2 have entry depth d = v_2(y - x_w) >= 1 (intended
  application: y a positive integer value of an orbit, arriving per
  L65(ii')). The HORIZON of the entry is {t >= 0 : e_w(t) <= d - 1},
  with lead(t) = d - e_w(t); the horizon is STRICT -- the boundary
  time with halvings consumed equal to d lies outside it, (i)-(iv)
  claim nothing there, and (v) classifies boundary and
  after-boundary arrivals as exhaustion events. Then:
  (i) CHAINING, sharp follow horizon: for every horizon time t the
  C-itinerary of y agrees with w^inf through symbol t, with
  per-step ledger v_2(C^t(y) - z_t) = lead(t); at the first time t*
  with e_w(t*) = d the difference C^{t*}(y) - z_{t*} is odd, so the
  parities differ and the itinerary of y disagrees with w^inf at
  symbol t* exactly -- agreement holds strictly up to t*, never
  through it.
  (ii) TWO-GERM DECOMPOSITION: let xi in Z_2 be any second target
  and, for horizon times t, put H_t = v_2(z_t - xi) in
  [0, infinity]. Whenever C^t(y) != xi: if lead(t) != H_t then
  v_2(C^t(y) - xi) = min(lead(t), H_t); if lead(t) = H_t (a TIE)
  then v_2(C^t(y) - xi) >= lead(t) + 1 (the two odd units sum to an
  even number: the tie bound is +1, not merely >=).
  (iii) HEIGHT OBSTRUCTION, the handoff channel: for horizon times
  t with z_t != xi (H_t finite), v_2(C^t(y) - xi) > H_t if and only
  if lead(t) = H_t, and at such a tie step the arrival depth is
  >= H_t + 1 automatically. With the height H(w -> xi) = max over
  one period of v_2(z_t - xi) -- finite and exactly computable
  whenever xi is not on the cycle of x_w -- any in-horizon arrival
  at xi at depth exceeding H(w -> xi) can happen ONLY at a step
  where the lead has decayed to the local height exactly. Deep
  cross-cycle handoff is impossible outside the tie channel.
  (iv) SAME-CYCLE CLAUSE: if xi = z_{t_0} for some horizon time
  t_0, then v_2(C^{t_0}(y) - xi) = lead(t_0) exactly: a same-cycle
  arrival at full residual depth is automatic at the matching
  phase (the episode phases of L65(i) are the case t_0 === 0
  mod p).
  (v) RUN DECOMPOSITION: along the orbit of any y in Z_2 consider
  the germ arrivals (u_i, d_i, t_i) -- times t_i with
  v_2(C^{t_i}(y) - x_{u_i}) = d_i at realizable words u_i. Fix any
  height bound B >= the maximum, over ordered germ pairs INCLUDING
  same-cycle and same-germ pairs and over non-matching phases
  z_t != xi, of v_2(z_t - xi), and call an arrival DEEP if
  d_i > B. Then between consecutive deep arrivals exactly one of:
  (1) PHASE MATCH -- the arrival time lies inside u_i's horizon and
  x_{u_{i+1}} = z_t, the current phase point of u_i's cycle: exact
  ledger depth d_{i+1} = d_i - (halvings between), by (iv);
  (2) TIE -- inside u_i's horizon and x_{u_{i+1}} != z_t, on ANY
  cycle, u_i's own included: the step is a tie,
  d_i - (halvings between) = H_t <= B, and d_{i+1} >= H_t + 1, by
  (ii)+(iii); (3) EXHAUSTION -- outside u_i's horizon: the orbit
  spent >= d_i halvings after arrival i before arrival i+1 (a COLD
  re-entry; no constraint from germ i survives except the
  exhaustion cost itself). Same-cycle runs are NOT all
  ledger-decaying: a same-cycle tie resets depth beyond the ledger,
  and any counting argument consuming "same cycle implies ledger
  decay" is unsound [map: C]
status: proved
tier: 0
depends_on: [L65]
created: 2026-07-23T20:45:00Z
updated: 2026-10-07T19:54:02Z
---

# theory/wall/foundations/L94_entry_chaining_rigidity

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L94_entry_chaining_rigidity/_proof|_proof]]: Proof of L94 (entry chaining and height rigidity): (i) by the
symbol-level parity-tracking induction; (ii) by the ultrametric
inequality with the equal-valuation case forced one level up;
(iii) and (iv) by direct application; (v) by an exhaustive case
split on horizon membership and phase match, with the necessity
of the phase-match (not cycle-membership) split witnessed on the
27-orbit.

[[theory/wall/foundations/L94_entry_chaining_rigidity/evidence/_index|evidence/]]: Machine evidence for L94: the chaining/sharp-horizon protocol at
the germs -1 and -5, the two-germ decomposition at ordered germ
pairs, the zero-hit forbidden-region sweep with its armed tie
channel, the same-cycle phase-match realization, the exhaustive
period <= 9 height table, the 27-orbit anchor, the corrected
trichotomy classifier with both same-cycle tie witnesses pinned,
and the 5x+1 map-genericity control.

***

**Significance.** Where
[[theory/wall/foundations/L65_shadow_episode_structure/_index|L65]] bills a single deep
entry -- forced periods, exact values, exponential exit -- this page pins down
what can happen BETWEEN deep entries: the exact two-germ structure of every deep
arrival sequence. The follow horizon (i) is sharp to the symbol; the ultrametric
decomposition (ii) leaves no slack (min at non-ties, forced extra level at
ties); and the height obstruction (iii) closes the only imaginable free channel:
within a horizon, arrival at another germ beyond its local height is impossible
except at the tie steps where the decaying lead meets the height exactly. The
run decomposition (v) packages this as an exhaustive trichotomy -- phase-match,
tie, exhaustion -- so the entry-tracking gap of L65(iii) reduces to exactly two
channels: tie chains and exhaustion-priced cold re-entries. The refusal is new
obstruction content ("deep cross-cycle non-tie in-horizon handoff" is dead,
exact arithmetic, no exceptions); the realization direction stays deliberately
open and is filed as the
[[research/wall/foundations/entry_chaining_rigidity_l94/doors/tie_chains_cold_reentries/_index|tie_chains_cold_reentries]]
door.

**Conventions.** The map is the charter map C on Z_2 throughout; the
word apparatus (golden-mean words, realizability, periodic points) is
L65's. The horizon convention is pinned in-statement and is STRICT:
the boundary time (halvings consumed = d) is outside it. The boundary
is in fact fully permissive -- every (germ, depth) handoff
configuration is realized there from every germ point whose word has
a valuation->= 2 slot (the boundary realization of the lock-in row
[[theory/spine_potential/L112_germ_channel_lockin/_index|L112]], whose
boundary consumed = d is inhabited at every target depth; from the
fixed point -1 the boundary is unreachable, its word admitting no
undershoot exit) -- so no congruence obstruction lives at
the boundary, and the strict convention is what makes (i)-(iv) exact
rather than hedged.

**The phase-match/cycle-membership distinction is load-bearing.** The tie case
of (v) is phase-local, not cycle-local: what matters at an in-horizon arrival
is whether the target germ IS the current phase point z_t, not whether it lies
on the same cycle. Itinerary-following does not force an arrival germ to be the
current phase point, and same-cycle arrivals at non-matching phases are real
and behave as ties: the orbit of 27 realizes one six steps after its entry into
the -5 cycle's shadow, two steps after its phase-match arrival at -10 (value 94
against the germ -10 while the phase stands at -14: lead 2 equals the local
height v_2(-14 + 10) = 2, a tie, arrival depth 3 = H + 1 where the ledger alone
would say 2), and the channel resets depth without bound (the orbit of 15099
enters at depth 8 and eleven steps later arrives at -10 at depth 13 from ledger
2). This is why B in (v) ranges over the non-matching phases of ALL ordered
germ pairs, same-germ included, and why same-cycle runs are not
ledger-monotone.

**Scope.** Every part is map-generic bookkeeping -- parity-branch
tracking plus ultrametric arithmetic -- valid verbatim for 5x+1
(verified in the evidence on the germs -1 of the word 100 and -1/3 of
the word 10 under 5n+1). The page therefore contributes STRUCTURE,
never impossibility: 5x+1 satisfies all of it and is believed to have
divergent orbits, so any argument closing L65(iii) on top of this
page must consume 6-specific inputs (the overshoot room named in
L65's statement; the wedge price of
[[theory/wall/foundations/L110_deep_arrival_dictionary/_index|L110]] is its
exchange-rate form).
Tie handoffs and cold re-entries are not claimed rare or impossible
-- the 27-orbit realizes both tie flavors, and cold re-entry is
unconstrained here except by its exhaustion cost. Cycles are
untouched.

**Area frame.** [[theory/wall/_index|The wall chapter frames this claim as
deep-arrival substrate, structure and never impossibility: its
map-generic trichotomy (phase-match, tie, exhaustion) narrows the
deep-arrival lane's open gap to two channels, and — per the
chapter's falsifier discipline — 5x+1 satisfies every clause here,
so a crossing built on this page must consume the named 6-specific
inputs]].

**Standing.** Proved (see
[[theory/wall/foundations/L94_entry_chaining_rigidity/_proof|_proof]]). Machine
evidence green in quick and full modes: the chaining/horizon protocol at the
germs -1 and -5, the decomposition at germ pairs over all horizon
steps, the zero-hit sweep for the forbidden region with its armed
5x+1-style control, the same-cycle phase-match realization, the
height table over the realizable expanding cycles of period <= 9, the
27-orbit anchor (the real tie handoff at value 107 into the -5
episode, and the same-cycle witnesses above), the corrected
trichotomy classifier over test orbits, and the 5x+1 leg. Recorded by
its author; the tier records scrutiny within this tree only.

## Roadmap

- [x] Proved: the sharp follow horizon, the two-germ ultrametric
  decomposition with the +1 tie bound, the height obstruction, the
  same-cycle clause, and the run decomposition -- deep in-horizon
  non-tie handoff is dead by exact arithmetic; recorded by the
  author (tier 0).
- [x] Machine evidence green in quick and full modes, including the
  27-orbit anchor with both same-cycle tie witnesses and the 5x+1
  map-genericity control.
- [ ]
  [[research/wall/foundations/entry_chaining_rigidity_l94/doors/tie_chains_cold_reentries/_index|tie_chains_cold_reentries]]
  -- the realization direction deliberately left open: the two surviving
  channels to which the run decomposition reduces L65's entry-tracking gap.

**Next:**

1. Work the door's two channels -- kill infinite tie chains or price
   cold re-entries beyond their exhaustion cost -- under the
   constraint stack on L65's entry_tracking door (5x+1 satisfies
   everything on this page, so any closing argument must consume
   6-specific inputs).
2. Independent fresh-context verification of (i)-(v), to lift the
   trichotomy off author grade.

## Research

Approaches and exploratory work concerning L94 are collected in
[[research/wall/foundations/entry_chaining_rigidity_l94/_index|its research collection]].
