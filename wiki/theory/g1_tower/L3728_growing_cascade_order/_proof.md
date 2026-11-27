---
name: theory/g1_tower/L3728_growing_cascade_order/_proof
desc: The Dirichlet graph supplies an exact cubic product, a positive tail at each high scale, and an integrable quartic lower envelope for that product.
tags: []
sources: []
created: 2026-10-27T22:37:05Z
updated: 2026-10-27T22:37:05Z
---

# theory/g1_tower/L3728_growing_cascade_order/_proof

Put z=su and D_N(z)=sum_(t<N)z^t. Then F_N=uD_N(z) and
(1-z)F_N=u(1-z^N). The complete energy of 1-z is four, including
both terminal monomials, and its logarithmic mean is zero. Jensen gives
0<=M_N<=log 4.

At scale k<K, set q=3^k, m=N/q, and t=z^q. Residue averaging gives

    V_k=1+q|D_m(t)|^2.

Write d=|1-t^3|^2 and Q=q|1-t^m|^2. Because m is divisible by three,
the numerators for the three rotated Dirichlet kernels agree. For
d_j=|1-omega^j t|^2 one has sum d_j=6, sum_(i<j)d_i d_j=9, and
product d_j=d. The conditional product from L3727 is consequently

    P_k=d^2(Q^3+6Q^2+9Q+d)/(d+3Q)^3.                    (1)

The expression is interpreted by continuity at the finitely many
removable points; these points do not affect any integral.

## Every fixed cutoff loses linearly many deficits

When q>=100 and |1-t^m|^2>=1, Q>=100 and 0<=d<=4 imply

    P_k <= (16/27)(1+4/100)^3 < 2/3.

The event |1-t^m|^2>=1 has Haar probability 2/3, because the power
map preserves Haar measure. For k>=5, q>=100. Thus Z_k>=1/3 on
a set of measure at least 2/3 at each such scale. The first omitted
term gives

    delta_k-(1/3)sum_(j=1)^J integral Z_k^j/j
      >= 2/[3^(J+3)(J+1)].                              (2)

There are K-5 scales from 5 through K-1 when K>=5. Summing proves
the lower bound. Since M_N>=0 and
log(N+1)-T_J=M_N+sum delta_k-T_J, the fixed-cutoff upper certificate
diverges for every fixed J.

## A growing cutoff pays the full tail

The polynomial identity

    27(Q^3+6Q^2+9Q+d)-(d+3Q)^3
      =27(6-d)Q^2+9(27-d^2)Q+d(27-d^2)

has a nonnegative right side for Q>=0 and 0<=d<=4. Hence

    P_k >= |1-t^3|^4/27.                                (3)

For theta in [-pi,pi], |1-exp(i theta)|>=2|theta|/pi. Power maps
preserve Haar measure, so Z_k^j<=(exp(-P_k))^j and (3) give

    integral Z_k^j
      <= (1/pi)integral_0^pi exp(-16j theta^4/(27 pi^4)) dtheta
      <= (27^(1/4)/2)j^(-1/4) integral_0^infinity exp(-v^4)dv
      <= 2j^(-1/4).

For the last constant, split at v=1 and use v^4>=v for v>=1;
the remaining integral is at most 1+exp(-1). Therefore

    sum_(k<K)(delta_k-(1/3)sum_(j=1)^J integral Z_k^j/j)
      <= (2/3)K sum_(j>J)j^(-5/4)
      <= (8/3)K J^(-1/4).                               (4)

The stated ceiling for J makes (4) at most one. Combining this with
M_N<=log 4 proves the uniform growing-cutoff bound. No fixed-prefix
limit was exchanged with a limit over N.
