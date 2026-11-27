---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/height_interfaces
desc: |
  Exact deflation and complete-window reductions, with finite Pade, cycle and real-shadow controls isolating the ordinary-height gap.
tags: []
sources: []
created: 2026-10-26T22:06:51Z
updated: 2026-10-26T22:06:51Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/height_interfaces

***

The [joint projected-minor value class](projected_cosets.md) certifies a
nonzero value in one original bank before optimizing coefficient size.
Its ordinary representative-height bound remains open. The reductions
below constrain several proposed replacements without supplying that
bound. They are author-recorded arguments and finite checks, with no
independent verification or implication that L527 is settled.

## Integral deflation preserves the original bank

Use the shortcut map sending an odd x to (a*x+eta)/2 and an even x
to x/2. Start at a positive odd seed s. Let x_k be its kth odd state,
E_k the number of individual even steps before that state, E_(-1)=0,
and

    Y=(a-2)s+eta,
    c_k=eta(2^E_k-2^E_(k-1)),
    f(q)=sum_(k>=0)c_k q^k,
    G_k=2^(E_k-1)((a-2)x_k+eta).

Directly translating one odd step and the subsequent even steps gives
2G_0=Y and 2G_k=aG_(k-1)+c_k for k>=1. Hence G=(Y+f)/(2-aq)
as a formal series. For a=3,eta=1 all G_k are positive integers.
The identity transports to a=3,eta=-1 and a=5,eta=1 with the sign
and possible zero coefficients retained.

In the original reset chart Y=2^d_0 M, let R_j be the accumulated
even gaps before reset j. The reset odd ordinal is S_j. Since
(a-2)x_(S_j)+eta=2^d_j M_j and L_j(M)=2^T_j M_j,

    G_(S_j)=2^(R_j+d_j-1)M_j,
    2^(S_j+1)G_(S_j)=2^d_0 L_j(M),
    T_j=S_j+R_j+d_j-d_0.

These are the same integer bank and complete prefix, not a new
independent source of small coefficients. In the multiplier-five chart
integer seeds still require 2^d M=eta modulo three.

Positivity of G is not Hankel positivity. If c_k>0 and c_(k+1)=0,
the recurrence gives

    G_(k-1)G_(k+1)-G_k^2=-c_k G_k/2<0.

At seed 27 for 3x+1 the first four coefficients are 14,21,32,48,
and 21*48-32^2=-16. The displayed identity is independent of the
odd multiplier; a negative offset changes the deposit sign.

## A complete zero window constrains roots, not existence

Let P,B be integer polynomials with deg P,deg B<=n<N, Pf-B=0 mod q^N and
B(2/a)+Y P(2/a)=0. The primitive linear polynomial 2-aq then
divides B+YP over Z, giving B+YP=(2-aq)D with deg D<=n-1.
The formal identity above implies PG-D=0 mod q^N over Q.

If n<=k<N and c_(k-n+1)=...=c_k=0, the recurrence makes
G_(k-i)=(2/a)^i G_k for 0<=i<=n. Consequently

    0=[q^k](PG-D)=G_k P(2/a).

When G_k is nonzero, every pair vanishing at the actual bank has
zero point image. The rational image space has rank at most one,
and each of its nonzero vectors avoids that bank root. In the positive
3x+1 case G_k is always nonzero. A reset of depth at least n+1
supplies such a window when S_j+n<N.

This does not ensure a nonzero approximation pair. At seed 27,

    f(q)=q^2+2q^7+4q^8+8q^10 modulo q^11.

For n=4,N=7 the kernel consists of B=q^2P, deg P<=2, and has
one-dimensional nonzero point image. At n=4,N=11 it is zero: the
equations at degrees 5 and 6 force p_3=p_4=0, and those at degrees
7,8,9 force p_0=p_1=p_2=0. Both contain the same complete window.

## Exact classification of complete windows

Over Q the kernel has a description for any formal source, without an
integer orbit hypothesis. Fix the window above and set R=f mod q^(k+1),
u=deg R when R is nonzero, v=ord(f-R), and m=max(0,N-v), taking
m=0 when v is infinite. Since u<=k-n, deg(PR)<=k. The equations
through degree k force the polynomial identity B=PR. The remaining
condition is ord(P)+v>=N. Thus the entire kernel is

    P=q^m H, B=PR, deg H<=n-u-m.

Its dimension is max(0,n-u-m+1). If R=0, replace the degree bound
by n-m. Every nonempty kernel has point-image rank exactly one at
each nonzero rational q0, with direction (1,R(q0)). This fixes its
primitive bank direction to 2^d_0 M+R(q0); combining the kernel
vectors cannot yield an additional primitive direction.

