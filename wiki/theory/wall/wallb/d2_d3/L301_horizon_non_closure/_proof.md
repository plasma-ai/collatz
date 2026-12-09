---
name: theory/wall/wallb/d2_d3/L301_horizon_non_closure/_proof
title: Proof of L301 (the horizon non-closure)
desc: |
  Proof of L301: (i) the four family orbits computed in closed
  form at the horizon window (anchor endpoint at depth exactly 1
  reading LTE data; both jumps absorbed; descent via the
  compound family), (ii) slope rows force alpha = 0 and the
  conditional cone, nonempty by an exhibited point, (iii)
  non-closure via the depth-budget law: no class-realizable
  ray carries the deep jump reads at c = 1.
tags: []
sources: []
created: 2026-07-24T02:20:05Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L301 (the horizon non-closure)

***

Setting as in the statement: T(x) = (3x+1)/2 for odd x, x/2 for even x;
MARF R(x) = alpha log2 x + sum_u beta_u nu2(u(x)) + gamma_{x mod 2^m}
over U_PRIMARY = {x, x+1, x-1, x+3, 3x+1}; horizon schedule
k(x) = bitlen(x) - 1; a certificate (R, delta > 0, n0) must satisfy
R(hop(x)) - R(x) <= -delta for every x >= n0, where hop(x) = T^{k(x)}(x).
Throughout, a "slope row" argument is: if a family's exact window
response is sigma * t + O(1) along a parameter direction t -> infinity
with members eventually above any n0, then delta-validity (response
<= -delta < 0 at every member) forces sigma <= 0.

## Part (i): the four families at the horizon

**ANCHOR x_0 = 2^t - 1** (t >= 2). bitlen(x_0) = t, so k0 = t - 1. By
induction, T^j(x_0) = 3^j 2^{t-j} - 1 for j <= t - 1: each iterate is
odd while the power of 2 is positive, and T(3^j 2^{t-j} - 1) =
(3^{j+1} 2^{t-j} - 2)/2 = 3^{j+1} 2^{t-j-1} - 1. Hence the parity word
is 1^{t-1} and the endpoint is e = 2 * 3^{t-1} - 1. Its climb depth is
nu2(e + 1) = nu2(2 * 3^{t-1}) = 1, exactly. The increments:

- D_{x+1} = nu2(e+1) - nu2(x_0+1) = 1 - t.
- D_{x-1} = nu2(2(3^{t-1} - 1)) - nu2(2(2^{t-1} - 1)) =
  nu2(3^{t-1} - 1) (both outer factors contribute exactly one 2 for
  t >= 2).
- D_{x+3} = nu2(2(3^{t-1} + 1)) - nu2(2(2^{t-1} + 1)) =
  nu2(3^{t-1} + 1) for t >= 3.
- D_{3x+1} = nu2(2(3^t - 1)) - nu2(2(3 * 2^{t-1} - 1)) = nu2(3^t - 1).

The 2-adic orders of 3^j -+ 1 are given by the lifting-the-exponent
closed forms: nu2(3^j - 1) = 1 for j odd and 2 + nu2(j) for j even
(from 3^2 = 1 + 8 and nu2((3^{2u} - 1)) = nu2(3^u - 1) + nu2(3^u + 1));
nu2(3^j + 1) = 2 for j odd and 1 for j even (3 == -1 mod 4). Along the
ladder t = 1 + 2^s the read D_{x-1} = nu2(3^{2^s} - 1) = 2 + s; along
t = 2^s the read D_{3x+1} = nu2(3^{2^s} - 1) = 2 + s. A function of t
taking the value 2 + s at t = 2^s is not affine in t: **the anchor
response is non-affine in t**, and what it reads at the horizon is
post-climb 2-adic order data. (On the 2-adic subsequence t == 3 mod 4
all three LTE reads are the constants (3, 1, 1), which is where the
slope row below is extracted.)

**JUMP_X1 x_0 = 2(2^t - 1)**. bitlen = t + 1, k0 = t; the first step
halves to 2^t - 1 and the remaining t - 1 steps climb as above: word
0 1^{t-1}, the SAME endpoint e = 2 * 3^{t-1} - 1. Now
nu2(x_0 + 1) = nu2(2^{t+1} - 1) = 0, so D_{x+1} = +1, CONSTANT in t.
This is the absorption: under the fixed-template kill the same family
carried D_{x+1} = t - const (the window ended inside the climb, at
depth growing with t); the horizon window rides THROUGH the entire
climb to the depth-1 endpoint, so the deep read never appears. Every
other U_PRIMARY read is likewise constant on t == 3 mod 4 (evidence:
the full increment vector is affine with direction
(4, 4, 0, 0, 0, 0, 0) per t-step of 4 in (k0, o, D)).

**JUMP_X x_0 = 2z, z = (2^{t+1} - 1)/3, t odd** (integrality: 2^{t+1}
== 1 mod 3 iff t + 1 is even). bitlen(x_0) = t + 1, k0 = t. The orbit:
x_0 halves to the odd z, then T(z) = (3z + 1)/2 = 2^t, then t - 2
halvings inside the window: endpoint 4, literally. D_x =
nu2(4) - nu2(x_0) = 2 - 1 = +1, constant; at both ends every other
U_PRIMARY form is odd, so all other reads are 0.

