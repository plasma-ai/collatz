---
name: theory/wall/wallb/d2_d3/L248_growth_amortization
desc: |
  GATE B RESOLVED — after L247 was verified first in the same batch, the
  whole displayed row survived fresh-context attack and the obsolete
  stale marker is removed at tier 0. L248 (growth-tied amortization): weak
  cones force alpha = 0 at c = 1 and alpha = B0 = B1 = 0 at c < 1; chain
  composition kills reading A unconditionally at c < 1 and conditionally
  on H_Fa at c = 1, and reading B dies by slope arithmetic. Open band:
  reading-A'' correction corridor. Map: T, q = 3.
tags: []
sources: []
id: L248
statement: |
  q = 3 throughout; T is the 2-branch map T(x) = (3x+1)/2 for odd
  x, x/2 for even x (the shared tools package fixes the map
  definitions). Setting as on L559: MARF R over (m, U_PRIMARY),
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
  SCOPING LEMMA (why reading A is scoped). At c = 1,
  hop_1(2^200) = 1 in one hop, where the read x - 1 is nu2(0) —
  outside the MARF read domain — and 1 sits below every n0.
  Extending R there by fiat, hop_1 fixes 1 because k(1) = 0, so
  (R(hop_1^r(x)) - R(x))/r -> 0. For every 0 < c < 1, a power
  2^s has exponent recurrence s -> s - floor(cs); from arbitrarily
  large s it reaches a positive e with floor(ce) = 0 and hop_c
  then fixes 2^e, giving the same limit. Thus every unscoped
  reading-A inequality fails for large r at every c in (0,1].
  SLOPE-SURVIVAL LEMMA (why amortization does not reopen the
  committed cones): if a family's per-window response is
  a*t + o(t) along an unbounded committed t-subsequence, then
  "response <= -delta + C for all t" forces a <= 0 — additive
  constants (C included) never enter slope extraction, and under
  reading B vanishing errors drop too. What does NOT survive:
  the strict equality-refutation legs (L196's DESC leg
  alpha + B0 > 0 degrades to >= 0). The DEGRADED weak cones still
  pin everything: at c = 1 the alpha-forcing rows are PURE slope
  rows, so alpha = 0 stays FORCED for every C >= 0 (L558,
  with JUMP_X1 restricted to the fixed class t == 3 mod 4); at
  c in (0, 1) the weak cone forces alpha = B0 = B1 = 0 outright —
  the combinations at weights (1-c, 1) cancel B1 resp. B0
  EXACTLY, leaving alpha(L3 - 1) <= 0 and -alpha <= 0. Honest
  degradation: the outright Farkas contradiction (L196) weakens
  to a triple-zero forcing — uniform-correction amortization
  genuinely buys the c < 1 class back into the alpha = 0 regime,
  where the chain ledger waits.
  KILLS. (A, c = 1) CONDITIONALLY DEAD: alpha = 0 forced; the multi-hop
  inequality applied ONCE at a chain start plus L559's beta-free
  shallow endpoint form give r*delta <= osc(gamma) + C. L559's
  committed r = 16 exhibit pins delta <= (osc(gamma) + C)/16 ONLY
  when n0 <= 9673040141129092653018155. Separately, chains at every
  (n0, r) [the H_Fa hypothesis displayed by L247; its open F-a
  obligation inherited verbatim] leave no delta > 0 at all.
  (A, c in (0, 1)) DEAD,
  FENCE-FREE: alpha = B0 = B1 = 0 forced; POWER-OF-2 CHAINS — on
  x = 2^s the schedule is exact and hop_c(2^s) = 2^(s - floor(cs))
  stays a power of 2, exponents shrinking geometrically; for every
  (n0, r), taking s_1 >= H/(1-c)^r with
  H = max(m, ceil(log2 n0), 1) keeps the r validity points and
  endpoint at exponents at least H (no landing
  analysis, no F-a analog); both ends are powers of 2, and
  2^s == 0 mod 2^m for s >= m, so at m <= 4 the gamma difference
  is EXACTLY 0: r*delta <= C with r unbounded — at C = 0 no
  delta > 0 exists at all (general m: r*delta <= osc(gamma) + C).
  (A, c > 1) PARKED-VACUOUS: the vacuity verdict (L200) is
  schedule-geometric; amortization changes validity semantics, not
  pinnability — a transfer, stated so coverage is honest.
  (B, every c in (0, 1]) DEAD WITH NO CHAIN INPUT: the per-window
  average of an asymptotically linear-in-t response converges to its slope and
  err drops, so the slope rows return with -delta right-hand
  sides — at c = 1, L558's fixed-class JUMP_X1 and odd-t JUMP_X
  rows give alpha(L3 - 1) <= -delta AND -alpha <= -delta,
  infeasible for every delta > 0 since L3 > 1; identical at
  c in (0, 1) via the same (1-c, 1) combinations.
  READING A'' FENCE (the door's residual open corridor): with
  C(x) in place of C, the same slope extraction is guaranteed when
  C(x_0(t)) = o(t) along every forcing family, i.e. o(log2 x) there.
  Without such familywise control the unchanged slope rows do not
  follow merely from the correction's global growth class. Under the
  displayed sufficient condition every forcing above holds, and a
  chain kill closes only when realized chain length beats the
  correction. The explicit
  c < 1 power-of-2 construction has
  r = Theta(log s_1) = Theta(log log x_1). At c = 1 the committed
  inventory is finite (r <= 16), while H_Fa gives no proved
  relation between r and the required start size. Thus no committed
  chain theorem closes the band C(x) = omega(log log x) AND
  o(log x). This is a limitation of the current supply, not an
  assertion that a candidate exists or that every possible chain
  misses it.
status: proved
tier: 0
depends_on: [L196, L200, L247, L558, L559]
created: 2026-07-24T03:00:00Z
updated: 2026-10-07T22:44:06Z
---

# theory/wall/wallb/d2_d3/L248_growth_amortization

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L248_growth_amortization/_proof|_proof]]: Proof that growth-tied amortization fails: the scoping lemma,
the slope-survival lemma (constants and vanishing errors drop
out of slope extraction; the degraded weak cones force
alpha = 0 at c = 1 and the triple zero at c < 1), the four
quadrant kills, and the location of the residual A'' corridor.

