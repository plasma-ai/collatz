---
name: wall/wallb/d2_d3/L248_growth_amortization
desc: |
  L248 (growth-tied amortization): the amortized/averaged
  decrease shapes over growing windows are a bar-FAIL. Constants
  and vanishing errors drop out of slope extraction; the
  surviving weak cones force alpha = 0 (c = 1) resp.
  alpha = B0 = B1 = 0 (c < 1); chain composition then kills both
  (both-ends-shallow chains at c = 1, fence-free power-of-2
  chains at c < 1), and the per-window-average reading dies by
  slope arithmetic alone. Open band: the reading-A'' correction
  corridor. Map: T, q = 3.
tags: []
sources: []
id: L248
statement: |
  q = 3 throughout; T is the 2-branch map T(x) = (3x+1)/2 for odd
  x, x/2 for even x (the shared tools package fixes the map
  definitions). Setting as on L246: MARF R over (m, U_PRIMARY),
  growing-window schedules k(x) = floor(c log2 x) for c in (0, 1],
  hop(x) = T^{k(x)}(x); c > 1 inherits the vacuity verdict (L200)
  as a TRANSFER, not a kill. Windows compose along hops, so the
  amortized object is hop-chain drop. HONEST READINGS of
  "potential drop averaged over windows of growing length with an
  explicit correction term": READING A (multi-hop, uniform
  correction): exists (R, delta > 0, n0, C >= 0) with
  R(hop^r(x)) - R(x) <= -r*delta + C for every x >= n0 and every
  r >= 1 whose intermediate hops all stay >= n0 (SCOPED).
  READING B (per-window average, vanishing error):
  (R(T^{k(x)}(x)) - R(x))/k(x) <= -delta + err(x) for every
  x >= n0 with err(x) -> 0. READING A'' (x-dependent correction
  C(x)): the FENCE, not killed.
  SCOPING LEMMA (why the readings are scoped): hop(2^200) = 1 in
  ONE hop, where the read x - 1 is nu2(0) — outside the MARF read
  domain — and 1 sits below every n0; extending R below n0 by
  fiat, the {1, 2}-cycle tail gives (R(hop^r(x)) - R(x))/r -> 0,
  violating every unscoped reading for r > C/delta. Powers of 2
  exceed every n0, so the unscoped class is EMPTY at every alpha —
  scoping is a necessity, not a convenience.
  SLOPE-SURVIVAL LEMMA (why amortization does not reopen the
  committed cones): if a family's per-window response is
  a*t + b + o(1) along the committed t-subsequences, then
  "response <= -delta + C for all t" forces a <= 0 — additive
  constants (C included) never enter slope extraction, and under
  reading B vanishing errors drop too. What does NOT survive:
  the strict equality-refutation legs (L196's DESC leg
  alpha + B0 > 0 degrades to >= 0). The DEGRADED weak cones still
  pin everything: at c = 1 the alpha-forcing rows are PURE slope
  rows, so alpha = 0 stays FORCED for every C >= 0 (L301); at
  c in (0, 1) the weak cone forces alpha = B0 = B1 = 0 outright —
  the combinations at weights (1-c, 1) cancel B1 resp. B0
  EXACTLY, leaving alpha(L3 - 1) <= 0 and -alpha <= 0. Honest
  degradation: the outright Farkas contradiction (L196) weakens
  to a triple-zero forcing — uniform-correction amortization
  genuinely buys the c < 1 class back into the alpha = 0 regime,
  where the chain ledger waits.
  KILLS. (A, c = 1) DEAD: alpha = 0 forced; the multi-hop
  inequality applied ONCE at a chain start plus the L246 beta-free
  shallow form give r*delta <= osc(gamma) + C; the committed
  chains (L247) pin delta <= (osc(gamma) + C)/16, and chains at
  every (n0, r) [L247's construction; its fence F-a inherited
  verbatim] leave no delta > 0 at all. (A, c in (0, 1)) DEAD,
  FENCE-FREE: alpha = B0 = B1 = 0 forced; POWER-OF-2 CHAINS — on
  x = 2^s the schedule is exact and hop_c(2^s) = 2^(s - floor(cs))
  stays a power of 2, exponents shrinking geometrically; for every
  (n0, r) an explicit start keeps r iterates above n0 (no landing
  analysis, no F-a analogue); both ends are powers of 2, and
  2^s == 0 mod 2^m for s >= m, so at m <= 4 the gamma difference
  is EXACTLY 0: r*delta <= C with r unbounded — at C = 0 no
  delta > 0 exists at all (general m: r*delta <= osc(gamma) + C).
  (A, c > 1) PARKED-VACUOUS: the vacuity verdict (L200) is
  schedule-geometric; amortization changes validity semantics, not
  pinnability — a transfer, stated so coverage is honest.
  (B, every c in (0, 1]) DEAD WITH NO CHAIN INPUT: the per-window
  average of an affine-in-t response converges to its slope and
  err drops, so the slope rows return with -delta right-hand
  sides — at c = 1, alpha(L3 - 1) <= -delta AND -alpha <= -delta,
  infeasible for every delta > 0 since L3 > 1; identical at
  c in (0, 1) via the same (1-c, 1) combinations.
  READING A'' FENCE (the door's residual open corridor): with
  C(x) in place of C, slope extraction survives iff
  C(x_0(t)) = o(t) along the families, i.e. o(log2 x). Below that
  boundary every forcing above holds, and the chain kills close
  PROVIDED realized chain length beats the correction — but the
  committed families realize r = Theta(log bitlen(x_1)) ONLY
  (backward chains multiply bitlen by ~1.45 per stage; power-of-2
  chains have r ~ log s_1). The corridor C(x) = omega(log log x)
  AND o(log x) is NOT closed: a candidate there keeps its cone
  forced yet evades every committed chain. A fence datum, not a
  kill.
status: proved
tier: 0
depends_on: [L301, L246, L247]
created: 2026-07-24T03:00:00Z
updated: 2026-07-24T03:02:32Z
---

# wall/wallb/d2_d3/L248_growth_amortization

[[wall/wallb/d2_d3/_index|..]]

[[wall/wallb/d2_d3/L248_growth_amortization/_proof|_proof]]: Proof that
growth-tied amortization fails: the scoping lemma, the slope-survival lemma
(constants and vanishing errors drop out of slope extraction; the degraded weak
cones force alpha = 0 at c = 1 and the triple zero at c < 1), the four quadrant
kills, and the location of the residual A'' corridor.

[[wall/wallb/d2_d3/L248_growth_amortization/doors/_index|doors/]]: Doors on the
amortization post-mortem: the reading-A'' correction corridor (open) — the
growing-window door's residual band of x-dependent correction budgets that keep
their cone forced yet evade every committed chain.

[[wall/wallb/d2_d3/L248_growth_amortization/evidence/_index|evidence/]]: Fresh
machine leg for the amortization post-mortem: reading-A ceilings (osc + C)/r on
rebuilt chains, reading-B slope infeasibility in exact L3 arithmetic, the
power-of-2 hop identity streamed plus the r = 20/40 exponent-recursion chains
(start exponents match the committed figures), the weak-cone triple-zero forcing
with exact (1-c, 1) cancellations, the hop(2^200) = 1 scoping exhibit, and the
chain-scale fence data. Quick ~0.1 s; full ~0.8 s. Exit 0 = green.

***

**Significance.** The growing-window door's amortization closure:
the last registered escape shape — decrease demanded only on
average across growing windows, with an explicit correction budget —
dies in every honest reading. The claim's one new arithmetic fact is
the slope-survival lemma: amortization only shifts constants, and
every committed forcing that mattered is a slope argument, so the
forcings survive in degraded (weak) form and still pin the
Archimedean atom to zero. After that the chain ledger
([[wall/wallb/d2_d3/L246_chain_ledger/_index|L246]]) closes c = 1
through the committed chains
([[wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]]), and a
fence-free power-of-2 chain family closes c < 1 outright. The
reading-B variant dies with no chain input at all. What survives is
exactly one corridor of correction budgets — the door's residual
open band, priced on the `correction_corridor` door.

**Conventions.** Map convention T (shortcut), q = 3 fixed; exact
arithmetic everywhere; the shared `tools` package fixes the map
definitions. The slope arithmetic and the ledger shape are
q-independent; the exhibits and the forcing citations are q = 3. No
general-q claim is made. Sign decisions on expressions a + b*L3
(L3 = log2 3) are made by exact integer power comparison; the
enclosure 84/53 < L3 < 485/306 and the bracket 4/7 < L3 - 1 < 3/5
are re-proved at every evidence run.

**The honest degradation.** The strict Farkas contradiction that
killed the plain c < 1 class (L196) does NOT survive amortization:
at equality the DESC response is o(1), absorbed once C >= delta, so
the strict leg alpha + B0 > 0 weakens to alpha + B0 >= 0.
Uniform-correction amortization genuinely re-opens the c < 1 cone
into the alpha = B0 = B1 = 0 point — the weakening buys real ground.
It buys exactly the ground where the chain ledger waits: a
triple-zero MARF is a pure congruence functional, and power-of-2
chains telescope it to r*delta <= C with r unbounded. The escape and
the kill are the same event, in the same sense as on L247.

**Alias-wall confrontation.** Growth-tied amortization is NOT the
fixed-template program's walled shape. L167's Proposition 2
("adaptive window length — the kill survives amortization") covers
adaptive/amortized schedules with k(x) <= K_max BOUNDED, via a sign
dichotomy whose B1 > 0 case needs every window to end INSIDE the
climb at trailing-ones depth t - k + 1, and whose remaining cases
spend the sign of alpha; that proposition is prose-level per its own
closing note. At growing k both hypotheses fail: the horizon window
rides THROUGH the entire climb
([[wall/wallb/d2_d3/L301_horizon_non_closure/_index|L301]]: jump
endpoint depth +1 constant), and alpha = 0 is forced, so no alpha
sign is available. The amortized class therefore needed fresh
mechanisms and got two — the chain ledger and the slope-survival
degradation analysis — and died in its own coordinates; the
shifted-potential alias theorem is untouched (nothing here shifts
potentials).

**Boundary remark (no new registration).** The fixed-window shape s2
dies amortized trivially: on even x its window is k(x) = 0, hop =
identity, and the stationary chain x, x, ..., x gives r*delta <= C —
no delta > 0. The s2a amortized variant is not a registered shape;
for any future registration: the same degradation analysis on the
corresponding legs forces alpha = B0 = 0 and B1 <= 0, and on
x == 2 mod 4 its window is literally fixed, so the question lands in
fixed-window amortization on the shallow class — L167's walled
territory plus chain-ledger exposure — outside this door's
growing-window charge.

**Fences.**

- **A'' corridor (the loud one).** The x-dependent-correction
  reading is killed only where the correction is dominated by the
  realized chain scale. The band C(x) = omega(log log x) AND
  o(log x) is open: cone still forced, committed chains evaded.
  What lives there is heavily constrained — alpha = 0 (c = 1) or
  alpha = B0 = B1 = 0 (c < 1), a bounded-read congruence functional
  whose amortized slack must outrun its own realized chain
  exposure; by the hop-funneling corollary (L246) its content on
  n0-high orbits weakens to depth growth
  >= (r*delta - C(x))/sum_u [-beta_u]+, nonvacuous only on orbits
  with super-C(x) chain structure. Closing the corridor needs
  both-ends-shallow chains of length omega(log bitlen) — the
  constructive twin of L301's sporadic front — or a value-reading
  atom. See the door `correction_corridor`.
- **F-a inheritance.** The c = 1 kill's all-(n0, r) clause inherits
  L247's margin-event fence verbatim; every quantitative ceiling on
  the committed chains (r <= 16) is unconditional. The c < 1
  power-of-2 kill has NO F-a analogue — the chain family is
  explicit, with no landing analysis.
- **c > 1.** A transfer of the vacuity verdict (L200, sibling row
  cited in prose), not a kill proved here; recorded so the
  obituary's coverage is honest.

**Scope.** The c = 1 kill consumes L301 (alpha = 0 forcing) and
L246/L247 (ledger + chains), all in-cluster. The degradation
analysis re-reads the c < 1 admission-bar legs of L196, and the
c > 1 line consumes L200 as a transfer — sibling rows, cited in
prose; the reach of those clauses is conditional on their verdicts,
which own their own statements.

**Area frame.** [[wall/_index|The wall chapter's degradation honesty:
the amortized weakening genuinely re-opens ground — the strict
contradiction does not survive it — and what it buys is exactly the
ground where the chain ledger waits; the one surviving band is priced
loudly as the correction corridor instead of being papered over]].

**Standing.** Proved; the evidence re-derives every load-bearing
numeric fresh (ceilings, infeasibility, power-of-2 identity and
chains with the committed start exponents, weak-cone forcing,
scoping exhibit, chain-scale fence data). The claim survived two
independent verification passes charged to refute it: a
full-contract adversarial review (readings B and A at c < 1 judged
refutation-failed self-contained; the A'' fence judged honest; the
c > 1 line correctly priced as a transfer), and a fresh-code
confirmation pass that re-verified the exponent
recursion (the committed r = 20/40 start exponents reproduce,
ending at exponent 61 in exactly r steps), re-ran the scoping
exhibit, and confirmed the corridor arithmetic against the exhibits
(bitlen ratios ~1.46 per stage) — "the fence is real and correctly
located". The weak-cone triple-zero forcing was probed by
perturbation under the exact bracket 4/7 < L3 - 1 < 3/5 and pinned
tight.

## Roadmap

- [x] Proved: every honest amortized reading dies — reading A at
  c = 1 through the ledger and the committed chains, at c in (0, 1)
  fence-free through power-of-2 chains, reading B by slope
  arithmetic alone; c > 1 is a priced transfer of the vacuity
  verdict.
- [x] The slope-survival lemma delivered: constants and vanishing
  errors drop out of slope extraction, so the degraded weak cones
  still force alpha = 0 (c = 1) and the triple zero (c < 1).
- [x] Evidence leg green: ceilings, exact-L3 infeasibility, the
  power-of-2 chains with committed start exponents, the weak-cone
  forcing, the scoping exhibit, the chain-scale fence data.
- [x] Adversarially hardened: full-contract review and fresh-code
  confirmation of the exponent recursion and corridor arithmetic are
  survived attack surfaces; no prior scrutiny transfers as tier.
- [ ]
  [[wall/wallb/d2_d3/L248_growth_amortization/doors/correction_corridor/_index|correction_corridor]]
  — the reading-A'' band C(x) = omega(log log x) and o(log x): cone still
  forced, committed chains evaded.
- [ ] F-a inheritance: the c = 1 kill's all-(n0, r) clause rides
  L247's margin-event fence verbatim; the r <= 16 ceilings are
  unconditional.
- [ ] Tier re-grade: filed tier 0.

**Next:**

1. Area verification ceremony — the row closes the door's last
   registered escape shape and its in-cluster inputs (L301, L246,
   L247) face the same re-grade; verify the cluster together.
2. Attack the corridor's chain half: both-ends-shallow chains of
   length omega(log bitlen(x_1)) — the constructive twin of L301's
   sporadic-deep-ender front — would kill the band outright.
3. The corridor's atom half (an atom reading beyond-budget orbit
   data) is value-reading, the wall program's hunted object — route
   any progress there, not through this door.
