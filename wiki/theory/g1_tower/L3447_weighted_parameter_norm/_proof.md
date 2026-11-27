---
name: theory/g1_tower/L3447_weighted_parameter_norm/_proof
desc: Dual functionals, an explicit weighted integral sublattice and an exact prefix norm prove the conditional criterion.
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:00:00Z
---

# theory/g1_tower/L3447_weighted_parameter_norm/_proof

***

## Dual functional and evaluation norm

Let Lambda be a rank-r lattice in Z^N with real span W. Suppose z is integral,
<z,Lambda> is contained in 2^e Z, and z does not annihilate W. For any r
independent vectors of Euclidean norm at most H, one has nonzero z-value,
hence

    2^e <= |<z,v>| <= ||z||_2 H.

Taking the infimum over spanning families proves the Euclidean last-minimum bound. Exactly the same proof with
coefficient sup norm gives lambda_r,infinity >= 2^e/||z||_1.

For an integral formal series Phi, x=alpha/beta reduced, beta odd and v2(alpha)=s>=1,
and Phi_2(x)=p/q, define

    z(P,Q)=beta^D(qP(x)-pQ(x)).

It is an integer. If E=QPhi-P starts at X^L, then z=-q beta^D E(x).
For an integral basis B of Lambda, the lower bound

    e=min_(v in B) min_(i>=L) (v2([X^i]E_v)+s i)

holds for every lattice vector, since integral linear combinations cannot
lower it. It is basis-independent as a minimum over the entire lattice.
All these series converge 2-adically. An arbitrary integral spanning
sublattice is also usable if its own e and size are retained.

If |alpha|<|beta|, then

    ||z||_1=(|p|+|q|)|beta|^D sum_(i=0..D)|x|^i
            <= (|p|+|q|)|beta|^D/(1-|x|).

For x=2/3 this gives the claimed inequality; for h=256/6561 the last factor is
6561/6305. No square-root dimension penalty is needed.
A supremum coefficient bound with an integer bit-length upper bound gives a
strictly conservative version of the displayed margins.

If ev_x(V) has rank two, its image cannot lie in the line qP-pQ=0. Thus z
is nonzero on V. This is the only nonvanishing input needed for the
last-minimum form; existence of one short vector remains insufficient.

## Full original-prefix accounting

The reset recurrence is

    S_(j+1)=S_j+d_j,
    T_(j+1)=T_j+g_j+d_(j+1),
    E_(j+1)=3^d_j E_j+(2^g_j-1)2^T_j.

For an original positive integer M, the reset bank is
M_s=(3^S_s M+E_s)/2^T_s and the tail parameter value is
p_s=-3^d_s M_s. Since E_s>=0 and M>=1,

    |p_s|+1 <= M [1+3^d_s(3^S_s+E_s)/2^T_s] = M C_s.

Substitution proves the sufficient criterion

    e_s-D log2(3)-log2 H_s-log2(3 C_s) -> infinity.
This needs neither a uniform bound on M nor the heuristic
log M_s approximately S_s log2(3)-T_s. The latter omits the initial depth
and the affine offset, both of which are material in finite windows.

## Weighted normalization

Let Phi=sum c_n X^n be integral. Fix rational sigma>=0 and write
w_n=floor(sigma n). Suppose a nonnegative integer K satisfies

    v2(c_n)>=min(w_n,w_L)-K for every supported n.          (W)

Suppose also |c_n|<=2^(w_n+A) for n<L. At integer unknowns b_j put

    q_j=2^(K+1+w_j)b_j,
    a_i=sum_(j<=i) c_(i-j)2^(K+1+w_j-w_i)b_j, i<=D.

Every coefficient in this expression is an integer. Indeed
w_(i-j)+w_j>=w_i-1, so its valuation is at least zero. For i>D impose
the same convolution equal to zero, for D<i<L. The constraint matrix has
entries bounded by 2^(A+K+1), since w_(i-j)+w_j<=w_i. Form the normalized
pair (a_i,2^(K+1)b_i); the actual pair is obtained by multiplying coordinate
i in either polynomial by 2^w_i. It is integral and has error order L.
These diagonal transformations are invertible over Q, so the kernel spans
the full rational Padé space. Its integer image is an actual sublattice;
no equality with the unrestricted integer kernel is asserted.

Every tail monomial q_j c_n X^(n+j), n+j>=L, has valuation at x=2/3 at least

    n+j+K+1+w_j+v2(c_n) >= L+w_L.

For n<L use w_n+w_j>=w_(n+j)-1. For n>=L use (W) and w_j>=0.
Thus **e>=L+w_L** for every vector of this explicitly constructed lattice,
without inspecting the returned basis. If a spanning family of normalized
pairs has sup norm at most H_tilde, its image has

    H<=2^w_D H_tilde.

Consequently the sufficient unwindowed margin is

    L+w_L-D log2(3)-w_D-log2 H_tilde-log2(3).

If K+A=o(D) and the normalized *last* minimum has logarithm o(D), this has
leading rate

    (1+sigma)t-sigma-log2(3).                              (R)

For t=1.9 this is positive at both sigma=1/4 and sigma=1/2. Subtracting
log C_s gives the paid window condition. Small entries alone do not bound
the last minimum: the carry control still refutes that generic inference.
The new open input is a spanning estimate for this specific normalized
matrix, with its support and weights retained.

## Limits

Small entries and a product of minima do not prove the required last-minimum
bound. The carry control in [[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444]]
has bounded nonnegative coefficients, formal nonrationality and rational
dyadic value. The actual coefficient arithmetic must exclude that obstruction.
The finite certificates and the distinction between a primitive kernel and a
cleared rational spanning sublattice are retained in
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/short_spanning|the short-spanning argument]].
