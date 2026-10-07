---
name: theory/wall/wallb/d1/L266_every_horizon_demand
desc: |
  L266 (the every-horizon demand, F2 round-1): MF1 — the advance to
  the next pd checkpoint is paid in manufactured depth at rate 2/3;
  THEOREM MF2 — from a single min-Phi anchor of a divergent tail,
  the settled-window demand 15 V + 24 K_up E > 24 (1 - alpha K_up) m
  holds at EVERY horizon m, forcing an event (deep arrival or
  over-dense factor) of linear size; RL3a is its cap
  face; the settlement is self-priced; the dip ledger Delta(a) is
  named as the frequency residual. Proved; map: T, q = 3 only.
tags: []
sources: []
id: L266
statement: |
  q = 3 throughout; no general-q claim. T, v, D3, pd, Phi, the
  parity word, and the min-Phi anchor exactly as at
  [[theory/wall/wallb/d1/L265_run_ledger/_index|L265]] (one evaluator
  stack; the shared tools package fixes the definitions);
  K_up = 485/306 + 3/256 = 62539/39168 and the demand wall
  1/K_up = 39168/62539 are L265's certified constants. Every
  committed sign decision is an integer power comparison; all
  decimals are display-only.
  LEMMA MF1 (pd-advance; packaging of RL-defer + OL0, no new proof
  burden): on any T-orbit, for any index s, the first pd time
  p(s) >= s exists and carries 3 v(x_{p(s)}) >= 2 (p(s) - s) — the
  advance to the next pd checkpoint is paid in manufactured depth
  at exchange rate 2/3, and by RL1 a 1-run of length
  >= (2/3)(p(s) - s) starts at p(s).
  THEOREM MF2 (every-horizon demand, single anchor): let (x_k) be a
  divergent T-orbit, s0 past its last point < 41, s* the min-Phi pd
  time >= s0 (the M3 anchor; exists unconditionally). For horizon
  m >= 1 let k'(m) := the first pd time > s* + m (the SETTLEMENT
  point; exists by pd-recurrence), V(m) := max germ(-1) depth over
  pd times in (s*, k'(m)], and, for rational alpha < 39168/62539,
  E_alpha(m) := max over factors of the parity word on [s*, k'(m))
  of (ones-count - alpha * length). Then for EVERY m >= 1:
  15 V(m) + 24 K_up E_alpha(m) > 24 (1 - alpha K_up) m.
  COROLLARIES (exact): (i) LINEAR EVENT-SIZE FLOOR:
  max(V(m), E_alpha(m)) >= c(alpha) m with
  c(alpha) = 24 (1 - alpha K_up)/(15 + 24 K_up) > 0; exact values
  c(53/100) = 602233/8701900 (~0.069) and
  c(62/100) = 19691/4350950 (~0.0045) — every settled window from
  the anchor contains a single event, a manufactured arrival (deep
  pd point = 1-run of that length, RL1) or an over-dense factor, of
  size linear in the horizon. (ii) CAP SPECIALIZATION = RL3a
  EXACTLY: V <= CAP = D/(1 - alpha) and E <= D turn the settlement
  bound into n' <= (15 CAP + 24 K_up D)/(24 (1 - alpha K_up))
  = N*(alpha, D), Fraction-identical to L265's formula — RL3a is
  MF2's cap face, and MF2 is RL3a's uniformization (one anchor, all
  horizons, growing demand, not one (alpha, D) at a time).
  (iii) SETTLEMENT SELF-PRICING (MF1 at s = s* + m + 1):
  k'(m) - (s* + m) <= (3/2) V(m) + 1 — the settlement lag is
  bounded in the demanded currency itself. (iv) SHAPE CONTROL (the
  settlement is load-bearing): at UNSETTLED horizons the inequality
  is false in general — the L265 witness x_0 = 2^100 (3 2^300 - 1)
  realizes 0^100 pd-free, so at m = 99 the unsettled window has
  V = 0 (empty pd set) and E < 0 (all-zero factors have excess
  -alpha * length), putting the naive left side <= 0 below the
  demand, while the settlement pays depth exactly 300 at k = 100;
  above the wall the demand coefficient goes negative
  (direction control at alpha = 663/1000).
  WORD-SIDE DEMAND-CROSSING EXHIBIT (orbit-free): the
  (5/8, 1)-capped class admits the ceiling 15 CAP + 24 K_up
  (CAP = 8/3); the demand line crosses it strictly between m = 1575
  and m = 1576 — the bracket of N*(5/8, 1) = 1022552/649 (~1575.6)
  — and the real slope-5/8 mechanical word keeps its factor excess
  at exactly 7/8 < 1 out to length 1876: the kill's arithmetic
  bites on real word data at the exact predicted horizon.
  THE DIP LEDGER (the named residual — DEFINED, not claimed): for a
  restart at pd time a, the demand from a carries the additive
  penalty Delta(a) := log2 Phi(x_a) - log2 min{Phi(x_k) : pd
  k >= a} >= 0 (the orbit's forward Phi-dip at a); restarts are
  free exactly at forward-running Phi minima. On a divergent orbit
  Phi -> infinity along pd times, so dips are transient — and a
  manufacture-frequency floor is exactly a bound on the orbit's dip
  profile. In vivo, on convergent windows the argmin-Phi anchor
  sits at or near the window end, so settled horizons are
  structurally few and the demand slack: long-horizon demand
  pressure is a divergent-tail signature.
  MF3 (alternation-ledger instrument; committed lemmas in vivo +
  fenced data): on the battery's consecutive-pd hop table (funded
  := exact-integer Phi response >= 0), OL1 (3 dv <= 2 N) holds on
  every hop and OL7 horn membership (tail-loud step or ladder mode
  O <= 1, dv >= +1) on every funded hop, points >= 41; PD-SHADOW
  REPLICATION: an independent word -> CRT -> orbit stack finds ZERO
  funded in-word pd hops on the t_0 = 4 escalating cascade — 115
  hops, every one pays, the same count as the constructing lane's
  own stack. The pay-quantum line (min relative pay ~0.41 over
  short paying hops; funded fraction 49/454 battery-wide) is DATA,
  fenced to convergent prefixes.
  CASCADE REPLAY (independent leg): recipe t_{i+1} =
  ceil((5 t_i + 2)/3) from t_0 = 4 gives stages
  [4, 8, 14, 24, 41, 69, 116] and a 283-letter word; the bit-by-bit
  CRT lift realizes it with member bit length 282 (class rep
  < 2^283), and the stage entries arrive at the engineered depths
  exactly (v = t_i at all 7 entries).
  WHAT IS NOT CLAIMED: (1) NO manufacture-frequency / event-density
  floor — the dip ledger is the named residual; MF2 gives event
  SIZE growth from one anchor, never event COUNT per step; (2) no
  unrealizability claim — this row is necessary-condition demands
  on divergent words; (3) the in-vivo battery is convergent
  prefixes plus engineered members (no divergent orbit is known to
  sample); the divergence hypotheses are exercised via the settled
  horizons that exist, the word-side crossing exhibit, and the
  shape controls; (4) the pay-quantum line and funded fraction are
  data, fenced. Every quantitative leg above is machine-checked in
  exact integer arithmetic by this claim's evidence [map: T, q = 3]
status: proved
tier: 0
depends_on: [L29, L241, L265, L304]
created: 2026-07-24T01:40:00Z
updated: 2026-10-07T22:44:27Z
---

# theory/wall/wallb/d1/L266_every_horizon_demand

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L266_every_horizon_demand/_proof|_proof]]: Proof of L266: MF1 from the D3 recursion along pd-free stretches;
MF2 by anchor minimality at pd points, the bare-x clock telescope
priced at >= 41, and the prefix-as-factor bound; the four
corollaries (linear floor, RL3a cap face, self-pricing with the
load-bearing +1, shape control); the crossing exhibit; the dip
ledger defined as the frequency residual.

