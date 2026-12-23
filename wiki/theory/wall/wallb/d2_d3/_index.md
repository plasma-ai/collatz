---
name: theory/wall/wallb/d2_d3
desc: |
  The door-2 and door-3 strata of the wallb build: the
  goodwill-weight instrument family (evaluator cross-check, the
  c < 1 four-family Farkas kill, entry-blindness, the coupled
  per-K duty sweep, the depth-budget law, the beyond-horizon
  parking) and the door-3 threshold-table program, with both
  doors' obituary surface.
tags: []
sources: []
created: 2026-07-24T02:20:00Z
updated: 2026-12-23T01:03:31Z
---

# theory/wall/wallb/d2_d3

[[theory/wall/wallb/_index|..]]

[[theory/wall/wallb/d2_d3/L14374_delayed_rank_descent/_index|L14374_delayed_rank_descent/]]: Every rank that eventually respects large size ratios within each
residue and valuation class has many starts with no lower rank
through a deadline beyond the binary length. The counting exponent
is sharp as a guarantee over all such ranks.
This rules out the one-hop score of L247 without deciding its
chain supply hypothesis.

[[theory/wall/wallb/d2_d3/L195_instrument_crosscheck/_index|L195_instrument_crosscheck/]]: L195 (door-2 instrument): fresh exact evaluator (exact window increments,
s1/s2/s2a schedules, symbolic a + b log2(3) arithmetic) matches the
canonical L167 evaluator (imported at run time, not copied) exactly on (o,
D, h0, h1) across 371 seeded-random windows plus 192 kill-family comparisons
(156 distinct windows), asserting 2^k x_k = 3^o x_0 + cp on each random
window. Membership reproduced via MT19937 binary-float comparison. Proved;
map: T, q = 3.

[[theory/wall/wallb/d2_d3/L196_four_family_farkas/_index|L196_four_family_farkas/]]: L196 (door-2 bar-FAIL, s1 with c < 1): for every rational c in
(0, 1) there is NO growing-window certificate (R, delta > 0, n0)
for k(x) = floor(c log2 x) in the MARF class over (m, U_PRIMARY).
Four families (anchor, jump-x1, descent, jump-x) force four exact
rows; a Farkas combination symbolic in c cancels B1 and B0 and
yields alpha <= 0 and alpha > 0 — contradiction, uniform in n0.
Proved; map: T, q = 3.

[[theory/wall/wallb/d2_d3/L197_entry_blindness/_index|L197_entry_blindness/]]: L197 (door-2 bar-FAIL, s2/s2a): the self-referential schedules die
of entry-blindness. s2 (k(x) = c nu2(x+1)) is degenerate — every
even x gets window 0 and Delta R = 0 > -delta. The repair s2a
(k(x) = a + c nu2(x+1)) fails at all nine mechanized (a, c) cells:
every jump family enters at potential 0, so the window is FIXED = a
exactly where growth had to pay, and the fixed-window kill fires at
every scale. Proved; map: T, q = 3.

[[theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/_index|L198_coupled_perk_sweep/]]: L198 (the per-K duty row, coupled reading): the anchor family's
coupled sequence (t, K = k(x_0)) evaluated against each traversed
K's kill cone, K <= 24 exact and symbolic beyond. c = 1/2: every K
traversed twice, deep, realizing the fixed-K climb base exactly —
FAIL. c = 1: every K traversed once at the shallow edge t = K+1,
response = C1 base + LTE reads — survival satisfiable inside the
forced alpha = 0 cone. c = 2: overshoot, no coupled instantiation
exists. Proved; map: T, q = 3.

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199_depth_budget_law/]]: L199 (depth-budget law):
for every k, d >= 0, x mod 2^(k+d) |-> (k-window parity word,
T^k(x) mod 2^d) is a bijection, so every class mod 2^(k+d) meets
every block iff k + d <= n - 1. At the c = 1 horizon no class of
modulus <= 2^(n-1) forces endpoint depth >= 1, while single classes
past the boundary force depth growing with the scale; horizon
deep-enders of every depth exist. Whether L167's P7 fails at c = 1
is open. Map: T, q = 3.

[[theory/wall/wallb/d2_d3/L200_beyond_horizon/_index|L200_beyond_horizon/]]: L200 (beyond-horizon c > 1, parked): at c = 2 the window
k0 = floor(2 log2 x) exceeds every guaranteed-population residue
class's pinnable bit budget. Such classes cannot force their own
scheduled word or response; sporadic singleton classes and
symbolic responses along sporadic families are not excluded.
Schedules with k(x) - log2 x -> +infinity inherit only the
excess-step budget law. Proved; map: T, q = 3.

