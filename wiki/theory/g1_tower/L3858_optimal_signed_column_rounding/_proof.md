---
name: theory/g1_tower/L3858_optimal_signed_column_rounding/_proof
desc: Proof and exact scope of L3858.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# theory/g1_tower/L3858_optimal_signed_column_rounding/_proof

The [[theory/g1_tower/L3858_optimal_signed_column_rounding/_index|claim card]] states the complete hypotheses and standing.

## Exact weighted rounding

Use the notation in the statement, with the original column order fixed.
Set R_i=V-sum_(k<i)c_k t_k, T_i=sum_(k>=i)beta_k t_k and E_i=R_i-T_i.
Initially E_1=0 and d_1 divides R_1. For i<m, let r_i=d_(i+1)/d_i.
Since gcd(t_i/d_i,r_i)=1, the congruence

    c_i(t_i/d_i)=R_i/d_i modulo r_i

specifies one residue class. Within it choose c_i nearest to
(R_i-T_(i+1))/t_i, using rational comparison. Then

    d_(i+1) divides R_(i+1),
    2|E_(i+1)| <= r_i |t_i|,
    (c_i-beta_i)t_i=E_i-E_(i+1).

Take c_m=R_m/t_m, which is integral, and E_(m+1)=0. Summing absolute
values of the error telescope gives sum |c_i-beta_i||t_i|<=B.
For m=1 the error is zero. Negative columns cause no change to this proof.

For coprime positive odd a,b take t=(a,b), beta=(b/2,-a/2), V=0.
All integer solutions are k(b,-a), so their least weighted distance from
beta is ab=B. Thus the rounding constant cannot be decreased.

Choosing beta=(V/t_1,0,...,0) also gives an exact integer lift with
sum |c_i t_i|<=|V|+B. This is a constructive version of ideal feasibility,
with all remainders charged in the same original columns.

## The continuous optimum and integer price

Write each toll contribution as a real matrix entry w_ji=c_ji t_i.
Its column sums are t_i and its row sums are R_j. The absolute mass is
at least each of sum |t_i| and sum |R_j|.

To attain their maximum, separate positive and negative margins. Let
Delta be the positive column total minus the positive row total. The
negative totals differ by the same Delta. If Delta>=0, add Delta to
both sign margins of one row. Match the positive margins with a
nonnegative transport, and separately match the negative margins.
These two transports have disjoint column-sign supports. If Delta<0,
add -Delta to both sign margins of one column instead; the transports
then have disjoint row-sign supports. In either case their difference
has exactly the required margins, no hidden cell cancellation, and mass
max(sum |t_i|,sum |R_j|). Greedy matching of integer margins gives integer
contributions, hence rational coefficients after division by t_i.

Apply the rounding result to each of rows 1,...,r-1. Their targets are
in the toll ideal by hypothesis. Define row zero by column complements.
The weighted change in that row is at most the sum of the changes in
the other rows. Total mass rises by at most 2(r-1)B. The unchanged source
contributes |X_0|. This proves both bounds, including r=1.

For positive inputs, sum |t_i|=z-X_0, and the two toll-row margins are
A-X_0 and z-A. Substitution gives z+2 dist(A,[X_0,z]). This interval
formula must not be copied to negative tolls; the general formula applies.

For sharpness put X_0=1, a=2k+1, b=2k+3, (t_1,t_2)=(a,b), A=2.
All lifts have (c_1,c_2)=(k+1+bt,-k-at). Their mass is piecewise affine:
on t>=0 and on t<=-1 it increases away from the nearer corner by 4ab
per unit step, and t=-1 costs more than t=0. Thus

    M_min=1+a(a+b), M_cont=1+a+b, B=ab,
    M_min-M_cont=2B-2(a+b)+2.

The ratio to 2B tends to one. These data do not assert an H1 realization.

## What the construction retains

Every nonzero piece c_ji t_i retains its original column, coefficient,
sign, binary valuation, q-adic valuation and outside part, for q=3 or 5.
Every complement is present, and the source column is whole. An exact
sum of signed integers has been constructed, not a disjoint binary
interval assignment. Mass is the sum of absolute original contributions,
not the absolute mass of the final outputs after cancellation.
