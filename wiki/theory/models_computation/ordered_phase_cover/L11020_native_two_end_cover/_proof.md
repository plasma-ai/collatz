---
name: theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_proof
desc: "Native identities, one-source endpoint and phase joins, reflected coefficients and exact paired completion."
tags: []
sources: []
created: 2026-10-29T10:52:00Z
updated: 2026-10-29T10:52:00Z
---

# theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_proof

***

Let a positive ordinary odd cycle have complete native word a_i, period r,
exponent sum A, D=2^A-3^r and x_i=C_i/D. The original equations are
2^(a_i)x_(i+1)=3x_i+1. In the band X<=3h+1, the
[[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|common-level representation]]
gives coprime r,A, t=A-r, p_i=floor((q+iA)/r), and binary levels s_i,
where s_i=0 unless 0<(q+iA mod r)<t. All times, positive and negative,
refer to one source word. No separate phase realizers are used.

## Both native residue identities

For a native m*x+c orbit with m odd, write S_i for the next i exponent
sum and T_j for the previous j exponent sum. Iteration gives

    x_0 == -c sum_(0<=i<N) m^(-i-1)2^S_i (mod 2^M),  S_N>=M,
    x_0 == c sum_(1<=j<=n) m^(j-1)2^(-T_j) (mod m^n).

For the first identity, multiply x_N by 2^S_N and reduce modulo 2^M.
For the second, backward iteration gives

    m^n x_(-n)=2^T_n x_0-c sum_(j=1..n)m^(j-1)2^(T_n-T_j).

Reduce modulo m^n and divide by the unit 2^T_n. For an integer
0<x_0<min(2^M,m^n), both least residues equal x_0. A rational phase
satisfies the rational congruences but need not equal an integer lift.
This is the original-unit integrality step, not a density inference.

## The complete numerator and its two ends

At rank-zero minimum put P_j=floor(jA/r),
C_*=sum_(j=0..r-1)3^(r-1-j)2^P_j. The eligible times are
j_l=ceil(lr/t), 1<=l<t. Set p_l=j_l+l-1, q_l=r-1-j_l and
c_l=2^p_l 3^q_l. Then the original equation is exactly

    D h=C_*-sum_l c_l s_l.

Let U=sum_l c_l, h_lo=max(3,ceil((C_*-U)/D)), h_hi=floor(C_*/D).
Take I=[h_lo,h_hi], W=h_hi-h_lo+1 and B=3h_hi+1. If I is empty,
there is no candidate. Otherwise every actual phase is in [h_lo,B].
All rotated numerators remain defined by the same word and satisfy
2^(a_i)C_(i+1)=3C_i+D; no smaller conductor is substituted.

Fix the first L and last R bits, leaving a nonempty middle. Let P be
the p exponent of its first term and Q the q exponent of its last.
All middle terms are divisible by g=2^P 3^Q, and gcd(D,g)=1. Thus

    h == D^(-1)(C_*-sum_ends c_l s_l) (mod g).

Computing the two native congruences separately and intersecting their
lifts in the SAME I gives exactly this congruence. If each modulus
exceeds W, each end assignment has at most one lift in I. A common
lift still owes 0<=C_*-Dh-sum_ends c_l s_l<=sum_middle c_l and exact
binary completion of the middle. The congruence alone is not closure.

## One rank and one level in the all-phase join

Take M minimal with 2^M>B, n minimal with 3^n>B and
N=ceil((M+1)r/A). Fix q in {0,...,r-1} and s_0 in {0,1}, with
s_0=0 outside 0<q<t. For signed times set p_i=floor((q+iA)/r).
Then S_i=p_i+s_0-s_i and T_j=-p_(-j)+s_(-j)-s_0.
The forward cube modulo 2^M has base and eligible increments

    b_2=-3^(-1)-sum_(1<=i<N)3^(-i-1)2^(p_i+s_0),
    d_i=3^(-i-1)2^(p_i+s_0-1).

The backward cube modulo 3^n has base and eligible increments

    b_3=sum_(1<=j<=n)3^(j-1)2^(p_(-j)+s_0),
    d_(-j)=-3^(j-1)2^(p_(-j)+s_0-1).

A position is eligible exactly when 0<(q+iA mod r)<t. Negative powers
of two in the latter formula are native modular inverses. The bases
and increments follow by writing 2^(-s)=1-s/2 for binary s.
The forward depth ensures S_N>=M for every allowed level choice.

Let F_(q,s_0),G_(q,s_0) be their least residues restricted to odd
integers in [h_lo,B]. Define the fixed-depth correlated join

    J(r,A)=union_(q,s_0)(F_(q,s_0) intersect G_(q,s_0)).

Every phase of the source uses the same x,q,s_0 at both ends and thus
belongs to J. Distinct phases give r<=|J|. Intersecting the two unions
would lose this rank/level correlation. Within either direction, repeated
rank labels may be made independent only as an explicit enlargement;
this preserves containment, not a claim of cyclic realizability.

All signed-time signatures are constant between the breakpoints
-iA,1-iA,t-iA modulo r for -n<=i<=N. There are O(N+n) classes, not a
product of independently chosen forward/backward classes. This gives a
finite exact construction even though its count is not uniformly bounded.

## Reflected coefficients and exact middle completion

Coprimality makes lr/t nonintegral for 0<l<t. Since
ceil(lr/t)+ceil(r-lr/t)=r+1,

    j_l+j_(t-l)=r+1,
    p_l+p_(t-l)=A-1,  q_l+q_(t-l)=r-3,
    c_l*c_(t-l)=2^(A-1)3^(r-3).

When P<=A and Q<=r, D=-3^r modulo 2^P and D=2^A modulo 3^Q.
Reflected endpoint displacements therefore have rational representatives

    u_l=2^p_l/3^(j_l+1),
    v_l=-3^(j_l-2)/2^(p_l+1),  u_l*v_l=-1/54.

The first is evaluated in the binary ring, the second in the ternary
ring. This records their common rational origin; it does not multiply
residues from different rings.

For a fixed h, let T=C_*-Dh. At an unresolved interval [l,u], divide
out 2^p_l 3^q_u, obtaining y; a noninteger quotient rejects the state.
If l<u, the left bit is y modulo 2. The right bit is
 y*2^(-(p_u-p_l)) modulo 3 and must be 0 or 1. Subtract the resulting
3^(q_l-q_u) and 2^(p_u-p_l) end terms. If a middle remains, require
divisibility by 2^(p_(l+1)-p_l)3^(q_(u-1)-q_u), divide and repeat.
The last y must be 0 or 1 for one term, or zero for no terms. This is
necessary and sufficient for the original binary target T. It gives no
uniform rejection theorem. Symmetric peeling has moduli 12 or 72 when
3/2<A/r<7/4, but multiplying its local allowed-digit densities over a
short anchored interval is not justified.

## Scope and controls

Positive 3x+1 supplies the band representation, D>0 and positive unit
forcing. The two elementary residue identities keep the actual m,c and
preserve the complete ordinary 3x-1 cycles through 5 and 17, both 5x+1
cycles through 13 and 17, and the terminal cycle. Rational 19/5,5/7 and
both complete 306-phase witnesses retain their original denominators.
The [[research/models_computation/ordered_phase_cover/residue_windows|finite window tests]]
state every tested domain and the remaining count gap. Neither a
surviving point nor the auxiliary paired decoder constructs a smaller
ordinary cycle. This proof has author standing only.
