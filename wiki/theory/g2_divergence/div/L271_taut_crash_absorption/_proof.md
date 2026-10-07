---
name: theory/g2_divergence/div/L271_taut_crash_absorption/_proof
title: Proof of L271 (taut-crash absorption / depth-uniform slack floor)
desc: |
  Complete self-contained proof of L271: 2-adic inversion for the
  crash tables (i), the one-step pullback for absorption (ii),
  tail-closure for the depth-uniform slack floor (iii), the witness
  computation for the c = -1 falsification (iv), plus Corollary B
  (cycle pricing, control stratum) and Corollary C (depth-indexed
  floor comparison; kept content = LP row R3).
tags: []
sources: []
created: 2026-07-23T22:27:12Z
updated: 2026-10-07T19:37:53Z
---

# Proof of L271 (taut-crash absorption / depth-uniform slack floor)

***

## Conventions

T_c(n) = (3n + c)/2^{v2(3n+c)} on odd n > 0, c in {+1, -1};
T = T_{+1}; v2 is the 2-adic valuation. D = v2(3n + c) is the **pole
depth** of the odd step at n; a step with D = 1 is a **climb**, with
D >= 2 a **crash**; the **crash image** (3n + c)/2^D is the next odd
iterate T_c(n). An orbit **reaches 1** if some T_c-iterate equals 1;
otherwise it is **basin-avoiding**. V >= 1 is a **certified basin
bound at c** if every odd u with 1 <= u <= V reaches 1 under T_c.

## Part (i): crash tables, all D

Fix D >= 1 and c in {+1, -1}. For odd n, v2(3n + c) = D holds
exactly when 3n + c = 2^D mod 2^{D+1}: the congruence mod 2^D says
the valuation is at least D, and the exclusion of 0 mod 2^{D+1} says
it is exactly D. Since 3 is invertible mod 2^{D+1}, that single
congruence has the single solution class

n = (2^D - c) * 3^{-1} =: n_D (mod 2^{D+1}),

and every member of the class is odd automatically: 3n + c = 2^D mod
2^{D+1} with D >= 1 forces 3n + c even, hence 3n odd. Take n_D to be
the least positive member, so 1 <= n_D <= 2^{D+1} - 1. For the
members n = n_D + m 2^{D+1} with m >= 0,

(3n + c)/2^D = (3 n_D + c)/2^D + 6m = kappa_D + 6m,

visibly a bijection from m >= 0 onto the AP kappa_D + 6 Z_{>=0}.

It remains to pin kappa_D. It is odd, by exactness of the depth (an
even kappa_D would mean v2(3 n_D + c) > D). It is positive, and

0 < kappa_D = (3 n_D + c)/2^D <= (3(2^{D+1} - 1) + c)/2^D
= 6 - (3 - c)/2^D < 6.

Modulo 3: kappa_D 2^D = 3 n_D + c = c (mod 3), so kappa_D = c 2^{-D}
= c 2^D (mod 3) (as 2^2 = 1 mod 3), which is nonzero mod 3. A
positive odd integer < 6 and nonzero mod 3 lies in {1, 5} literally.
The mod-3 value fixes which: 1 = 1 and 5 = 2 (mod 3). At c = +1, D
odd gives kappa_D = 2 mod 3, i.e. kappa_D = 5, and D even gives
1 mod 3, i.e. kappa_D = 1. Negating c negates the mod-3 value, so at
c = -1 the assignment anti-aligns: kappa_D = 1 for D odd, 5 for D
even. (Machine confirmation for D <= 60, both signs, exhaustive over
full periods for D <= 14: `evidence/main.py`.)

## Part (ii): absorption at c = +1

Let V be a certified basin bound at c = +1, n odd with
D = v2(3n + 1) and (3n + 1)/2^D <= V. The crash image (3n + 1)/2^D
IS the next odd iterate T(n). Since T(n) <= V and T(n) is odd and
positive, T(n) reaches 1 by the definition of a certified basin
bound; hence so does n. (The certification itself is grounded by
strong induction on the sweep content: every odd 3 <= u <= V has a
T-iterate < u, and T(1) = 1.)

## Part (iii): depth-uniform slack floor

Suppose n lies on a basin-avoiding T-orbit at c = +1. Then T(n) lies
on one too: a tail of a basin-avoiding orbit avoids 1. By the
contrapositive of (ii), T(n) = (3n + 1)/2^D > V, i.e.