[[theory/wall/wallb/d2_d3/L201_threshold_table/_index|L201_threshold_table/]]: L201 (door-3 anchor-family threshold table): every
polynomial-in-log rate delta(x) = c/t(x)^p still contradicts MARF
schedule-validity on the anchor (CLIMB) family alone, for every MARF
on the kill-cone side E_C >= 0; the exact
survival boundary of the anchor face is the correction scale
Theta(1/x) — a necessary ceiling with an achievable witness, not a
sufficient class. Map: T, q = 3.

[[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_index|L202_schedule_uniform_kill/]]: L202 (D3-UK, the schedule-uniform kill): for every MARF template
(K, m, U) with K >= 2 and U containing {x, x+1}, every n0, and
EVERY pointwise-positive schedule delta — an arbitrary function,
no rate, shape, or vanishing assumption — no MARF is
delta(.)-valid above n0. The vanishing-schedule door's headline
theorem and the program's reusable negative instrument: the
delta = 1 normalization was never load-bearing; the -1 slack
reappears as single-member margins delta(x*). Map: T, q = 3.

[[theory/wall/wallb/d2_d3/L203_s3_confrontation/_index|L203_s3_confrontation/]]: L203 (the s3 confrontation): potential-indexed schedules
delta(x) = delta_r(R(x)) never open the fixed-template MARF
class. Positive delta_r subsumes into L202 a fortiori; the
level-degenerate variant collapses by dichotomy — either an
explicit family window violates, or (alpha, B0, B1) = (0, 0, 0)
exactly, where the base-family value test, the pure-gamma cycle
kill, or a routing to the region door finishes. Lemma V (the
family start-value formulas) is proved here. Map: T, q = 3.

[[theory/wall/wallb/d2_d3/L246_chain_ledger/_index|L246_chain_ledger/]]: REFUTED AS STATED — the frozen law imports tier-0 rows L301 and
L247. L246 (the chain ledger law): horizon windows compose, so
delta-validity telescopes along hop chains; with alpha = 0
(forced, L301) the length-r drop is bounded by boundary 2-adic
reads plus osc(gamma) — on both-ends == 2 mod 4 chains by
osc(gamma) alone, beta-free. Corollary: valid candidates funnel
n0-high orbits linearly deep into the 2-adic roots of their
negative forms. Map: T, q = 3.

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247_shallow_chain_kill/]]: GATE B RESOLVED — the whole displayed row survived fresh-context
attack and the obsolete stale marker is removed at tier 0. L247 gives
a conditional kill of the horizon class s1 at c = 1: alpha != 0 dies by
L558's qualified slope rows (JUMP_X1 on t == 3 mod 4), while alpha = 0
dies if the F-a chain-supply hypothesis holds. The seven finite
exhibits are unconditional at their L559 validity-point thresholds,
all below 2^85; F-a itself remains open. Map: T, q = 3.

[[theory/wall/wallb/d2_d3/L248_growth_amortization/_index|L248_growth_amortization/]]: GATE B RESOLVED — after L247 was verified first in the same batch, the
whole displayed row survived fresh-context attack and the obsolete
stale marker is removed at tier 0. L248 (growth-tied amortization): weak
cones force alpha = 0 at c = 1 and alpha = B0 = B1 = 0 at c < 1; chain
composition kills reading A unconditionally at c < 1 and conditionally
on H_Fa at c = 1, and reading B dies by slope arithmetic. Open band:
reading-A'' correction corridor. Map: T, q = 3.

[[theory/wall/wallb/d2_d3/L301_horizon_non_closure/_index|L301_horizon_non_closure/]]: REFUTED AS STATED — the frozen part-(iii) proof and consequence
consume rows L199, L198, and L247, all tier 0 at verdict
filing. L301 (the horizon
non-closure): at the horizon schedule k(x) = floor(log2 x) the
four class-realizable recession families force alpha = 0, and
the necessary-conditions cone is NONEMPTY — the fixed-template
kill's LP closure cannot be reproduced through class families at
c = 1. Not a validity statement: the class is conditionally
dead on H_Fa (L247). Map: T, q = 3.