[[theory/wall/wallb/d1/L266_every_horizon_demand/evidence/_index|evidence/]]: Machine evidence for L266: certificate and rate-constant replays,
MF1's exact fd-ledger equality, the MF2 demand at every settled
battery horizon, the G4 shape control, the self-pricing bound with
its -1-stress failure witness, the crossing exhibit's exact
bracket, the cascade replay by own CRT lift with the 115/0
pd-shadow, and the OL1/OL7 instrument legs. Exact arithmetic;
quick ~0.6 s, full ~0.7 s; exit 0 = green.

***

**Significance.** L265 closes the F1 face and names its priced
survivor: run-unbounded words, which must manufacture deep arrivals
beyond every cap. This claim is F2 round-1 — the first structure
theorem on that survivor. Where RL3a kills each (alpha, D) cap on the
tail separately (violations cofinal, one cap at a time), MF2 reads
the same anchored demand as one statement from one anchor holding at
every horizon, with the demanded event's size growing linearly at the
explicit rate c(alpha). The corollaries pin the theorem to its
neighbors exactly: the cap specialization reproduces N*(alpha, D)
Fraction-for-Fraction, so nothing was lost in uniformizing; the
settlement self-pricing bounds the demand's own window in the
demanded currency (depth), so the statement never leans on an
unpriced quantifier; and the shape control shows the settlement point
is load-bearing — the same fd-deferral escape RL-defer prices. The
honest boundary of the round is stated as an object, not an
aspiration: what MF2 does not give is a frequency floor, and the gap
between event size and event count is exactly the orbit's forward
Phi-dip profile — the dip ledger Delta(a), defined here, worked as
terrain by [[theory/wall/wallb/d1/L291_dip_ledger/_index|L291]] and
[[theory/wall/wallb/d1/L292_three_roads/_index|L292]].

