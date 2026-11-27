---
name: theory/g1_tower/L3730_uniform_cascade_tails/_proof
desc: The three weights are at least one, giving a uniform product floor and an explicit summable Taylor remainder with complete outer-factor normalization.
tags: []
sources: []
created: 2026-10-28T00:07:05Z
updated: 2026-10-28T00:20:35Z
---

# theory/g1_tower/L3730_uniform_cascade_tails/_proof

All integrals use normalized Haar measure on the time and spatial circles.
Take K large enough that distinct spatial exponents occupy distinct residues
modulo 3^K. Equal exponents may still repeat. At scale k<K put A=V_(k+1).
The three rotated weights w_i are at least one, sum to 3A, and have product
A^3 P_k, where

    P_k=1-3|C/A|^2+2 Re((C/A)^3),  0<P_k<=1.

These are the exact products in L3727; in particular the cubic phase is
retained. Write w_i=1+b_i with b_i>=0. Then

    product_i w_i >= 1+sum_i b_i=3A-2>=A.

Each residue fibre contains m_(k+1,r) unit monomials, so A<=B_k and

    P_k>=A^(-2)>=B_k^(-2),   B_k<=1+N^2.                 (1)

For Z_k=1-P_k and delta_(k,J)=(1/3)sum_(j=1)^J integral Z_k^j/j,
sum the geometric majorant of the omitted positive series:

    0<=delta_k-delta_(k,J)
      <=integral Z_k^(J+1)/(3(J+1)P_k)
      <=B_k^2 exp(-(J+1)/B_k^2)/(3(J+1)).               (2)

Here (1-P)^j<=exp(-jP). Because B_k is an integer, J_k=B_k^2 L
is an integer. Summing (2) gives

    0<=sum_k delta_k-T_N<=K exp(-L)/(3L)
      <=K 2^(-L)/(3L)<=eta/3.                         (3)

The K=0 case is immediate. This is uniform in the cut and the exponents;
there is no exchange of a fixed-cut limit with an increasing-cut limit.
The schedule can be large. Its purpose is to pay the approximation error,
not to assert efficient computation of all the weighted integrals.

Let G_N be the time outer factor, with |G_N|^2=1+|F_N|^2 and
G_N(0,u)>0. The weight is continuous and at least one, so this factor
and its reciprocal exist with the finite-cut regularity used in L3727.
Time Jensen gives integral_u log G_N(0,u)=M_N/2. Telescoping yields
M_N=m_K-sum_k delta_k. Consequently

    H_N=exp((m_K-T_N)/2)/G_N,
    ||H_N||_2^2+||H_N F_N||_2^2=exp(m_K-T_N),
    integral_u log H_N(0,u)=(sum_k delta_k-T_N)/2.

Equations (3) and these equalities prove the statement. The multiplier
norm is included because the complete weight is 1+|F_N|^2.
For distinct states V_K=N+1. In general it is instead

    V_K=1+sum_x |sum_(t<N,x_t=x)s^t|^2.

Its logarithmic integral must remain in the formula. In particular the
periodic controls are not replaced by a distinct-state terminal weight.
