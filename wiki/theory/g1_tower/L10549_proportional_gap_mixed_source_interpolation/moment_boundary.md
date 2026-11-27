---
name: theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/moment_boundary
desc: "The first moment beyond the homogeneous range has an explicit nonzero boundary forcing."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/moment_boundary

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

For a polynomial P(v)=sum P_i v^i, use
T(P)(z)=sum P_i q^[-i(i+1)/2]z^i, A(P)=T(P)(1), and
B_s(P)=[T(P)(z)Theta(z_s z)]_(<=m_s)(1).
The common root product has source cutoffs m0*=m+D,m1*=m+D+1
and endpoint M=m+h; every actual window product is its multiple.

For common H of degree N, cutoffs m_s, endpoints M_s, set
u_s=q^-m_s/z_s, w_s=q^[-(M_s+1)]/z_s,
E_-=(v-u0)(v-u1), E_+=(v-w0)(v-w1). Define

    P_j=v^j H E_- - q^(N+j+3) v^(j+1)H E_+.

For common root strings from m_s+1 through M_s, with N=sum_s(M_s-m_s), the transform identity is exactly T(P_j)=(1-z)T(v^j H E_-).
Consequently A(P_j)=0 for all j, but

    B_s(P_j)=[z^m_s] T(v^j H E_-)Theta(z_s z).        (FORCE)

Writing V=v^j H E_-, the right side is
q^binom(m_s,2) z_s^m_s V_(<=m_s)(u_s). It vanishes for
j<=m_s-N-2. At j=m_s-N-1 the omitted monic top coefficient gives

    B_s(P_j)=-q^[-m_s(m_s+3)/2] z_s^-1 !=0.          (FIRST)

This is an exact counterexample to extending the homogeneous three-moment A recurrence to every B moment. It leaves the finite source
recurrences intact. Keeping (FORCE) repairs the identity, but extracting
only its forcing by an A-annihilating combination again discards the
integral A coset and is subject to the real-relaxation cap. The surviving
use must retain the full initial integral moment data as well.