**Conventions.** T is the 2-branch map, q = 3 committed domain (the
shared tools package fixes the definitions); step counts are T-steps.
Divergence means unbounded (the equivalence is consumed in T-orbit
form; L29(i) proves it for the charter map C, and a T-orbit is its
C-orbit with the even C-step after each odd step skipped, so the two
are bounded or eventually periodic together). The anchor machinery —
D3's attained max with certified stopping, the pd predicate, min-Phi
anchors on every tail (M3), and the anchored inequality AF(i) whose
unfolding drives MF2's proof — is the terrain of L304, consumed as
stated; pd-recurrence (OL0) and the
per-step ledger (W2) are
[[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]]'s; the hop-table
lemmas OL1/OL7 are the same lane's committed alternation dichotomy;
the base objects at the proof layer — D3's attained max, the pd
predicate, and the potential Phi(x) = x^24 2^{5 D3(x)} — are consumed
as defined objects from the amortization interface shell, which has
no claim of its own: its content is a pointer to a proof artifact,
not a stated proposition; a kernel warrant for these objects, when
one lands, flows through the corpus audit manifest. From
[[theory/wall/wallb/d1/L265_run_ledger/_index|L265]] this claim consumes
RL1, RL-defer, the N1-N3 certificates with K_up and the wall, and
RL3a as the cap face. Phi-comparisons are exact integer comparisons
of x^24 2^{5 D3(x)}.

**Scope.** q = 3, integral T-orbits, tail statements from the tail's
own anchor at odd points >= 41 (the pricing constant c41 enters
exactly as at L265, where the floor is machine-confirmed
load-bearing). The one-sided factor-excess convention matches L265's
one-sided cap: under-dense factors are unconstrained. The escalating
cascade and its funded-hop shadow are the d1l5 lane's construction
rows consumed as DATA — the recipe and the zero-funded count are
independently replicated here by this claim's own lift, not assumed;
the d1l5 alternation/exclusion finding (escalation keeps arrivals
fd-or-tied while funded hops end pd) is cited as that lane's datum.
This row stakes no claim on the coast/value side of manufacture (the
coast horn is L293 terrain).

