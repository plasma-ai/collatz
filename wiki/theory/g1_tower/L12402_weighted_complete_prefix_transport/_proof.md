---
name: theory/g1_tower/L12402_weighted_complete_prefix_transport/_proof
desc: Complete dual pairing and weighted convolution prove the original-source bounds without deleting any kernel direction.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L12402_weighted_complete_prefix_transport/_proof

***

## Complete objects and fixed-integer consumer

Let w=2/3, let F be an integral formal power series, let C lie in Z_2,
and let 0<=n<=N with G>=n. Use

    K(n,N)={(Q,R) in Z[z]^2: deg Q<=n, deg R<n,
                           QF-R=0 mod z^N}.

At grade G>=n put I_G=3^G(Q(w),R(w))=(A,B), f_C=AC+B, and
use the full weighted embedding stated on the card. For a nonempty
class f_C=2^t modulo 2^(t+1), with integer t>=0, let Gamma be the entire difference lattice
f_C=0 modulo 2^(t+1), and tau any representative. Its full odd dual is

    {v in Gamma*: <v,tau> in Z+1/2}.

All duals are intrinsic to span(Gamma). These are the complete objects
of [[theory/g1_tower/L12393_paid_order_transport/_index|L12393's metric and order transport]], with a different declared coefficient metric.

For any complete basis b_i of Gamma and any nonzero intrinsic dual v,
some <v,b_i> is a nonzero integer. Hence ||v||>=1/max||b_i||.
Taking the minimum over the full odd dual proves

    Theta=2^(t+1)mu >=2^(t+1)/max||b_i||.

If C is one fixed ordinary integer, project the ambient vector with
last two coordinates(C,1)/2^(t+1) onto the intrinsic span. Its
pairings with Gamma are integral and with tau are half-integral.
It is a nonzero admissible odd dual of norm at most
sqrt(C^2+1)/2^(t+1). Thus Theta<=sqrt(C^2+1). This is where one
ordinary integer controls all cofinal contacts. A formal residue used
below certified finite precision does not supply that cofinal premise.

The weighted embedding is rational and injective. Multiplying ALL its
coordinates by3^G makes it integral: a degree-j coefficient has weight
2^(G+j)3^(G-j), and the last two coordinates are 3^G I_G. Computed
squared norms must therefore be divided by9^G. No coefficient is
deleted, and the original image remains the one that defines f_C.

The old flat coefficient metric with weight 2^G obeys

    ||J_G^old(U)|| <= (3/2)^G ||J_G^w(U)||.

Thus a weighted certificate cannot be called an unweighted certificate
without paying this possible loss. A final primitive affine image is
priced directly from its two original integer coefficients and their
complete gcd, independently of either coefficient metric.

## Entire prefix transport

Suppose F_orig=P+2^E z^a F_local, deg P<a, with nonnegative integral
coefficients of P. Put H=3^a P(w). The exact bank and lift identities are

    3^a C_orig+H=2^(a+E) C_local,
    (Q,R)->(Q,QP+2^E z^a R),
    (A,B)->M(A,B),  M=(3^a,0; H,2^(a+E)),

where the semicolon separates the two matrix rows.

The new grade is G+a and the contact order is N+a. Its raw value is
exactly 2^(a+E) times the old value. Its final image gcd is
gcd(3^a A,H A+2^(a+E)B), not an assumed local divisor.

For ||Q||_(w,2)^2=sum q_j^2 w^(2j), weighted convolution gives

    ||QP||_(w,2)<=P(w)||Q||_(w,2).

This is the ordinary l1/l2 convolution inequality applied to the
weighted coefficient sequences; positivity identifies the l1 norm
with P(w). A shift by z^a multiplies that norm by w^a. After the
coefficient grade factor 2^a, the two component bounds transform by
w^a M. The image components transform by M exactly. Because 0<w<=1,

    ||J_(G+a)^w(lift U)||<=||M||_op ||J_G^w(U)||,
    ||M||_op^2<=9^a+H^2+4^(a+E).

The same bound transports the entire binary class and its full
difference lattice. Adjoint restriction then gives the paid odd-dual
comparison of L12393. No selected image or root-kernel direction is
silently removed.

## Real summability and its remaining prefix cost

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the reciprocal sum on every finite distinct positive segment]].
Its argument uses the bijection between length-k parity words and
residues modulo 2^k. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Words with at most 3k/5 odd steps send points at
most 2^k to distinct endpoints below 2*3^(3k/5). The exceptional count
is at most(5/2)^k(3/2)^(-3k/5). Counting the final k points separately
gives #{x_i<=2^k}<=4*2^(39k/40); the exponent comparisons follow from
5^40<2^55*3^24 and 3^24<2^39. Dyadic shells then give
sum 1/x_i<=K M^(-1/40), K=8/(1-2^(-1/40)), when every x_i>=M.

On one divergent positive orbit the states are distinct, the reciprocal
series converges, and its suffix sums tend to zero. In Y=x+1 an odd
step scales Y by3/2 and an even step maps Y to(Y+1)/2. Hence, for
A_t=3^(odd count)/2^t,

    Y_t/A_t=C product_(even i<t)(1+1/Y_i)=C+F_prefix(w).

The reciprocal bound makes this product finite. Therefore the COMPLETE
original real source mass is finite. No real sum is equated to the
two-adic sum-C. Every late window in ORIGINAL normalization has mass
tending uniformly to zero, but resetting at a,E multiplies that mass
by3^a/2^(a+E); a local normalized tail need not inherit the same bound.

Since Y_t tends to infinity and C+F_prefix(w) stays bounded,
3^a/2^(a+E) tends to infinity along complete prefixes. The safe
Frobenius prefix bound, after its binary credit, is

    sqrt((3^a/2^(a+E))^2(1+P(w)^2)+1).

This bound grows. Summability therefore does not justify a free reset.
It does not exclude a sharper selected contact or useful complete
odd content. The cofinal weighted basis supplier remains open.

## Verification and controls

Author-recorded proof. The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/_index|shared evidence]] lifts 144 full local basis vectors across three complete prefixes of each forcing source and checks every original contact, exact image, value identity and norm inequality.
It also checks the weighted certificates and the integer controls.
The generic lattice algebra preserves signed and quinary roots. Cycles
do not meet the reciprocal count's nonrepetition hypothesis, and the
multiplier-three counting threshold is not a multiplier-five estimate.