[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index|L558_horizon_non_closure_repair/]]: L558 (successor to refuted L301): exact horizon-family responses with
JUMP_X1 classified on maximal parameter classes; the pure-alpha row is
asserted only on one fixed class (t == 3 mod 4). The necessary cone is
nonempty, so class-family closure does not transport to the horizon. Parts
(i)-(ii) are self-contained; part (iii) uses tier-0 L198 and L199 (whose
class-unrealizability stays open there), so no tier lift is filed. Map: T, q
= 3.

[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_index|L559_chain_ledger_repair/]]: L559 (quantifier-honest successor to L246): horizon-window
validity telescopes along composable shortcut-map hop chains.
Under the explicit hypothesis alpha = 0, the drop is bounded by
endpoint 2-adic reads and osc(gamma), and both-ends-shallow
chains leave only the oriented gamma budget. The seven committed
finite exhibits are priced at their exact validity-point
thresholds; they make no all-threshold or unbounded-chain claim.
Map: T, q = 3.

[[theory/wall/wallb/d2_d3/L643_margin_gate_theorem/_index|L643_margin_gate_theorem/]]: L643 (the margin-event gate theorem, G1-G4): exact deviation
identity below any margin event; below the margin's own 2-adic
gate the chain's descent word and deviation ARE the margin's
signed Syracuse orbit, every pre-gate row's steering decided by m
alone; every negative-margin event fires strictly post-gate,
within d steps (k*+1 <= j <= k*+1+d); an in-window l=1 event with
m <= -5 is confined to a <= 3-step layer at Q in [t, t+2].
Candidate proof, tier 0. Map: T, q = 3.

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_index|L644_drift_carry_identity_and_p1/]]: L644 (drift/carry defect identity and P+ arm): exact identity eta_j =
zeta_j - zeta'_j 2^(-e_j) gives eta_j < zeta_j on every agreed itinerary (I); every
positive-margin event spends the companion's 2l-bit lead first (P1), forcing
S_j >= 2l (C1); H2-conditional epoch corridor for in-window l = 1 events
(K); plus addenda for offset = log-ratio of 3^(j+1)/h (L), valuation-1 run
rigidity (V), and valuation budget (B). Candidate proof, tier 0. Map: T, q =
3.

[[theory/wall/wallb/d2_d3/L645_drift_threshold/_index|L645_drift_threshold/]]: L645 (the drift-threshold lemma, repaired T0-T6 + the event-pair
law T7-T9): the all-epoch transition law (GT) with explicit
drop-mismatch term (old T1 its equal-drop specialization); the
margin identity; the exact event criterion; the honest two-arm
threshold; the agreed-prefix envelope; gap-0 words event-free; the
carrier pair PSI/CHI, alternation, persistence, event cost, and the
corrected head-free recurrence. The margin_events door's Case A/B
split. Candidate proof, tier 0. Map: T, q = 3.

[[theory/wall/wallb/d2_d3/L646_spine_window_family/_index|L646_spine_window_family/]]: L646 (the event spine, the window law, and the in-window family):
the states between head and margin event are one deterministic
forward Syracuse chain per event state (t, m); an event is inside
the level-l compared window iff j + S_j <= beta_j + 2l - 2; no
m = -1 event is ever l=1-in-window; the in-window m = -1 events
at l = 2 are exactly the family (3^(t+3)+5)/16, t = 0 mod 4, at
every scale, with the firing lemma closed. Candidate proof,
tier 0. Map: T, q = 3.

***

The door-2 and door-3 claim rows of the wallb build file here.
This body carries the lane's organizing surface — the two doors'
obituary summaries: door-level verdict tables, the post-mortems,
and the fences any replacement instrument must read. Row-local
kills, constructions, and fence details live on the rows; this
page maps them. Map convention throughout the lane: shortcut map
T (T(n) = (3n+1)/2 for n odd, n/2 for n even), q = 3, with no
general-q claim; MARF, schedule, and validity notions are fixed
on each row's page.

## Door 2 — growing windows: closed

The door asked whether a window length k(x) growing with the
start can defeat the fixed-template kill (L167). Every registered
shape carries a kill, a conditional kill (c = 1, on H_Fa) or a
vacuity verdict, so the door is closed by exhaustion of its
registered class, at c = 1 conditionally on H_Fa; its product is
not a
candidate but a wall datum — a new kill mechanism (the chain
ledger) and the exact statement of what any replacement must
read.