[[theory/wall/wallb/d2_d3/L248_growth_amortization/evidence/_index|evidence/]]: Fresh machine leg for the amortization post-mortem: reading-A
ceilings (osc + C)/r on rebuilt chains, reading-B slope
infeasibility in exact L3 arithmetic, the power-of-2 hop
identity streamed plus the r = 20/40 exponent-recursion chains
(start exponents match the committed figures), the weak-cone
triple-zero forcing with exact (1-c, 1) cancellations, the
hop(2^200) = 1 scoping exhibit, and the chain-scale fence data.
Quick ~0.1 s; full ~0.8 s. Exit 0 = green.

***

**Significance.** The growing-window door's amortization analysis:
the last registered escape shape — decrease demanded only on
average across growing windows, with an explicit correction budget —
dies in reading B and in uniform-correction reading A for c < 1;
the c = 1 reading-A kill is conditional on H_Fa. The claim's one new arithmetic fact is
the slope-survival lemma: amortization only shifts constants, and
every committed forcing that mattered is a slope argument, so the
forcings survive in degraded (weak) form and still pin the
Archimedean atom to zero. After that the chain ledger
([[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_index|L559]]) closes c = 1
conditional on the chain supply recorded by
([[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]]), and a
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
(adaptive window length, under which the fixed-K kill goes through)
covers adaptive/amortized schedules with k(x) <= K_max BOUNDED, via a
sign dichotomy whose B1 > 0 case needs every window to end INSIDE the
climb at trailing-ones depth t - k + 1, whose B0 > 0 case likewise
needs bounded windows ending at depth t - k + 1 past the DESC entry,
and whose two remaining cases spend the sign of alpha; that
proposition is prose-level per its own closing note. At growing k both hypotheses fail: the horizon window
rides THROUGH the entire climb
([[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index|L558]]:
the JUMP_X1 `x+1` read is +1 while its full vector is class-dependent),
and alpha = 0 is forced on a fixed class, so no alpha
sign is available. The amortized class therefore needed fresh
mechanisms and got two — the chain ledger and the slope-survival
degradation analysis — and died in its own coordinates; L167's
shifted-potential alias reading (a prose remark in its K = 1 proof
section that shifted potentials are linear-form observables in disguise,
not a stated theorem) is untouched (nothing here shifts potentials).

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
  o(log x) is open: cone still forced, but no committed chain
  theorem uniformly beats such a correction.
  What lives there is heavily constrained — alpha = 0 (c = 1) or
  alpha = B0 = B1 = 0 (c < 1), a bounded-read congruence functional
  whose amortized slack must outrun its own realized chain
  exposure. Put
  C_R(x) = sum_u [beta_u]+ nu2(u(x)) + osc(gamma) and
  S = sum_u [-beta_u]+. L559's endpoint split gives, when S > 0,
  depth growth >= (r*delta - C(x) - C_R(x))/S; if S = 0 it gives
  only the finite budget r*delta <= C(x) + C_R(x). This content is
  nonvacuous only on orbits
  whose chain structure beats both C(x) and C_R(x). The explicit c < 1
  power-of-2 construction has only logarithmic length in its start
  exponent. At c = 1 no asymptotic length-versus-start-size law has
  been proved. Closing the corridor needs a supply theorem that beats
  the correction on the chains it constructs, or a value-reading atom.
  See the door `correction_corridor`.
