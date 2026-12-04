---
name: theory/g2_divergence/L4584_four_row_actual_beat_bound/_proof
title: "Proof: A complete four-row actual-clock beat bound"
desc: "Four exact vector correlations cover every clock sector and interval offset for two adjacent near-return pairs."
tags: []
sources: []
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T16:40:00Z
---

# Proof: A complete four-row actual-clock beat bound

***

The special support S={0,1,d,d+1}, with integer d>1, alpha=3^k/2^d=1+delta, can use short
beat correlations instead of averaging twenty complete beat periods.
For 0<delta<=1/20000 put

    U=6 ceil(1/(81 delta)).

Put rho=log_3(2), epsilon=log_3(1+delta), and let c_6 be the six-digit
parity code. Write H_ab(t)=c_6(a t) XOR c_6(b t). Since d rho=k-epsilon, the four
sector boundaries are 0, rho-epsilon, rho, 1-epsilon, 1. The exact carriers
after u=L0 v are:

| Sector | L0 | F | G |
| --- | --- | --- | --- |
| (0,rho-epsilon) | 2 | H_23 | H_23 |
| (rho-epsilon,rho) | 2 | H_23 | H_21 |
| (rho,1-epsilon) | 2 | H_21 | H_21 |
| (1-epsilon,1) | 6 | H_63 | H_23 |

In each case the actual event is F(v)=G((1+delta)v). The fast width U/L0
is an integer. Complete code vectors on the 4374-cell grid give:

| F,G | J_G | Base beat width | Exact maximum correlation average |
| --- | --- | --- | --- |
| H_23,H_23 | 2914 | 1/27 | 2017/39366 |
| H_23,H_21 | 728 | 1/27 | 4053295/144551952 |
| H_21,H_21 | 728 | 1/27 | 3317/26244 |
| H_63,H_23 | 2914 | 1/81 | 780365/35901792 |

Rounding U increases the correlation average above its base-width maximum
by at most 81 delta: the added length is <3delta in the first three rows,
and <delta in the last, and C<=1. Adding (BC) gives row bound

    base maximum + (81+3J_G/2) delta.

At delta<=1/20000 the largest of these four bounds is

    beta4=26949679/98415000 <1/3.

Thus DM holds for every offset and every sector of this family. There are
four sectors, so H>=40U gives phase mass
less than beta4+1/10<2/5. For delta<=1/100000 the sharper common bound is
90621053/656100000<1/4.

The checker verifies every cyclic correlation, every maximizing interval
candidate and the exact sector comparisons. At d=1054,k=665 it additionally
replays the local actual clock at two complete offset states on all four
sectors, paying the actual delta. At d=50508,k=31867 it verifies the actual
integer near-return and the full U,H prices. This is not an isolated Fourier
direction or an unpaid torus comparison; the two connected integer relations
within the clusters are included in the complete vector correlations.

This sharpened family and the general two-cluster theorem are compatible:
the former obtains better constants for four rows, the latter permits
unbounded support. Neither covers arbitrary support or supplies S2.

The comparison (BC) is proved in [[theory/g2_divergence/L4583_paid_two_cluster_clock_bound/_index|the paid two-cluster argument]]. The complete-correlation reduction is also given there.