**Area frame.** [[theory/wall/_index|The wall chapter's honest-boundary
discipline in force: what the demand theorem does not yield is stated as
an object rather than an aspiration — the dip ledger Delta(a), the exact
residual between the event size the wall forces and the event frequency
it cannot yet count]].

**Standing.** Proved (see [_proof.md](_proof.md)) and author-recorded
at tier 0; every certificate, exact rational, witness, and chain step
in the statement is exercised by this claim folder's evidence in exact
integer arithmetic. The self-pricing "+1" is load-bearing: the
-1-stressed bound already fails at the orbit of 8 (a = 0, m = 1:
lag 2 > 3/2 - 1, and the bound with the +1 dropped, 3/2, fails too),
while the true bound (3/2) V + 1 = 5/2 holds there and at every
settled battery horizon. An independent paper re-derivation of the
proof chain, made because the lane's later rows cite MF1/MF2
load-bearing (the dip ledger's DL2(ii) consumes MF1 directly), is
described as having found no gap; no report, grade or verification
record of it is retained in this repository, so it warrants no tier.
On 2026-10-07 the `depends_on` field, which carried only the L265
edge, was completed with L304 (the M3 anchor and AF(i)), L241 (OL0,
W2) and L29(i), which the proof consumes as the conventions above
record; the amortization interface shell, also consumed, has no
claim of its own. On 2026-10-07 the proof's Step 2 telescope was
corrected from O L3 - (n' - O) + err to O L3 - n' + err (odd steps
give L3 - 1 + err, even steps -1); the next display already used
the corrected form, so the chain is unchanged. The machine leg is
self-contained in this folder. The open face is a door: the dip
ledger itself (frequency via anchor-density control), the named
residual this round defines and does not claim. On 2026-10-07 the
statement's WHAT IS NOT CLAIMED (3) was corrected from "no divergent
orbit exists to sample" to "no divergent orbit is known to sample":
whether a divergent T-orbit exists is open.

## Roadmap

- [x] Proved as stated: MF1, the every-horizon demand MF2 with all
  four corollaries (linear event-size floor, exact RL3a cap face,
  self-priced settlement, shape control), the crossing exhibit, and
  the cascade replay, every leg machine-checked in exact integer
  arithmetic (quick ~0.6 s, full ~0.7 s, exit 0).
- [x] Tier 0, author-recorded: the independent paper re-derivation
  described in Standing left no retained record, and the self-pricing
  +1 is machine-confirmed load-bearing.
- [ ] Tier 1: needs a record filed under `evidence/verify/` — an
  independent fresh-context reviewer's report and a grade by a grader
  distinct from author and reviewer.
- [x] The dip ledger Delta(a) is defined as the exact gap between
  event size and event count — the named residual, claimed nowhere.
- [ ] The frequency residual —
  [[research/wall/wallb/d1/every_horizon_demand_l266/doors/dip_ledger/_index|dip_ledger]]:
  bound the forward Phi-dip profile and the event-size floor upgrades to an
  event-frequency floor.

**Next:**
1. Work the dip door through its named successors: the
   dip-penalized demand, bounded-dip recurrence, and mass-or-depth
   split are L291's terrain; the three-roads confrontation with the
   construction tower is L292's — push where those rows say the
   dichotomy is open on both sides.
2. Exploit the free-restart fact (restarts cost nothing exactly at
   forward-running Phi minima) to seek anchor-density control on
   divergent tails, where every dip is transient.

## Research

Approaches and exploratory work concerning L266 are collected in
[[research/wall/wallb/d1/every_horizon_demand_l266/_index|its research collection]].
