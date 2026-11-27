---
name: theory/g1_tower/L10548_proportional_gap_scalar_exponent_barriers/_proof
desc: "Minkowski and the finite-group exponent cap the scalar-reduction supplier."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# theory/g1_tower/L10548_proportional_gap_scalar_exponent_barriers/_proof

***

Throughout, a is 3 or 5, F=Q(t), t^20=2, O=Z[t], alpha=log2(a),
q=t^26/a, z0=t^295/a^11, z1=t^275/a^10=beta z0, beta=a/2.
Take an integer h>=6 and set m=floor(18h/5), D=floor(h/6),
delta=-D,...,D+1.
The actual safe sources (A_delta,B0_delta,B1_delta), their weights
W_delta=2^(X_delta-Xmin) repeated twenty times, and their full integral
image N are those of L3693/L3695. In particular Xmin=(187/25)alpha h^2+O(h).
The five fixed rational descent equations on A define K5 of dimension15.
Identify Q with {source in N: A in K5}, always with the least weighted
Euclidean norm over its real input lifts. Its A-null lattice Q0 is identified
with T={(b0,b1):(0,b0,b1) in N}; P=Q/Q0 has its induced quotient metric.
O_dual denotes the trace dual of O, whereas Q_dual uses this Euclidean metric.
Theta(z)=sum_(j>=0)q^binom(j,2) z^j.

The source construction and all finite tests retain both multipliers.
Changing eta reverses the final affine C, without changing these source
lattices. These auxiliary conclusions do not exclude the bounded-depth
control cycles or prove a fixed-tape exclusion. Only the conditional integer
consumer uses the same original positive integer bank at every prefix.

Put theta=1/6. Use the exact dual extension of L10544 and Pi_s,d_h,n_h from L10547.

For C=(2^-n_h O^vee)^2 in T^vee, let I=[T^vee:C] and let E be the
exponent of this finite rank-at-most40 quotient. L10546 and the dyadic divisibility imply

    log2 I=40alpha(1-theta)^2 h^2+o(h^2), I<=E^40.

The preimage L_C of C in Q^* has rank55 and covolume I/covol Q.
Multiplication by E sends Q^* into L_C, so the scalar reduction can
supply only lambda1(L_C)/E as a lower bound. Minkowski and I<=E^40
give the *upper bound on that possible supplier*

    log2[lambda1(L_C)/E]
       <=-[ (53/165)+(3/11)(1-theta)^2 ]alpha h^2+o(h^2)
        =-(337/660)alpha h^2+o(h^2).

This is about -0.809291h^2 at a3, below the needed -8h^2/15. This proves the cofinal failure of
this specific scalar reduction.

Repair: use the actual coordinate dividends rather than only the
dyadic ones. By L10547,

    C' = direct_sum_s d_h 2^-n_h Pi_s^-1 O^vee subset T^vee.

Its index is genuinely smaller at quadratic order:

    log2 I'=20alpha(1-theta)^2 h^2+o(h^2).

Let E' be its exponent. Repeating the exact same argument gives

    log2[lambda1(L_C')/E']
       <=-[ (53/165)+(3/22)(1-theta)^2 ]alpha h^2+o(h^2)
        =-(183/440)alpha h^2+o(h^2).

This is about -0.659200h^2, still below -8h^2/15. The comparison is
strict already using alpha>3/2. This repair also fails as a scalar
exponent reduction. It does not refute direct analysis of L_C', a
direction-sensitive treatment of the finite quotient, or Q55.

The obstruction is specific: common scalar multiplication pays for all forty B
coordinates even when the remaining obstruction is a coupled graph.
The useful next operation must retain that graph; more exponent tables
or an unspecified improvement to the canonical minimum cannot repair
these two inequalities.
