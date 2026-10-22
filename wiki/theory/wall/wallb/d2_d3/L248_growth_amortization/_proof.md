---
name: theory/wall/wallb/d2_d3/L248_growth_amortization/_proof
desc: |
  Proof that growth-tied amortization fails: the scoping lemma,
  the slope-survival lemma (constants and vanishing errors drop
  out of slope extraction; the degraded weak cones force
  alpha = 0 at c = 1 and the triple zero at c < 1), the four
  quadrant kills, and the location of the residual A'' corridor.
tags: []
sources: []
created: 2026-07-24T03:00:00Z
updated: 2026-10-19T19:53:44Z
---

# theory/wall/wallb/d2_d3/L248_growth_amortization/_proof

[[theory/wall/wallb/d2_d3/L248_growth_amortization/_index|..]]

***

Setting and notation as on the claim page and
[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_index|L559]]: q = 3, map T,
MARF R over (m, U_PRIMARY), schedules k(x) = floor(c log2 x) for
c in (0, 1], hop(x) = T^{k(x)}(x). Reading B and reading A for c < 1
cannot work; reading A at c = 1 cannot work conditional on H_Fa. The
reason is structural: amortization only shifts constants, while every
forcing the door's program committed is a slope argument.

## 1. The scoping lemma

Unscoped multi-hop reading A is ill-posed. At c = 1 take x = 2^200:
the horizon window has k = 200 and T^200(2^200) = 1. At the endpoint
the read u = x - 1 is nu2(0), outside the MARF read domain, and 1 lies
below every admissible n0. If one extends R there by fiat, hop_1 fixes
1 because k(1) = 0, so (R(hop_1^r(x)) - R(x))/r tends to 0. For every
0 < c < 1, powers of two obey
s_{j+1} = s_j - floor(c s_j). Starting from arbitrarily large s_0,
this strictly decreases until it reaches a positive e with
floor(c e) = 0; hop_c then fixes 2^e. The same quotient therefore
tends to 0 and violates <= -delta + C/r for large r. Reading A below
is scoped to chains whose intermediate hops stay >= n0.

## 2. The slope-survival lemma

Let a family's per-window response be a*t + o(t) along an unbounded
committed t-subsequence. This is the actual amount needed below; bounded,
O(log t), and exact rational-correction terms are all o(t).
For every real c in (0,1), not only rational c, the four explicit
families satisfy k(x_0(t))/t -> c; their remaining read increments are
bounded or O(log t), and the finite gamma table is bounded. Dividing
by t therefore gives the four displayed weak rows below. More explicitly,
the ANCHOR and DESC limits are respectively
`c*(alpha*(L3-1)-B1)` and `-c*(alpha+B0)`, and division by c > 0
gives the normalized weak rows. The JUMP_X1 and JUMP_X limits are
`c*alpha*(L3-1)+(1-c)*B1` and `-c*alpha+(1-c)*B0`.

- Under reading A, "response(t) <= -delta + C for all t" forces
  a <= 0: divide by t and let t grow — the additive constants
  (C included) vanish, as does o(t)/t. Constants never enter slope
  extraction.
- Under reading B, "response(t)/k0(t) <= -delta + err(x_0(t))" with
  k0(t) ~ c*t and family members growing (so err -> 0 along the
  family) forces a/c <= -delta STRICTLY — vanishing errors drop
  too, and the -delta right-hand side SURVIVES division.

What does not survive: the strict equality-refutation legs of the
plain (unamortized) bar. Where a leg argued "at equality the
response is 0 > -delta, contradiction", the amortized form absorbs
the o(1) response once C >= delta; the strict row alpha + B0 > 0
(L196's DESC leg) degrades to alpha + B0 >= 0. The degraded system
is the WEAK CONE. The weak cones still pin everything the kills
need:

- **c = 1.** The qualified alpha-forcing rows of
  [[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index|L558]] are
  pure slope rows on the needed subsequences — alpha(L3 - 1) <= 0
  from JUMP_X1 on `t == 3 mod 4`, while odd values of `t` in JUMP_X
  give -alpha <= 0 — so
  **alpha = 0 stays forced for every C >= 0**.
- **c in (0, 1).** The weak cone is {alpha(L3 - 1) - B1 <= 0
  (anchor, weak); c*alpha(L3 - 1) + (1 - c)B1 <= 0 (jump);
  -alpha - B0 <= 0 (descent, weak); -c*alpha + (1 - c)B0 <= 0
  (jump)}. Combine anchor and jump at weights (1 - c, 1): the B1
  coefficients (1 - c)(-1) + (1 - c) cancel EXACTLY, leaving
  alpha(L3 - 1) <= 0; since L3 - 1 > 0 (exact power comparison
  3^7 > 2^11, 3^5 < 2^8 brackets it in (4/7, 3/5)), alpha <= 0.
  Combine descent and jump at the same weights: the B0
  coefficients cancel exactly, leaving -alpha <= 0. Hence
  **alpha = 0**; then the jump row gives (1 - c)B1 <= 0 so
  B1 <= 0, the weak anchor gives -B1 <= 0 so **B1 = 0**, and the
  descent/jump pair pins **B0 = 0** the same way. The outright
  Farkas contradiction of the plain bar (L196) has honestly
  degraded to a triple-zero forcing: amortization genuinely buys
  the c < 1 class back into the alpha = 0 regime — where the chain
  ledger waits.

## 3. The kills

**(A, c = 1): conditionally dead.** With alpha = 0 forced, apply the multi-hop
inequality ONCE at a chain start x_1 of a hop chain with both ends
== 2 mod 4 (no telescoping needed — hop^r(x_1) = x_{r+1} along the
chain, intermediates >= n0 as scoped):
r*delta - C <= R(x_1) - R(x_{r+1}). Both ends shallow makes the
R-difference exactly the gamma start-minus-end difference <= osc(gamma) (the
beta-free shallow endpoint form, L559). So r*delta <= osc(gamma) + C.
The committed r = 16 chain reproduced by L559 pins
delta <= (osc(gamma) + C)/16 only when
n0 <= 9673040141129092653018155. Separately,
[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]]'s H_Fa
hypothesis supplies chains at every (n0, r). Conditional on H_Fa, no
delta > 0 remains. L247's margin-event/z-ladder obligation is inherited
verbatim.