| shape | schedule | verdict | rows |
|---|---|---|---|
| s1, c in (0, 1) | k(x) = floor(c log2 x) | bar-FAIL: four-family Farkas closure in direction form | [[theory/wall/wallb/d2_d3/L196_four_family_farkas/_index\|L196]] |
| s1, c = 1 (the horizon) | k(x) = floor(log2 x) | CONDITIONALLY DEAD (on H_Fa): chain-ledger kill — alpha != 0 dies by L558's qualified slope rows, alpha = 0 dies if the F-a chain-supply hypothesis holds (F-a open), and the committed r <= 16 exhibits price unconditional budgets at their recorded thresholds; the scoped bar-PASS stands as a non-closure statement about the fixed-template kill's cone (L558) | [[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_index\|L247]] with successors [[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index\|L558]] and [[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_index\|L559]]; refuted [[theory/wall/wallb/d2_d3/L301_horizon_non_closure/_index\|L301]] and [[theory/wall/wallb/d2_d3/L246_chain_ledger/_index\|L246]] as history |
| s1, c = 2 (and any k(x) - log2 x -> +infinity) | k(x) = floor(2 log2 x) | BEYOND-HORIZON, parked as vacuous, not killed: the window word exceeds every pinnable budget | [[theory/wall/wallb/d2_d3/L200_beyond_horizon/_index\|L200]], via [[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index\|L199]] |
| s2 | k(x) = c nu2(x+1) | bar-FAIL, degenerate: window 0 on every even start | [[theory/wall/wallb/d2_d3/L197_entry_blindness/_index\|L197]] |
| s2a | k(x) = a + c nu2(x+1) | bar-FAIL: entry-blindness — every jump family enters at potential 0, the window is fixed there, and the fixed-window kill fires at every scale | [[theory/wall/wallb/d2_d3/L197_entry_blindness/_index\|L197]] |
| s3 | potential drop averaged over growing windows, with correction | bar-FAIL: readings A and B dead, reading A at c = 1 conditionally on H_Fa (slope survival + chain composition at c = 1; fence-free power-of-2 chains at c < 1; the per-window average by slope arithmetic alone); the correction corridor fenced loud | [[theory/wall/wallb/d2_d3/L248_growth_amortization/_index\|L248]] |

