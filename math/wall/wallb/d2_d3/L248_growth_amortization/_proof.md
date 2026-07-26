---
name: wall/wallb/d2_d3/L248_growth_amortization/_proof
desc: |
  Proof that growth-tied amortization fails: the scoping lemma,
  the slope-survival lemma (constants and vanishing errors drop
  out of slope extraction; the degraded weak cones force
  alpha = 0 at c = 1 and the triple zero at c < 1), the four
  quadrant kills, and the location of the residual A'' corridor.
created: 2026-07-24T03:00:00Z
updated: 2026-07-24T21:55:27Z
---

# wall/wallb/d2_d3/L248_growth_amortization/_proof

[[wall/wallb/d2_d3/L248_growth_amortization/_index|..]]

***

Setting and notation as on the claim page and
[[wall/wallb/d2_d3/L246_chain_ledger/_index|L246]]: q = 3, map T,
MARF R over (m, U_PRIMARY), schedules k(x) = floor(c log2 x) for
c in (0, 1], hop(x) = T^{k(x)}(x). This cannot work, and the reason
is structural: amortization only shifts constants, while every
forcing the door's program committed is a slope argument.

## 1. The scoping lemma

Unscoped multi-hop readings are ill-posed. Take x = 2^200: the
horizon window has k = 200 and T^200(2^200) = 1, so hop(2^200) = 1
in one hop. At the endpoint the read u = x - 1 is nu2(0), which is
outside the MARF read domain (the fixed-template class pins u(x)
away from 0, L167), and 1 lies below every admissible n0. If one
instead extends R below n0 by fiat, the orbit's {1, 2}-cycle tail
makes (R(hop^r(x)) - R(x))/r tend to 0, violating
<= -delta + C/r for every r > C/delta. Powers of 2 exceed every n0,
so the unscoped class is empty at every alpha. All readings below
are therefore scoped: reading A quantifies only over r whose
intermediate hops stay >= n0, and the chains used in the kills stay
above n0 throughout.

## 2. The slope-survival lemma

Let a family's per-window response be a*t + b + o(1) along its
committed t-subsequence (all four families of the door's admission
bar have this form; the o(1) terms are the exact rational
corrections, bounded adversely by the elementary log bounds).

- Under reading A, "response(t) <= -delta + C for all t" forces
  a <= 0: divide by t and let t grow — the additive constants
  (C included) and the o(1) vanish. Constants never enter slope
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

- **c = 1.** The alpha-forcing rows of
  [[wall/wallb/d2_d3/L301_horizon_non_closure/_index|L301]] are pure
  slope rows — alpha(L3 - 1) <= 0 from the jump family riding to
  the shared endpoint, -alpha <= 0 from the jump-to-4 family — so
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

**(A, c = 1): dead.** With alpha = 0 forced, apply the multi-hop
inequality ONCE at a chain start x_1 of a hop chain with both ends
== 2 mod 4 (no telescoping needed — hop^r(x_1) = x_{r+1} along the
chain, intermediates >= n0 as scoped):
r*delta - C <= R(x_1) - R(x_{r+1}). Both ends shallow makes the
R-difference exactly the gamma end-difference <= osc(gamma) (the
beta-free shallow form, L246). So r*delta <= osc(gamma) + C. The
committed chains ([[wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]],
r up to 16) pin delta <= (osc(gamma) + C)/16, and the backward
construction supplies chains at every (n0, r) — L247's fence F-a
inherited verbatim — leaving no delta > 0 at all.

**(A, c in (0, 1)): dead, fence-free.** With alpha = B0 = B1 = 0
forced, use POWER-OF-2 CHAINS: on x = 2^s the schedule is exact
(log2(2^s) = s, k = floor(cs)) and T applies floor(cs) halvings, so
hop_c(2^s) = 2^(s - floor(cs)) — the whole chain stays powers of 2,
exponents s_{i+1} = s_i - floor(c*s_i) shrinking geometrically. For
every (n0, r) an explicit start exponent keeps r iterates above
log2(n0): no landing analysis, no z-ladder, no F-a analogue (the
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
per-window average of an affine-in-t response converges to its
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

Replace C by C(x). Slope extraction (part 2) survives iff
C(x_0(t)) = o(t) along the families — since x_0 ~ 2^t, the boundary
function is o(log2 x). Below that boundary every forcing above
holds, and the chain kills close PROVIDED the realized chain length
beats the correction: r*delta <= osc(gamma) + C(x_1) refutes the
candidate only when r outruns C(x_1). But the committed families
realize r = Theta(log bitlen(x_1)) only — the backward chains
multiply bitlen by ~1.45 per stage (committed pairs (1, 85) up to
(16, 28836)), and the power-of-2 chains shrink exponents
geometrically, so r ~ log s_1. Hence the corridor

C(x) = omega(log log x) AND o(log x)

is not closed by the committed exhibits: a candidate whose
correction budget grows in that band keeps its cone forced (alpha
zeroed, or the triple zero) yet evades every committed chain. Its
surviving content is thin — by the hop-funneling corollary (L246)
the depth growth it asserts on n0-high orbits weakens to
>= (r*delta - C(x))/sum_u [-beta_u]+, nonvacuous only on orbits
whose realized chain structure beats C(x). Closing the corridor
needs both-ends-shallow chains of length omega(log bitlen) — the
constructive twin of L301's sporadic-front fence — or an atom
reading beyond-budget orbit data, which is value-reading: the wall.
A fence datum, not a kill; this is the door's residual open
corridor, filed as the `correction_corridor` door.