For an odd-run window starting at S_j with its last nonzero deposit
there, a nonzero image requires S_j<=n<d_j. H1 does not imply that
a run exceeds all its predecessors combined. The formal Thue tape
d_j=1+ceil(j/3)+t_j, where t_j is binary digit-sum parity, has
d_j-1<=j<S_j for j>=2. Its complete-window kernels therefore cannot
supply cofinal nonzero images. This is a construction obstruction on
a formal tape, not a counterexample to integer H1 exclusion.

Shorter windows avoid this hypothesis. For the same unit-gap Thue
tape, c_(S_j)=2^(j-1) for j>=1 and other c_k=0. At order N=2n+1,
the best returned rational kernel-basis image in the following finite
domain has the stated primitive valuation and coefficient-norm bit
length. Each uses the complete coefficient gcd and a compatible bank
residue; these are witnesses, not global minima.

| n | N | Valuation | Norm bits | Margin lower bound |
| --- | --- | --- | --- | --- |
| 4 | 9 | 11 | 5 | 6 |
| 8 | 17 | 22 | 15 | 7 |
| 12 | 25 | 31 | 25 | 6 |
| 16 | 33 | 42 | 35 | 7 |
| 24 | 49 | 60 | 54 | 6 |
| 32 | 65 | 80 | 83 | -3 |

The [carry-weight construction](carry_weight_lift.md) retains a
different, bivariate height argument and its exact-root alternative.
Neither finite table supplies its missing cofinal second image or
admissible-root theorem.

## Reset-index Pade forms recover the affine-tail family

For unit gaps let c_j=eta*2^T_j/a^S_(j+1), u_j=sum_(l<j)c_l and
F(z)=sum c_j z^j. A homogeneous [r-1/r] Pade pair QF-P=0 mod
z^(2r) produces Q(1)X+P(1). Put v_j=q_(r-j). Its tail equations
make v a null vector of (c_(i+j))_(0<=i<r,0<=j<=r).

Subtracting adjacent rows of det(X+u_(i+j)) leaves that same
matrix. When it has row rank r, cofactor expansion gives a scalar
multiple of

    X sum_j v_j+sum_j v_j u_j=Q(1)X+P(1).

Thus this replacement is the unsampled normalized affine-tail family,
distinct from the original nonlinear moments and the odd-index source
above. At Thue order r=2, c_1^2=c_0*c_2 and every denominator has
q_0=0, so a normalization q_0=1 fails. The homogeneous version is
essential even in this finite calibration.

## Growing-dimensional error and the real-place rescaling

For an actual positive unit-gap prefix at multiplier three, the split
coordinates are 3^S_N M and 2^T_j*3^(S_N-S_(j+1)), j<N. Their
outside-{2,3} product is out(M). Let H be their ordinary maximum.
Any proposed uniform inequality

    out(M)*2^(-T_N)>=C_(N+1)(epsilon)*H^(-epsilon)

must accommodate the actual seed-one cycle. There d_j=g_j=M_j=1,
the sum is 4^N, and H=4^(N-1) for N>=5. Therefore, with
E=-log2 C and 0<epsilon<1,

    E_(N+1)(epsilon)>=2(1-epsilon)N+2epsilon.

This rules out sublinear errors. It is compatible with a subquadratic
error; that growing-dimensional input remains open. General gaps
require their own outside-prime bookkeeping, and negative deposits
do not preserve the positivity used here.

For a bounded-noise unit-gap ramp define the real tail
U_j=sum_(l>=j)2^(T_l-T_j)/3^(S_(l+1)-S_j). If one integer M
realizes the tape, then, with zeta=M+U_0,

    zeta*3^S_j/2^T_j=M_j+U_j.

Here U_j=3^(-d_j)(1+o(1)), but T_j-S_j=j+d_j-d_0. When this
last quantity is nonnegative, conversion to fixed powers yields

    {zeta*(3/2)^S_j}={2^(j+d_j-d_0)*U_j}.

The small shadow is rescaled. At Thue j=12, d_j=5,
U_j is approximately 0.00466409688416 while the fractional part on
the right is strictly between 0.66625340049 and 0.66625340050.
The enclosure follows by exact rational summation and a geometric
bound from consecutive-term ratios 2*(2/3)^d_(l+1).
Thus a small reset shadow cannot simply be imported as a fixed-ratio
small-band hypothesis. A theorem using the actual variable scales
and integer endpoints is still missing.

## Executable scope

The [interface evidence](evidence/height_interfaces.py) recomputes
these finite controls with integer, rational and certified enclosure
arithmetic. Its documented domains and command are in the
[evidence index](evidence/_index.md). No cached output or temporary
input is used. The all-order kernel classification and displayed
identities follow from the arguments above; no numerical rate is
promoted to an asymptotic theorem.