3n + 1 > V * 2^D at D = v2(3n + 1).

In integers this is 3n + 1 >= V 2^D + 1, i.e. 3n >= V 2^D, so the
correction factor obeys 0 < 1/(3n) <= 1/(V 2^D). The cell-offset
form: writing T(n) = kappa_D + 6m by (i), T(n) > V iff
m > (V - kappa_D)/6. The floor holds at the pole depth of EVERY odd
element of the orbit -- "depth-uniform" -- because the argument
applies to each element separately. QED (iii).

## Part (iv): twin falsification

Part (i) never used the sign of c beyond its value mod 3, so it
holds verbatim at c = -1 with the anti-aligned closed form already
proved. The falsification of (ii) at c = -1 is by witness: n = 7 is
the least member of the exact depth-2 class at c = -1 (the class
7 mod 8, offset m = 0), its crash image is (3*7 - 1)/2^2 = 5, and
T_{-1}(5) = 14/2 = 7, so {5, 7} is a T_{-1}-cycle and the orbit of 5
is {5, 7, 5, 7, ...}, never 1. So for every V >= 5 the absorption
hypothesis "crash image <= V" is satisfied at n = 7 with the
conclusion false. Meanwhile V_- = 3 is certified -- T_{-1}(1) = 1
and T_{-1}(3) = 8/8 = 1, so both odd u <= 3 reach 1 -- and maximal
among odd bounds, since 5 fails (V = 4 certifies the same odd set
{1, 3}; every V >= 5 fails). The depth-1 taut visitor at c = -1 is n = 1 with
image 1, the trivial twin cycle: the taut cells at c = -1 ARE the
twin cycles, while at c = +1 the taut images 1 and 5 both reach 1
(3*5 + 1 = 2^4). The sign enters as realized forward fate, never as
a label. QED.

## Corollary B (cycle pricing -- CONTROL stratum; Eliahou-type)

Let x_1, ..., x_r be the odd values of a T_c-cycle with depths
D_j = v2(3 x_j + c) and E = sum_j D_j. Multiplying the step
identities x_{j+1} 2^{D_j} = 3 x_j + c around the cycle and dividing
by prod_j x_j:

2^E / 3^r = prod_j (1 + c/(3 x_j)) (exact, in Q).

At c = +1 every factor is > 1, so 2^E > 3^r; if moreover the cycle
is nontrivial (hence basin-avoiding) and V is a certified basin
bound, part (iii) bounds each factor:

1 < 2^E / 3^r <= prod_j (1 + 1/(V 2^{D_j})).

At c = -1 every factor is < 1, so 2^E < 3^r -- the per-step
correction log(1 + c/(3x)) is STRICTLY SIGNED by c, the one
strictly-sign-consuming analytic row of the LP program. Control
points, exact: the (5, 7) twin cycle satisfies
2^3/3^2 = (1 - 1/15)(1 - 1/21) = 8/9 < 1 with depth multiset
{1, 2}; the trivial c = +1 cycle {1} satisfies 2^2/3 = 1 + 1/3 > 1.

**Honesty flag.** This inequality chain is the known
verification-floor-to-cycle-bound pipeline (Eliahou-type,
literature). It is the LP program's cycle-stratum
control/calibration; no novelty is claimed for it.

## Corollary C (depth-indexed floor; kept content = LP row R3)

Every odd element of a basin-avoiding orbit at c = +1 exceeds V
(immediate from the basin definition), AND at its own depth
D = v2(3n + 1) satisfies n >= floor((V 2^D - 1)/3) + 1 (the integer
form of (iii)). Exact comparison at V = 2^32: at D = 1 the
depth-indexed floor is 2863311531, strictly WEAKER than the trivial
floor V + 1 = 4294967297; at D = 2 it is 5726623062, strictly
STRONGER, with exact margin 5726623062 - 4294967297 = 1431655765;
and it strengthens further with D. The honest combined row is
max(V + 1, floor_D). The content this corpus keeps from the
comparison is exactly the depth-indexed slack floor
3n + 1 > V 2^D at pole depths D >= 2, as LP row R3, and nothing
more: conjunctions of (iii) with the mu tables and with the d1
valuation ladder were examined and found non-strengthening (the
domain-disjointness and entailment record is in the claim index's
standing prose).