Supporting structure rows:
[[theory/wall/wallb/d2_d3/L195_instrument_crosscheck/_index|L195]] (the
exact evaluator, the lane's mechanical gate) and
[[theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/_index|L198]] (the
coupled per-K duty sweep).

**Post-mortem — three mechanisms.** Growth below the natural
scale (c < 1) never escapes: the depth budget leaves pinnable
bits beyond the window, the jump families stay class-realizable,
and the fixed-template Farkas closure reasserts in direction form
(L196); the wall hit is the fixed-template kill's own cone,
degraded but sufficient. Growth at the natural scale (c = 1)
escapes the fixed-template kill and is exposed to the chain kill
at the same moment, dead conditionally on H_Fa: the
climb gain k(log2 3 - 1) is paid only by zeroing the Archimedean
atom (alpha = 0 forced on L558's fixed JUMP_X1 class — whether the
fixed-template cone can close through class families there is open,
since L199's depth-budget law zeroes the budget of every-class
families only), and alpha = 0 leaves a pure
2-adic/congruence functional that composed windows telescope to
death — hop chains with both ends congruent to 2 mod 4 force
r\*delta <= osc(gamma) (L559); H_Fa would supply such chains at
every length, and the committed r <= 16 exhibits are
unconditional (L247); the escape and the exposure are the same
event, and the wall hit is the chain ledger, new, this door's
contribution. Growth past the natural scale (c > 1) is not a
candidate but a vacuity (L200). Two boundary mechanisms complete
the sweep: self-referential windows never grow where growth must
pay (entry-blindness, L197 — the fixed-window jump kill fires
verbatim), and amortization across growing windows buys nothing
(L248: constants and vanishing errors drop out of every slope
forcing, the weak cones still force alpha = 0 at c = 1 and the
triple zero at c < 1, and chain composition kills c < 1
outright and c = 1 conditionally on H_Fa).

**Wall contribution.** Growth pays the climb gain only by pricing
the Archimedean atom out of the class, and what remains cannot
pay for composed windows. The chain ledger is the arithmetic form
of that trade: per-window validity telescopes over hop chains,
and with alpha = 0 the total budget is boundary 2-adic reads plus
osc(gamma) — bounded while the chain length grows. The
depth-budget law (L199) locates the killing chains strictly
beyond every start's pinnable range, which is exactly why no
residue-class family argument (the fixed-template kill's jump
rows included) sees them, and why the mechanism is new rather
than a corollary. The door does not route around the wall; it
opens into it.

**What any replacement must read.** An atom unbounded on
both-ends-shallow chains: data not determined by any fixed
residue class and not Archimedean in log2 — beyond-budget orbit
data, i.e. value-reading, the wall program's hunted object.
Quantitatively (L248's corridor fence): an amortized escape must
carry a correction budget growing at least like the realized
chain length along the shallow-chain families, and no committed
chain theorem closes the band of x-dependent corrections between
omega(log log x) and o(log x).

**Obituary fences, loud.** The all-(n0, r) chain supply at c = 1
is the hypothesis H_Fa, not a theorem: the backward construction
proves its step algebra and landing lemma, and the landing-margin
obligation F-a stays open — every committed instance
unconditional and forward-verified, margin events never observed
(L247's margin-events door); the c < 1 power-of-2 chains carry no
such fence. The constructive twin — both-ends-shallow chains of
length omega(log bitlen) — is open (L248's corridor door; the
sporadic deep-ender front on refuted L301's door is its kill-side
twin). Kills are stated at U = U_PRIMARY, with the finite-U
extension an unclaimed remark on L247. The c = 2 line is parked
as a vacuity, not killed.

## Door 3 — vanishing and shaped schedules: closed

Verdict in one sentence: weakening the decrease requirement of
the fixed-(K, m, U) MARF class — by any vanishing rate, any
pointwise-positive shape, or any potential-indexed schedule —
never reopens the class, because the kill's contradiction was
never carried by the requirement's size: it is carried by two
exact families and two schedule-blind directions, and even the
zero-slack non-strict system pins the format to the degenerate
point (alpha, B0, B1) = (0, 0, 0). The door's named escape
coordinate — that a non-constant schedule cannot be normalized to
delta = 1 — was never load-bearing.

The door-level map, row by row:

- The four-step bar map (DESC exactness converts positivity into
  a strict single-member margin; the jump directions are
  schedule-blind; the cancellation identity transfers the margin
  to the climb face; far anchor members violate) is the proof of
  [[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_index|L202]],
  the schedule-uniform kill — the door's headline theorem and the
  program's reusable negative instrument: any future format whose
  weakening lives on the requirement side of a fixed-atom linear
  class dies by the same map; cite the theorem, not a rebuild.
- The quantitative threshold is
  [[theory/wall/wallb/d2_d3/L201_threshold_table/_index|L201]]: every
  polynomial-in-log rate c/t(x)^p contradicts on the anchor
  family alone with shallow committed witnesses, and the exact
  anchor-face survival boundary is the correction scale
  Theta(1/x) — a necessary ceiling with an achievable witness,
  not a sufficient class. The forcing scissors close with no gap
  — p <= 1 forces yet dies by the same cone; anchor-surviving
  Theta(1/x) forces nothing — and the residual sliver is priced
  and walled on L201's door.
- The s3 confrontation is
  [[theory/wall/wallb/d2_d3/L203_s3_confrontation/_index|L203]]:
  potential-indexed shapes positive on the potential's range
  subsume into L202 a fortiori; the level-degenerate variant
  collapses by dichotomy to the degenerate point, where the
  base-family value test, the pure-gamma congruence-cycle kill,
  or a routing to the region door finishes; Lemma V's start-value
  formulas are proved there as the region door's interface.

**What survives the door:** the schedule-uniform kill as an
instrument (L202); Lemma V as the region-door interface (L203);
the two-sided threshold scale (L201); and the routing fences
(L203's doors) — region-restricted and requirement-OFF semantics
are the region door's objects, routed with arithmetic, unclaimed.

## Standing

Both door programs ran under a corridor-bar pre-gate armed as a
second admission gate; its input constants never arrived, and the
gate never ran on any row of either door. Because that gate was
necessary-only — able to kill, never to admit — its dormancy
cannot have hidden a pass: every verdict on this page is a kill,
a conditional kill or a vacuity on the admission bar itself.
Recorded here, and on the two doors' terminal kills (L247, L202),
so the lane's verification surface is priced honestly.

A fence-bounded "not found" is a fence datum: nothing on this
lane is a non-existence claim beyond the proved classes — the
fixed-template MARF class, and the horizon MARF class
conditionally on H_Fa, with the validity notions committed on the
rows.
