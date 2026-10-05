---
name: theory/wall/drift/L259_packing_consumption_cadence/_proof
desc: |
  Proof of L259 (packing consumption at the corrected cadence):
  (i) by one-line telescoping of y_{j+1} = y_j + 1/(3 R_j) under
  L63's cap; (ii) by lower-summing j^{-5/6} against the budget;
  (iii)-(iv) by exact rational stretch sums and the geometric
  identity behind g(lambda), with per-term 6th-power brackets;
  (v) by distinct-value counting. Order/positivity atoms only.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/drift/L259_packing_consumption_cadence/_proof

[[theory/wall/drift/L259_packing_consumption_cadence/_index|..]]

***

Notation as in the statement. Every inequality below is an order or
positivity fact about exact rationals; the finite verifications are
carried by the
[[theory/wall/drift/L259_packing_consumption_cadence/evidence/_index|machine
evidence]].

## (i) Reciprocal-R ledger

One Syracuse block sends x_j to x_{j+1} = (3 x_j + 1)/2^{e_{j+1}}
with e_{j+1} = v_2(3 x_j + 1) and S_{j+1} = S_j + e_{j+1}. Then

y_{j+1} = x_{j+1} 2^{S_{j+1}}/3^{j+1} = (3 x_j + 1) 2^{S_j}/3^{j+1}
= y_j + (1/3) 2^{S_j}/3^j = y_j + 1/(3 R_j),

an exact rational identity (L92 terrain, re-derived). Telescoping
from y_0 = x_0 gives sum_{j<p} 1/R_j = 3 (y_p - x_0) =
3 x_0 (P_p - 1) with P_p = y_p/x_0, which is exactly
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]]'s packing product on
the Syracuse side (every block step is odd). On a divergent positive
orbit the values are distinct (a repeat closes a cycle; L29
terrain), so L63(ii) with k_p = p gives P_p <= e^{1/2} p^{1/6} and
the ledger display follows. The dwell-count consequence is
immediate: each step with R_j <= 6^V contributes at least 6^{-V} to
the reciprocal mass, so 6^{-V} #{j < p : R_j <= 6^V} <=
sum_{j<p} 1/R_j. QED (i).

## (ii) Path-cap floor

Suppose R_j <= (A/x_0) j^{5/6} for all j in [j_0, p). Termwise,
1/R_j >= (x_0/A) j^{-5/6}, so the reciprocal mass is at least
(x_0/A) sum_{j_0 <= j < p} j^{-5/6}. The partial sums of j^{-5/6}
grow like 6 p^{1/6} (integral comparison; the machine legs use
certified fixed-point LOWER sums with the incremental integer
sixth-root m_j = min{n : n^6 >= j^5}, never the asymptotic), while
the budget from (i) is 3 x_0 (e^{1/2} p^{1/6} - 1) <
3 x_0 ((1649/1000) p^{1/6} - 1) (upper e-enclosure — the direction
that certifies a violation). For A < 2000/1649 the consumption
coefficient 6/A exceeds 3 e^{1/2} eventually, and the certified
lower sums locate an explicit first p*(A, j_0) where consumption
strictly exceeds budget: any divergent orbit riding the cap on
[j_0, p*) is contradicted. The threshold identity is exact
arithmetic: 2000 * 4947 = 6 * 1000 * 1649, so 2000/1649 =
6 (1000/4947) — the floor sits exactly six times above the demand
coefficient, the factor 6 = 1/(1 - 5/6) being the demand exponent's
own constant. The stated kill instances (A = 1000/4947 at p* = 2
and 225; A = 9/10 at p* = 73 and 84372, with the cover certificate
6^5 1000^6 10^6 < 4947^6 9^6 for 6^{5/6}/c < 9/10) are exhibited by
the machine legs. QED (ii).

## (iii) Band exclusion at the standing peaks

