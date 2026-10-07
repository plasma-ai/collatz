---
name: theory/wall/wallb/d2_d3/L203_s3_confrontation/_proof
desc: |
  Proof of the s3 confrontation: Lemma V (start values pinned via
  each family's 2-adic limit), the subsumption of positive
  potential-indexed schedules into L202, the collapse dichotomy by
  the zero-slack system on the cancellation identity, and the
  finishing legs at the collapsed point — base-family value test,
  pure-gamma cycle kill, and the region-door routings.
tags: []
sources: []
created: 2026-07-24T03:58:00Z
updated: 2026-10-07T20:03:03Z
---

# theory/wall/wallb/d2_d3/L203_s3_confrontation/_proof

***

Setting as on the claim page: q = 3 (T(x) = (3x+1)/2 odd, x/2 even;
general-q displays are mechanism notes), template (K, m, U) with
K >= 2, U = U_PRIMARY committed, general finite U under the
genericity proviso as a hypothesis. The four families, the exact
responses (CLIMB: Delta R = E_C + alpha*eps_C with eps_C =
log2(1 + y_C), y_C rational Theta(2^{-t}); DESC: Delta R = E_D
exactly, zero correction; the two jumps), and the cancellation
identity E_C + (L3 - 1)*E_D = -K*B1 - K*(L3 - 1)*B0 are as derived
on the L201 and L202 proof pages. s3 schedules read the potential:
delta(x) = delta_r(R(x)).

## Lemma V (family start-value formulas)

For t >= K + m + 6 and family members as constructed:

    DESC   x_0 = 2^t(2w+1):        R(x_0) = alpha*log2 x_0 + B0*t + c_D
    CLIMB  x_0 = 2^t(2j+1) - 1:    R(x_0) = alpha*log2 x_0 + B1*t + c_C

with c_D, c_C constants of the family (independent of (t, w) once t
is deep).

*Proof.* R(x_0) = alpha*log2 x_0 + sum_u beta_u nu2(u(x_0)) +
gamma_{x_0 mod 2^m}, so the content is the valuation profile of the
start. The block form reads the construction depth exactly: for DESC,
nu2(x_0) = t and nu2(x_0 + 1) = 0; for the canonical CLIMB member,
x_0 + 1 = 2^t(2j+1) gives nu2(x_0 + 1) = t exactly and nu2(x_0) = 0.
Every rest form u is pinned by the family's 2-adic limit: DESC
members converge 2-adically to x* = 0 as t grows (x_0 == 0
mod 2^t), CLIMB members to x* = -1 at q = 3 (x_0 == -1 mod 2^t; at
general q, x* = -(q-2)^{-1}), so u(x_0) == u(x*) mod 2^t, and since
u(x*) != 0 (at q = 3 on U_PRIMARY this is inspection: DESC pins
x-1, x+3, 3x+1 at values -1, 3, 1 of valuation 0; CLIMB pins them at
-2, 2, -2 of valuation 1; under general U it is the genericity
proviso), nu2(u(x_0)) = nu2(u(x*)) as soon as t exceeds that fixed
valuation. The congruence class x_0 mod 2^m is likewise constant for
t >= m. So every non-block coordinate of the profile is a pinned
constant, which is the displayed formula. Jump starts (JUMP_X1:
x_0 = 2^K * (CLIMB member), nu2(x_0) = K; JUMP_X: nu2(x_0) = K - 1)
have NO t-growing coordinate at the start — their block depth is
fixed by K — so their start values are alpha*log2 x_0 plus a pinned
constant: the jump lives in the window response, not the start
value. Consequences: the t-direction value recessions are alpha + B0
(DESC) and alpha + B1 (CLIMB); the w-direction recession is alpha
for both base families. The evidence pins all 1296 profiles on the
(q, K, m) grid member-by-member. QED.

## (a) Positive case: subsumption

Suppose delta_r > 0 on R's value range over {n >= n0}. Then
x |-> delta_r(R(x)) is a pointwise-positive schedule on {n >= n0},
and the schedule-uniform kill
[[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_index|L202]] applies
a fortiori: no MARF over the template is delta_r(R(.))-valid above
n0. The instantiation is legitimate — and this is the only subtlety,
so it is stated: L202's schedule quantifier is universal over ALL
pointwise-positive functions, with no rate, shape, monotonicity, or
regularity hypothesis; nothing prevents instantiating it at the
schedule INDUCED by the very R under test. Potential-indexing
changes what the requirement reads, never what R reads — the
response side stays the killed MARF class. Every s3 shape with
delta_r positive (all "vanishing as the potential falls" shapes
included) is dead by subsumption.

## (b) Level-degenerate variant, non-strict reading

Let r_0 be a level with delta_r = 0 on {r <= r_0} and delta_r > 0 on
{r > r_0}, and read validity as Delta R(window at x) <=
-delta_r(R(x)) for every x >= n0 — below the level the requirement
degrades to non-strict decrease. This is the shifted-potential alias
shape in schedule clothing; the disposition is self-contained.

**(b1) Collapse dichotomy.** For every MARF: either one of the four
families exhibits an explicit window with Delta R > 0 — violating
even the non-strict requirement above every n0 — or
(alpha, B0, B1) = (0, 0, 0) exactly, and then E_C = E_D = 0.

*Proof.* Suppose no family window violates. Non-strict validity at
every deep member forces, by the same one-sided limits as L202's
steps (1)-(4) with right-hand side 0 in place of -delta:

- B1 <= 0 — else the JUMP_X1 response A1 + D_pot*B1 diverges to
  +infinity in t (D_pot >= t, every other coordinate constant),
  an explicit positive window;
- B0 <= 0 — JUMP_X, with the correction absorbed adversely by
  Lemma E1;
- E_D <= 0 — one exact DESC member: Delta R = E_D with zero
  correction;
- E_C <= 0 — for alpha >= 0, E_C <= Delta R <= 0 at any deep member;
  for alpha < 0, E_C <= |alpha|*eps_C(x_0) -> 0 over deep members.

Now read the cancellation identity E_C + (L3 - 1)*E_D = -K*B1 -
K*(L3 - 1)*B0. The left side is <= 0 (both terms, L3 > 1); the right
side is >= 0 (both blocks <= 0). So BOTH sides vanish. The left side
is a positive-weight sum of the non-positive E_C, E_D, forcing
E_C = E_D = 0; the right side likewise forces B1 = B0 = 0; and
E_D = -K*(alpha + B0) = 0 with B0 = 0 forces alpha = 0. In
particular no alpha != 0 survives the NON-STRICT system: alpha > 0
fires the CLIMB face outright (E_C >= alpha*K*(L3 - 1) > 0), and
alpha < 0 with B0 <= 0 fires DESC (E_D = -K*(alpha + B0) > 0). The
sequel, part of the wall datum: the fixed-delta kill's -1 margins
were never load-bearing — even MARGIN ZERO closes everything but the
degenerate point. The format's single order-consuming atom is
stripped before any positivity is demanded. QED (b1).

**(b2) Collapsed residual: the base-family value test.** At
(alpha, B0, B1) = (0, 0, 0), every deep CLIMB and DESC window has
Delta R = 0 EXACTLY (DESC is correction-free; the CLIMB correction
alpha*eps_C carries alpha = 0; block coordinates carry zero
weight), and by Lemma V the start values are the pinned constants
c_C, c_D — the alpha*log2 and B*t terms are gone. If c_D > r_0, any
deep DESC member demands Delta R <= -delta_r(c_D) < 0 yet has
Delta R = 0: a one-member violation. Same at c_C > r_0 with a CLIMB
member. Honesty caveat, committed: jump starts are also pinned
constants, but the jump-window responses at the collapsed point are
Delta-gamma constants g_F <= 0, which CAN legitimately satisfy a
strict requirement — the test uses ONLY the two exactly-zero-response
base families.

**(b3) Pure-gamma sub-case: complete closure at the congruence
level.** If additionally every rest-form coefficient vanishes
(automatic for U = {x, x+1}; for U_PRIMARY, the sub-class with the
three rest coefficients zero), the collapsed R is a pure gamma
table: R(x) = gamma_{x mod 2^m}, at most 2^m values. The K-window
transition x -> T^K(x) mod 2^m is determined by x mod 2^{m+K} (the
K parities depend on x mod 2^K; the endpoint class follows), so the
realized transition relation on Z/2^m is a finite digraph computed
by complete enumeration of the 2^{m+K} start classes — every edge
realized by the FULL residue class mod 2^{m+K} of its generating
start, hence by members above every n0. If some residue h* with
gamma_{h*} > r_0 lies on a realized cycle, sum validity around the
cycle: the gamma increments telescope to 0, every edge demands
<= 0, and the h*-edge demands <= -delta_r(gamma_{h*}) < 0 — giving
0 < 0, a violation with a finite certificate (the cycle's edges,
each with explicit deep witnesses). On the committed grid
(K in {2, 4, 8}, m in {0, 2, 4}) the enumeration IS the proof: the
digraphs are strongly connected — re-established here independently
— so EVERY residue lies on a realized cycle. If no residue exceeds
the level, R never exceeds r_0 on its whole range and
delta_r(R(.)) == 0 identically: the schedule IS the zero schedule,
outside the positive-schedule notion entirely, and it forces
nothing (R = 0 satisfies it). Vacuous — a hole, not a door.

**(b4) Rest-form residual: the region-door routing.** If some
rest-form coefficient is nonzero and BOTH base constants sit at or
below the level (c_C <= r_0 and c_D <= r_0), the strict region
{x : R(x) > r_0} excludes every deep member of both base families —
the certificate demands strict decrease only OFF the kill's
committed terrain. That object is region-restricted validity: the
region door's charge, not this door's. Routed with no claim in
either direction. What any region-restricted treatment must read is
Lemma V's value map: which families a sublevel region can exclude
is controlled by the recessions alpha, alpha + B0, alpha + B1, plus
the rest-form atoms' off-terrain behavior.

## (c) Requirement-OFF reading

If delta_r = 0 is instead read as NO requirement on {R <= r_0}
(windows starting below the level unconstrained), the
demanded-window set is {x : R(x) > r_0}: region-restricted validity
BY DEFINITION, routed as (b4). Two remarks with arithmetic. (1) For
alpha > 0, Lemma V puts deep members of ALL FOUR families above any
fixed level (w-direction recession alpha > 0; certified adversely
via alpha*log2 x_0 >= alpha*(bitlen(x_0) - 1) plus the exact
non-log start value), so the L202 kill re-fires verbatim INSIDE the
region — the far-CLIMB violation lands at members certified above
the level. (2) For alpha <= 0 the region can exclude part or all of
the terrain, and which part is again read off Lemma V — the value
map is the interface any region-door analysis of this shape must
consume. No door-3 claim is made about the routed class.

## Verdict

s3 never opens the fixed-template class: the positive case is dead
by subsumption into L202, the level-degenerate variant collapses to
(0, 0, 0) where the value test and the cycle kill finish everything
that stays in this door, and what leaves the door leaves it
honestly, as region-restricted validity with Lemma V as its priced
interface. The case map is total: the two dichotomy horns are
exhaustive by the zero-slack linear system, not by enumeration.
