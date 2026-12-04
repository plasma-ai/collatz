---
name: theory/models_computation/unit_return_trace/L8162_local_range_cycle_exclusion/_proof
title: "A restricted local-range extension at slowly growing global range \u2014 proof"
desc: "Exact argument, finite certificates, and scope."
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# A restricted local-range extension at slowly growing global range — proof

***

[[theory/models_computation/unit_return_trace/L8155_cyclic_height_ceiling/_index|The height ceiling makes all r length-L0 factors distinct]].
[[theory/models_computation/unit_return_trace/L8156_minimum_split_count/_index|The minimum-split block bound counts the permitted local factors]].
Write L=1200 and M=M(L,21/20). Exact powers in the retained certificate give

    gamma=log_3(M)/L < 673/20000,
    M<10^20,
    (293/10)*(673/20000)<493/500,
    261^673<2^20000,
    10^293<3^620.

Since Delta<=15 log_2(r), put t=log_10(r) and obtain
L0<62t+6 and 3^L0<261*r^(293/10). The maximum confined count M(j)
for j<L is at most M: each confined path in a strip of width at least
one can be extended, so these maxima are nondecreasing. Therefore

    N(L0,21/20) <= 2(L0+1) M^floor(L0/L) M(L0 mod L)
                < 4(62t+7)*10^20*r^(493/500).

At t=2000 the prefactor is less than 10^28=r^(7/500).
For larger t, log of the prefactor has derivative at most 1/t,
whereas log(r^(7/500)) has derivative (7/500)ln(10)>1/2000.
Thus N(L0,21/20)<r on the whole stated range, contradicting distinctness.
The local range is a direct hypothesis, so no use of L0<=r is needed.

## Exact first instance of the larger local class

Define r=20000, A=31700 and

    P_j=floor((Aj-4 min(j,r-j))/r),
    a_j=P_(j+1)-P_j, 0<=j<r.

The evidence proves primitivity, total exponent A and positive phases,
with min x>5025 and gcd(C_0,D)=5. Its original-input denominator is D/5.
Its global cyclic range is between 3/2 and 4, while every factor of
length at most 200 has range below 21/20. To see the local estimate,
write W_j=-(epsilon/r)j+(4/r)min(j,r-j)+theta_j, 0<=theta_j<1.
The non-rounding part changes by at most 5/20000 per step because
0<epsilon=A-r log_2(3)<1. Over 200 steps this is at most 1/20,
and the rounding difference is strictly below one. The formula extends
cyclically with drift -epsilon. Exact powers also give L0<=200.
The wider local class is therefore nonempty among rational profiles.
This example's r is below the theorem's cutoff and is not an integer cycle.

The same block does not certify a global coefficient 24: its required
rate test fails by the exact inequality M^383>3^12000. This is a limitation
of the displayed certificate, not an impossibility theorem for stronger
local or arithmetic estimates.