- **F-a inheritance.** The c = 1 kill assumes L247's H_Fa and inherits
  its margin-event/z-ladder obligation verbatim; every quantitative ceiling on
  the committed chains (r <= 16) is unconditional. The c < 1
  power-of-2 kill has NO F-a analog — the chain family is
  explicit, with no landing analysis.
- **c > 1.** A transfer of the vacuity verdict (L200, sibling row
  cited in prose), not a kill proved here; recorded so the
  obituary's coverage is honest.

**Scope.** The c = 1 conditional kill consumes L558 (qualified alpha = 0
forcing), L559 (shallow endpoint ledger), and L247 (H_Fa, with F-a
inherited). The degradation
analysis re-reads the c < 1 admission-bar legs of
[[theory/wall/wallb/d2_d3/L196_four_family_farkas/_index|L196]], and the
c > 1 line consumes [[theory/wall/wallb/d2_d3/L200_beyond_horizon/_index|L200]]
as a transfer. L200, L247, L558 and L559 are proved/tier 0 (so is
L196, attributive and non-load-bearing here): their provisional
standing caps this consumer at tier 0 until they are independently
verified, but does not by itself create a stale edge.

**Area frame.** [[theory/wall/_index|The wall chapter's degradation honesty:
the amortized weakening genuinely re-opens ground — the strict
contradiction does not survive it — and what it buys is exactly the
ground where the chain ledger waits; the one surviving band is priced
loudly as the correction corridor instead of being papered over]].

**Standing.** **GATE B RESOLVED; PROVED AT TIER 0.** After L247 was
verified first in the same batch, the commissioning grader graded the
contract-complete whole-row report of the isolated fresh-context
verifier against these statement bytes frozen for the review of 2026-07-27.
The mathematical verdict is **refutation-failed**. Reading A at \(c=1\)
remains explicitly conditional on \(H_{\rm Fa}\); Reading A at
\(c<1\) and Reading B survive in their displayed scopes. Clause (e) is filed
under both readings for L200 and L558; their current tier-0 readings fail and
therefore warrant no tier promotion. L196 is explicitly classified as
attributive and non-load-bearing on this row; L559 read tier 1 at that grade
and reads tier 0 on its live card (lowered for want of a retained record of
its own; as of 2026-09-18 it read tier 1), and L247 passes in-batch. The old
L301/L246 invalidation has been replaced by live L558/L559 and the in-batch
L247 edge. The commissioning grade removes the obsolete `standing: stale`
marker and retains tier 0. On 2026-10-07 the alias-wall paragraph's
"shifted-potential alias theorem" was corrected to L167's prose reading in
its K = 1 proof section, which L167 does not state as a theorem.

## Roadmap

- [x] Gate A: repoint the premise chain to L558/L559/L247 and
  threshold the finite r = 16 fixture at its validity-point minimum.
- [x] Gate B: after the in-batch L247 pass, the whole current row survived
  fresh-context mathematical attack; the dependency grade is recorded,
  stale is resolved, and tier 0 is retained.

- [x] Proved: reading A dies conditionally on H_Fa at c = 1 and
  unconditionally at c in (0, 1)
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
  [[research/wall/wallb/d2_d3/growth_amortization_l248/doors/correction_corridor/_index|correction_corridor]]
  — the reading-A'' band C(x) = omega(log log x) and o(log x): cone still
  forced, no committed supply theorem closes the whole band.
- [ ] F-a inheritance: the c = 1 kill assumes L247's H_Fa and inherits
  its margin-event/z-ladder obligation; the r <= 16 ceilings are
  unconditional.
- [ ] Tier re-grade: filed tier 0.

**Next:**

1. Attack the corridor's chain half: both-ends-shallow chains with
   length comparable to bitlen(x_1) would kill every correction in
   the named o(log x) band; for a specified correction the exact
   target is only r*delta - C(x_1) -> +infinity.
2. The corridor's atom half (an atom reading beyond-budget orbit
   data) is value-reading, the wall program's hunted object — route
   any progress there, not through this door.

## Research

Approaches and exploratory work concerning L248 are collected in
[[research/wall/wallb/d2_d3/growth_amortization_l248/_index|its research collection]].