**DESC x_0 = 2^t** rides in k0 = t steps exactly to 1, where the form
u = x - 1 evaluates to 0 and nu2(0) is undefined — outside the MARF
read domain (the template convention pins u(x) away from 0). The
descent role at the horizon is carried by the compound **DESC_CLIMB
x_0 = 2^t(2^{g+1} - 1)**: bitlen = t + g + 1, k0 = t + g; word 0^t 1^g
(t halvings to 2^{g+1} - 1, then the g-step climb), endpoint
2 * 3^g - 1 at depth 1, D_x = nu2(2 * 3^g - 1) - nu2(x_0) = -t. At
fixed g (the evidence pins g = 11, on which the LTE reads are
constants) the response in t is -t(alpha + B0) + O(1): the endpoint is
fixed while log2 x_0 = t + g + O(1) and D_x = -t.

## Part (ii): the forced cone

Each family's exact response is
Delta R = alpha (log2 e - log2 x_0) + sum_u beta_u D_u + Delta gamma,
with Delta gamma bounded (gamma is a finite table on Z/2^m).

- **JUMP_X1 row.** log2 e - log2 x_0 = (t-1) L3 + 1 - log2(2^{t+1}-2)
  = t(L3 - 1) + O(1); every D_u is constant on t == 3 mod 4. Slope:
  alpha(L3 - 1) <= 0 — a PURE alpha row.
- **JUMP_X row.** log2 4 - log2 x_0 = -t + O(1), reads constant.
  Slope: -alpha <= 0.
- Since L3 > 1 (enclosure 84/53 < L3, certified by 2^84 < 3^53), the
  two rows give alpha <= 0 and alpha >= 0: **alpha = 0 is forced.**
- **ANCHOR row** (t == 3 mod 4, alpha = 0): response =
  B1(1 - t) + (constant LTE reads) + Delta gamma = -B1 t + O(1).
  Slope -B1 <= 0: **B1 >= 0.**
- **DESC_CLIMB row** (alpha = 0): response = -B0 t + O(1). Slope
  -B0 <= 0: **B0 >= 0.**
- **LTE ladders, GIVEN B1 = 0** (and alpha = 0): on t = 1 + 2^s the
  anchor response is beta_{x-1}(2 + s) + O(1) (D_{x+3} = 1 and
  D_{3x+1} = 1 there, since t - 1 is even and t is odd); recession in
  s forces **beta_{x-1} <= 0**. On t = 2^s the response is
  beta_{3x+1}(2 + s) + O(1) (D_{x-1} = 1, D_{x+3} = 2): recession
  forces **beta_{3x+1} <= 0**. The conditioning is essential: for
  B1 > 0 the term B1(1 - t) = -B1 2^s dominates every logarithmic
  read and the ladder responses recede to -infinity with no
  constraint on the betas extracted.

The cone {alpha = 0, B1 >= 0, B0 >= 0; beta_{x-1} <= 0,
beta_{3x+1} <= 0 when B1 = 0; gamma arbitrary} is **nonempty**:
(alpha, B0, B1, beta_{x-1}, beta_{3x+1}) = (0, 1, 0, -1, -1) with any
gamma satisfies every row, including the conditional pair.

## Part (iii): non-closure

The fixed-template kill (L167) closes its LP by combining family rows
into a positive combination with strictly negative total response —
and the rows that close the fixed-K cone are the JUMP rows with deep,
t-growing reads (D_{x+1} = t - const), consumed as class-realizable
recession rays: affine families whose full increment profiles align
across scales, guaranteed by residue classes.

At the horizon no such ray exists. The depth-budget law (L199): the
map sending a residue class mod 2^{k+d} to (its length-k parity word,
its endpoint class mod 2^d) is a bijection, so a residue class mod 2^b
that guarantees a length-k word AND an endpoint class mod 2^d requires
b >= k + d. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) A family of starts inside [2^{n-1}, 2^n) has at most n - 1
free bits below its leading bit, while the horizon window is
k0 = n - 1: the window word alone exhausts the entire pinnable budget,
and NO residue class guarantees endpoint depth d >= 1 on top of it.
Deep-ending horizon windows therefore exist only sporadically, with
uncontrolled mixed words — never realized by a family's residue
structure. (Exhaustive small-scale censuses in the evidence show the
sporadic population directly, with frequencies consistent with the
2^{n-1-d} heuristic.) The jump family itself cannot supply deep ends:
its window spans its entire climb, and the class members
x_0 = 2(2^t(2w + 1) - 1) with w >= 1 (JUMP_X1 above is w = 0) exit into
the unpinned tail where depth is no longer family-forced.

Meanwhile the coupled per-K sweep (L198) survives at every traversed
K — each K is met once, at the shallow edge t = K + 1, where the
coupled constraints are satisfiable inside the forced cone — and the
+k(L3 - 1) climb gain that powers the fixed-K kill is paid at the
horizon by zeroing its coefficient: alpha = 0 prices the Archimedean
atom alpha log2 x out of the class, so order information survives
only in the window length itself and in the nu2 atoms. With the deep
jump rows class-unrealizable and alpha = 0 forced, no positive
combination of class-realizable rows reproduces the kill's closure:
the necessary-conditions cone of part (ii) is nonempty and stays
nonempty. **The bar passes, scoped to the committed class-family kill
structure.**

## What this does and does not say

It says: L167's mechanism does not extend to the horizon through the
objects it consumes. It does not say: some horizon certificate is
valid. Validity is a statement over ALL x >= n0, not over registered
families, and it resolved NEGATIVE only conditionally — with
alpha = 0 forced, R is a pure 2-adic/congruence functional,
per-window validity telescopes along hop chains (the chain ledger,
first filed as the refuted
[[theory/wall/wallb/d2_d3/L246_chain_ledger/_index|L246]] and carried by its
successor
[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_index|L559]]), and
both-ends-shallow chains of every length would kill every candidate;
[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]] proves that
kill only on its open chain-supply hypothesis H_Fa. The non-closure
statement above is unaffected: what is conditionally dead is the
candidate class, by a new mechanism, not L167's.