The at-or-below-standing-peak reading asserts R_j <= 2^{u_m}/x_0 on
the stretch (q_m, q_{m+1}]. Each such stretch has 5 q_m steps
(q_{m+1} - q_m = 5 q_m), each contributing >= x_0/2^{u_m} to the
reciprocal mass, so the mass through mark M is at least
x_0 sum_{m<M} 5 q_m / 2^{u_m} (minus one endpoint term, dropped in
the certified form). Against the budget 3 x_0 ((1649/1000)
q_M^{1/6} - 1), the exact rational stretch sums fire at M* = 2 and
at every M in [2, 60]: the reading over-consumes the packing budget
almost immediately, and realizations of the schedule must overshoot
its standing peaks. Two marks ahead (band top 2^{u_{m+1}} on the
same stretch) the same sums do not fire at any M <= 60, and the
verdict is asymptotic, not a horizon artifact: two-ahead lifts the
band by a further factor 6^{5/6} over one-ahead, and 6^{5/6} >
445/100 > 326/100 > g(6) by the per-term brackets of (iv). QED
(iii).

## (iv) Overshoot norm and the cadence comparison

Generalize: marks spaced by factor lambda, dwell at Lambda x (the
demand at stretch start). Stretch m contributes about
(lambda - 1) q_m / (Lambda q_m^{5/6} / const) to the reciprocal
mass; summing the geometric series and comparing to the budget's
p^{1/6} growth, the over-consumption factor is lambda^{5/6}
g(lambda)/Lambda with g(lambda) = sum_{i=0..5} lambda^{-i/6} —
exactly the geometric identity lambda - 1 = (lambda^{1/6} - 1)
(lambda^{5/6} + lambda^{4/6} + ... + 1), verified in polynomial
form (s^6 - 1) = (s - 1)(s^5 + s^4 + s^3 + s^2 + s + 1). The
one-mark-ahead cadence has Lambda = r lambda^{5/6} with r in [1, 2)
(bit-rounding of the depth), so the factor is g(lambda)/r > 1
whenever g(lambda) > 2 — true at both lambda = 6 and lambda = 10:
the one-decade-ahead band also fires, at its own explicit K* = 2 on
the decade staircase (marks p_k = p_0 10^k, p_0 = max{p : p^5 <=
(2^30 c)^6}, depths v_k = min{v : (2^v c)^6 >= p_{k+1}^5}). The
exclusion is stretch-resolved, not a spacing threshold — a draft
form of this claim asserted a spacing threshold near 6^{6/5}, and
the decade computation refutes it; the band calculus above is the
corrected form. What IS cadence-sensitive is the forced overshoot
factor g(lambda), strictly decreasing in lambda: the certified
brackets are, per term as integer 6th-power comparisons, 6^{-i/6} >
74/100, 55/100, 40/100, 30/100, 22/100 (i = 1..5, sum > 2, so
g(6) > 3) and 10^{-i/6} < 69/100, 47/100, 32/100, 22/100, 15/100
(sum < 2, so g(10) < 3). Hence g(6) > 3 > g(10): packing binds
strictly tighter at the factor-6 cadence, in the overshoot norm.
Two marks ahead has Lambda >= lambda^{10/6}, and lambda^{5/6} >
g(lambda) certified at lambda = 6 (the 445/100 vs 326/100 brackets)
makes that reading safe asymptotically, consistent with (iii)'s
not-fired sweep. QED (iv).

## (v) Division of labor

Value space belongs to counting: distinct odd values <= X number at
most (X + 1)/2, so a value-band peak-dwell reading (x_j <= 2^{u_m}
through a stretch of 5 q_m steps) dies at every mark m <= 60 by the
integer comparison 10 q_m > 2^{u_m} + 1 — packing adds nothing
there. Moreover the smallest-odds harmonic bound sum_{j<p} 1/x_j <=
sum_{i<p} 1/(2i + 1) is strictly tighter than the packing shadow
3 (e^{1/2} p^{1/6} - 1) at every tested p in {10, 100, 10^4, 10^6}
(certified two-sided: fixed-point upper sums for the odd harmonic
against the lower packing value via e^{1/2} > 1648/1000,
certificate 1648^2 = 2715904 < 2718281). R-space belongs to
packing: an R-band constrains no values (unboundedly many distinct
values fit), so counting is silent — the exhibit is a real orbit's
R <= 1 dwell set of 12 steps, all values distinct, spanning a
factor > 100 — while the ledger (i) bounds every such set. All of
the claim's new exclusions are R-space objects. QED (v).
