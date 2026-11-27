---
name: theory/g1_tower/L3855_shared_phase_contraction/_proof
desc: Proof and exact scope of L3855.
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:30:00Z
---

# theory/g1_tower/L3855_shared_phase_contraction/_proof

***

This is the author proof of [[theory/g1_tower/L3855_shared_phase_contraction/_index|L3855]].
Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|finite checks]] support the explicit instances;
they do not certify the cofinal bound. The notation and target inequality
(G) are stated in the [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|complete consumer sketch]].

All logarithms are base two. For a nonzero integer n, out(n) removes
all factors of 2 and 3 from |n|. Include the negative endpoint in every
integer zero relation, divide all coordinates by their full gcd, and put
H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
All local three-coordinate relations used by an upper premise are nonzero.
The statements below are algebraic; no asymptotic estimate is inferred
from a finite check.

A positive primitive strict row means

    z=2^N u=t_0+...+t_m,
    t_0=3^p0 C_0, t_i=2^bi 3^pi C_i,
    0=b_1<...<b_m<N, p_0>...>p_m=0,

where C_i and u are positive and prime to six. Put
P_i=sum_(r<i)t_r=2^bi 3^p_(i-1) u_i for i<=m,
P_(m+1)=z, b_(m+1)=N, p_m=0 and u_(m+1)=u.
These prefix valuations follow by subtracting the remaining tolls from
the endpoint and using the unique least dyadic and ternary valuations.

## Global cancellation of intermediate corrections

A further repair shares the intermediate state corrections instead of
paying independent two-column changes. On a positive unit-toll strict row
write P_i=sum_(r<i)t_r. Choose 0<lambda=2^a/3^h<1 and an index j, and
suppose every

    M_i=(1-lambda)P_i/t_i,       j<=i<=m,

is an integer. The following output is a single coherent integer lift:

    Y_0 = sum_(r<j)t_r - M_j t_j = lambda P_j,
    Y_i = (1+M_i)t_i - M_(i+1)t_(i+1) = lambda t_i
          for j<=i<m,
    Y_m = (1+M_m)t_m = t_m+(1-lambda)P_m.                     (BC)

Each original column sums to one, and the source column is (1,0,...,0).
The full matrix, rather than only its evaluated outputs, gives

    V/z = 1+2(1-lambda) sum_(i=j..m) P_i/z.                   (BM)

For lambda=2/3 or 8/9 all interior outside coefficients are unchanged.
This actually cancels the intermediate state multipliers in the evaluated
row; it is not a sum of separate local norm losses.

When j=2, every old toll is a unit, h<d_m, and the terminal clock
k_m=N-b_m exceeds a, the output is again a positive strict staircase
after division by its full gcd. Put u_m=out(P_m), C_0=out(t_0), and
d_1=p_0-p_1. Then

    B=1+(3^h-2^a)3^(d_m-h)u_m,
    R_new/R_original = C_0/[(3^d1 C_0+1) B].                 (BP)

Indeed the new source outside part is u_2, its first clock is b_2+a,
2^b2 u_2=3^d1 C_0+1, and the terminal correction has v_2(B)=a and
v_3(B)=0. The full gcd is 2^(b_2+a). This proves the formula and the
strictness assertions. For a cofinal original-prefix family with this first boundary fixed, its
first-boundary cost is fixed; the terminal cost is not automatically sublinear.

The completed deep row passes the integer lift and strictness tests for
h=1 and h=2. Its losses are about 17598.424 and 17596.839 bits,
respectively. The output has one fewer leaf. At h=511 the same integer
lift is still exact but the output fails the strict clock condition; that
case is not described as a re-staircase. The normalized and paid CRT rows
fail the declared integer-M conditions for this common contraction.

Absorbing the whole prefix (j=m) produces two outputs, but also loses the
early clock. For a unit final toll, let P_m/t_m=3^d u and
P_m/t_m+1=2^k v. For the positive contraction the complete output norm
satisfies

    R_two <= 2^max(k-a,0).                                  (BT)

If additionally h<d, it satisfies R_two<=1/[u(1-lambda)]. The first
bound follows because the positive endpoint is the largest coordinate,
the full gcd contains 2^(b_m+min(a,k)), and its outside part v remains
in W. The second uses B=1+(1-lambda)3^d u and the fact that B is prime
to three. Thus the full positive compression cannot preserve a linear
margin on the selected cofinal terminal clocks k=o(N). The h=d boundary
is excluded only from the second bound, not the first.

**Standing:** (BC)--(BT) are proved at their stated scopes. This repairs
the positive-output existence problem for this class with an exact price,
but does not repair its cofinal price. Fully erasing a phase and allowing
a signed terminal correction is outside the second bound; L3856 tests it.
