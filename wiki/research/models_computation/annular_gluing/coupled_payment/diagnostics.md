---
name: research/models_computation/annular_gluing/coupled_payment/diagnostics
title: "Payment obstructions and surviving repairs"
desc: "Exact failures of fixed-window, clock-price, rounding and reset payments, with their valid bounds and the remaining net-solvency question."
tags: []
sources: []
created: 2026-10-28T02:33:48Z
updated: 2026-10-28T02:33:48Z
---

# Payment obstructions and surviving repairs

***

Use x_t=2^A_t/3^t, S_t=x_t*n_t, G_t=t+8(j(n_t)-j(m)) on one actual
positive odd original m. S_(t+1)-S_t=x_t/3. The
[[research/models_computation/annular_gluing/coupled_payment/_index|conditional sketch]] uses this data throughout.

## Fixed window and unbounded raw assets

The all-window signed-debit bound 2*3^K0+K0, K0=bit_length(m)+3, is false
at original 6631675; [[theory/models_computation/annular_gluing/L9286_fixed_window_escrow/_index|L9286]] retains the exact
witness. Its first compatibility window remains valid.

Every positive odd center compatible through t requires M>=2^(A_t+1) and
has n_t+c_t>=2*3^t. These lower bounds obstruct a ledger that charges every
new raw bit or raw terminal asset from a fixed bit allowance. They do not
exclude a net reserve with matched exchange liabilities. Pair resultants
are identities among the same source data and cannot be booked as new
income. A signed mismatch alone is not a nonnegative payment.

## Finite real mass does not price the clock

If a real budget R bounds S_t and x_t>=delta>0 on every prefix, then
t<=3(R-m)/delta and n_t<=R/delta. The proposed R=4m/3, delta=1/m fails
its second premise already on m=27, t=26, n_t=1079, A_t=36:

\[
27\cdot2^{36}=1855425871872
 <2541865828329=3^{26}.
\]

This refutes that clock price, not the separate bound S_t<=4m/3.
The general bound x_t>=(2/3)^t has a summable right side and cannot pay
one unit per time.

There is a valid weak growth estimate when the preterminal states are
distinct. For odd n>=3,

\[
(3n)^6(n+1)-(3n+1)^6(n-1)
=243n^5+675n^4+405n^3+117n^2+17n+1>0.
\]

Consequently (1+1/(3n))^6<(n+1)/(n-1). Sorting t distinct odd states
above 1 and telescoping gives S_t^6<=m^6(t+1). If they are all at least
an odd h, the multiplier improves to (h+2t-1)/(h-1). These estimates
assume distinctness; they are not a cycle exclusion or a bound on t.

## Rounded real centers have the wrong payment signs

Fix R=4m/3 while S_t<R and put theta_t=(R-S_t)/x_t. Let c_t be the
least positive odd integer at least theta_t, rho_t=c_t-theta_t in [0,2),
and E_t=x_t*rho_t. These are defect-tolerant labels, not native compatible
centers. For e_t=2^a_t*c_(t+1)-(3c_t-1), direct substitution gives

\[
E_{t+1}-E_t=x_te_t/3,\qquad
\sum_{t<T}|E_{t+1}-E_t|
 \le 12(S_T-m)+2x_T-2.
\]

The variation bound follows from 0<=E_t<2x_t and
sum_(t<T)x_t=3(S_T-m); it applies only while theta_t>0.
On the actual orbit of 27, the return 41 to 31 at t=1 has signed debit
197 and E_1-E_2=-4/3. The return 161 to 121 at t=6 has debit 3 and
E_7-E_6=-256/2187. Thus neither orientation, even multiplied by any
nonnegative original-dependent coefficient, pays all positive returns.

For the 3n-1 cycle through 5, x contracts by 8/9 per lap and its sum
over all steps is 15; the corresponding variation bound is at most 58.
The cycle through 17 similarly gives a bound 202. Finite weighted
variation cannot pay indefinitely repeated unit costs, and it does not
bound the unweighted terminal center.

## A rounded greedy reserve and its exact improvement

An alternative label h_0=9m chooses h_(t+1) as the largest odd integer
satisfying

\[
2^{A_{t+1}}h_{t+1}
\le (3h_t-1)2^{A_t}-3^{t+1}g_t,\qquad
g_t=1+8(j(n_{t+1})-j(n_t)).
\]

If h_(t+1)<1 the construction fails. Otherwise, with
e_t=2^a_t*h_(t+1)-(3h_t-1),
epsilon_t=-x_te_t/3-g_t is in [0,2x_(t+1)).
The reserve x_t(n_t+h_t) loses g_t+epsilon_t exactly, so its height
correction decreases by 1+epsilon_t.

For t>=1 the accumulated rounding loss is less than
6(S_t-m)+2x_t-2. Hence

\[
G_t+7S_t+3x_t\le16m+2 \tag{J}
\]

is sufficient for positivity: before a putative first failure it makes the
next odd label at least 1. The evidence checks the greedy recurrence and J
on every odd 3<=m<65536 (32767 originals, maximum 125 odd steps).
This finite check does not prove either universal statement.

Removing the rounding loss gives the sharper proposed net reserve
H_t=10m-G_t, with sole feasibility condition G_t+S_t+x_t<=10m.
J implies this condition: for t>=1, 6(S_t-m)+2x_t-2>0, and t=0 is
immediate. The native-center lift and integer liabilities of
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]] realize this reserve without
pretending the rational surplus H_t/x_t-n_t is itself a native center.
Its global solvency, [[theory/models_computation/annular_gluing/L9285_uniform_original_solvency/_index|L9285]], remains open.

## Reset and interruption failures

For B(m)=10m+8j(m), the proposed first-descent transfer
B(m)>=t+B(n_t) is false: 63 first reaches 61 in 34 odd steps, but
B(63)=670<684=34+B(61). The valuation word is retained in the evidence.
The correct original residual H at 61 is 596. Continuing with that residual
passes the exact excursion test; giving 61 its nominal new bank double
spends the original allowance.

The six disjoint mixed blocks on original 27 begin at times 0,5,7,9,11,15,
with initial values 27,107,121,137,155,395 and final values
31,121,137,155,175,445. They disprove a cumulative coupon
m+7>=2^(number of such blocks), since 34<64. This leaves consecutive-word
source inequalities and the whole-orbit net reserve unrefuted.

## Control failures

All entries use exact native trajectories. The table records first failed
actual net solvency, the first greedy step whose proposed next label is
nonpositive, and the first failed excursion continuation.

| Map and original | D after one lap | Net solvency fails at t | Greedy transition fails | EC fails at t |
| --- | --- | --- | --- | --- |
| 3n-1, 5 | 4 | 50 | 35 to 36 | 41 |
| 3n-1, 17 | 2224 | 153 | 117 to 118 | 146 |
| 5n+1, 13 | -36 | 83 | 55 to 56 | 74 |
| 5n+1, 17 | -48 | 118 | 69 to 70 | 110 |

The accounting identities survive these controls. Their required positive
bank supplier does not. The proofs for positive mixed-period sources use
dm+C>0; for the native-minus cycle through 5, d=1,C=-5 and dm+C=0.
The native-five cycle periods instead have p<q. These facts delimit the
positive-integral arguments without treating a finite control test as proof
of the missing universal supplier.