**(A, c in (0, 1)): dead, fence-free.** With alpha = B0 = B1 = 0
forced, use POWER-OF-2 CHAINS: on x = 2^s the schedule is exact
(log2(2^s) = s, k = floor(cs)) and T applies floor(cs) halvings, so
hop_c(2^s) = 2^(s - floor(cs)) — the whole chain stays powers of 2,
exponents s_{i+1} = s_i - floor(c*s_i) shrinking geometrically. For
`H = max(m, ceil(log2(n0)), 1)`, the inequality
`s_{i+1} >= (1-c)s_i` shows that any integer
`s_1 >= H/(1-c)^r` keeps the r validity points and the endpoint at
exponents at least H. Thus every (n0, r) has an explicit start:
no landing analysis, no z-ladder, no F-a analog (the
committed instances run r in {20, 40} at c in {1/2, 2/3} with every
element >= 2^61). Both ends are powers of 2; at the forced
triple-zero cone the R-difference is the gamma difference; and
2^s == 0 mod 2^m for s >= m, so at m <= 4 both ends read the SAME
gamma class: the difference is exactly 0, and **r*delta <= C with r
unbounded**. At C = 0 no delta > 0 exists at all; at general m,
r*delta <= osc(gamma) + C, unbounded r again. Unconditional at
every (n0, r).

**(A, c > 1): parked-vacuous (transfer).** The c > 1 vacuity
verdict (L200) is schedule-geometric — window words beyond the
start's pinnable bit budget — and amortization changes validity
semantics, not pinnability. No amortized claim at c > 1 admits a
residue-class verification either. A transfer, recorded for honest
coverage, not a kill proved here.

**(B, every c in (0, 1]): dead with no chain input.** The
per-window average of an asymptotically linear response converges to its
slope along the committed subsequences and err(x_0(t)) -> 0 drops
(lemma, part 2), so the slope rows return with -delta right-hand
sides. At c = 1: alpha(L3 - 1) <= -delta AND -alpha <= -delta. The
second forces alpha >= delta > 0, whence
alpha(L3 - 1) >= delta(L3 - 1) > 0 > -delta since L3 > 1 —
infeasible for every delta > 0. At c in (0, 1) the same (1 - c, 1)
combinations produce the identical two-row system. Reading B is
strictly stronger per window than what the plain bar already
killed; it dies by slope arithmetic alone.

## 4. The residual corridor (why the fence sits where it does)

Replace C by C(x). The same slope extraction in part 2 is guaranteed
when C(x_0(t)) = o(t) along every forcing family — since
`log2(x_0(t)) = t + O(1)` on those families, this is
C(x_0(t)) = o(log2 x_0(t)) along those families. This condition is
sufficient, not asserted necessary: without it, the unchanged slope
rows do not follow merely from a global growth label on C; some other
argument or subsequence could still force them. Under the displayed
condition every forcing above holds, and the chain kills close
PROVIDED the realized chain length
beats the correction: r*delta <= osc(gamma) + C(x_1) refutes the
candidate only when r*delta exceeds C(x_1)+osc(gamma). The explicit c < 1
power-of-2 construction shrinks exponents geometrically, so it has
r = Theta(log s_1) = Theta(log log x_1). At c = 1 the committed
inventory contains only the seven values r <= 16; its adjacent
bit-length ratios do not prove an asymptotic law, and H_Fa itself
gives no size-versus-length bound. Hence no committed chain theorem
closes the corridor

C(x) = omega(log log x) AND o(log x)

on its whole advertised band. This is a limitation of the present
supply, not an existence claim for a candidate and not an upper
bound on every possible chain. Reading A'' gives
`r*delta - C(x_1) <= R(x_1)-R(x_{r+1})`. Put
`C_R(x_1) = sum_u [beta_u]+ nu2(u(x_1)) + osc(gamma)` and
`S = sum_u [-beta_u]+`. L559's alpha-zero endpoint split gives, when
`S > 0`,
`max_{beta_u<0} nu2(u(x_{r+1}))
 >= (r*delta - C(x_1) - C_R(x_1))/S`;
when `S = 0` it gives only `r*delta <= C(x_1) + C_R(x_1)`.
The depth claim is nonvacuous only on orbits
whose realized chain structure beats both C(x) and C_R(x). For a specified
correction C, the chain route needs starts with
`r*delta - C(x_1) - C_R(x_1) -> +infinity`. On both-ends-shallow
chains C_R is candidate-constant; a supply with r comparable to
bitlen(x_1) would therefore suffice simultaneously for every
`C(x)=o(log x)`. Mere `r=omega(log bitlen(x_1))` is only necessary to
beat any member of the named `C=omega(log bitlen)` band, not sufficient
to close the whole band. The alternative is an atom reading
beyond-budget orbit data, which is value-reading: the wall.
A fence datum, not a kill; this is the door's residual open
corridor, filed as the `correction_corridor` door.
