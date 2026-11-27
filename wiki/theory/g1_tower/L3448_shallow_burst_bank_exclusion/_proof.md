---
name: theory/g1_tower/L3448_shallow_burst_bank_exclusion/_proof
desc: Repeated shallow blocks compress to two quadratic ladders with a positive original-bank polynomial at every order.
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:00:00Z
---

# theory/g1_tower/L3448_shallow_burst_bank_exclusion/_proof

***

## A word with infinitely many shallow anchors

Let the deep runs have depths

    D_i=15i+3,  i>=0.

After deep run i, put 7i shallow runs of depth two. Every even gap between
consecutive runs has length one. Thus the word begins with a deep depth 3,
then deep depth 18, seven depth-two runs, deep depth 33, fourteen depth-two
runs, and so on. No positive-integer realization is assumed.

Let c_i be the deep anchors, e_i their exits. The elapsed gap from e_i to
c_(i+1) is 1+21i, and the next deep score at that exit is

    Q_i=3D_(i+1)-2(1+21i)=3i+52.

The deep-anchor scores B=3D-2c satisfy

    B_(i+1)-B_i=Q_i-5D_i=37-72i<0,  i>=1.

The largest intervening depth-two score is 4-2e_i, strictly below the next
deep score Q_i-2e_i. Consequently, after the finite initial segment, exactly
the deep anchors are pd anchors and Q_i is their actual positional clearance.
The minimum pd depth in deep block i is ceil((3i+52)/5), which tends to
infinity. This is positional H1, with infinitely many depth-two anchors.
The word multiplier tends to infinity: each shallow 110 block has multiplier
9/8, each deep run followed by its zero has multiplier at least 27/16, and
within a completed block the downward factor is bounded by two. This word
has infinitely many shallow anchors even though all sufficiently late pd
depths tend to infinity.

## Compression is an exact original-bank identity

For the complete anchor list let g_j=1 and use the original parameter series

    Phi(X)=sum_j 2^j X^(e_j),  e_0=0,
    e_j=sum_(1<=h<=j)d_h.

The reset identity gives Phi_2(2/3)=-27 rho, since the initial depth is three.
Here rho is the compatible bank of this one tape. A positive integer realizing
the tape would have rho=M>0.

At deep index i write a_i for the support exponent and G_i for the number of
preceding gaps. Direct summation gives

    a_i=29 binom(i,2)+18i,
    G_i=7 binom(i,2)+i.

The shallow terms following deep i form the exact geometric block

    2^G_i X^a_i sum_(r=0..7i)(2X^2)^r.

Multiply by the *actual* polynomial 1-2X^2. Only the two endpoints of each
block remain. The infinite identity is

    Psi(X)=(1-2X^2)Phi(X)
          =1+sum_(i>=1)2^G_i (X^a_i-X^(a_i-D_i+2)).       (7)

At x=2/3 the multiplier is 1/9, a positive real number and a dyadic unit.
There is no discarded denominator or source change:

    Psi_2(2/3)=-3 rho.                                    (8)

For the real value, successive terms of Phi(x) have ratio
2x^d<=8/9, because every depth is at least two. Hence

    1<=Phi_R(x)<=9,  and  1/9<=Psi_R(x)<=1.               (9)

All series converge at both the real and dyadic places. Finite geometric-block
identities justify (7) at both places; the real value is not identified with
the dyadic value.

Put

    r=2^36/3^29,  a=2^19/3^18,  b=2^4/3^3,  c=3/2,
    T(z)=sum_(i>=0)r^binom(i,2) z^i,
    F(z)=T(az)-c T(bz)+c.

Then F(0)=1 and (7) gives F(1)=Psi(x), separately at each place. In
particular F_2(1)=-3rho, whereas F_R(1) is in [1/9,1]. The useful exact
inequalities are 0<r<1/512 and 0<a<b<1.

## Re-derived two-ladder cancellation

For any n>=1 set m=4n and L=5n. Define

    S(t)=product_(k=m..m+n-1)(1-a r^k t)(1-b r^k t)
         =sum_(j=0..2n)s_j t^j,
    q_j=s_j r^(-binom(j+1,2)),
    Q(z)=sum_(j=0..2n)q_j z^j,
    P(z)=[Q(z)F(z)]_(degree<m).

For ell>=m the convolution coefficient is

    R_ell=r^binom(ell,2)
      [a^ell S(a^(-1)r^(-ell))
       -c b^ell S(b^(-1)r^(-ell))].                      (10)

There is no contribution from the additive constant c here, since ell>2n.
For m<=ell<L, each bracketed summand has the factor 1-r^(ell-ell), so
R_ell=0. Thus QF-P has order at least L. This is an exact construction of
one actual rational pair, not a dimension count or an unspecified kernel row.

## Full denominator cost

Each expanded term of q_j has an r-exponent sum(k)-binom(j+1,2), with j
indices selected from the multiset containing two copies of m,...,m+n-1.
Every such exponent is nonnegative. A term contributing to the coefficient
of z^i in P has r-exponent

    binom(i,2)+sum(k)-ij,  0<=j<=min(i,2n),  i<m.       (11)

These exponents are nonnegative and at most

    H=binom(m-1,2)+n(n+1)=9n^2-5n+1.

For completeness: for fixed i all k-i are positive, so the maximum uses the
largest possible number j=min(i,2n) and the largest indices. For i<=2n
these maxima increase with i. For 2n<=i<m the maximum is the convex
quadratic binom(i,2)+2nm+n(n-1)-2ni; its largest endpoint is the one at
i=m-1. The difference between that endpoint and the value at 2n is
binom(m-2n-1,2)>=0. This also bounds Q, whose terms occur at i=j. The
extra constant cQ in P uses only Q's exponents.

The total a,b-degree of a term of P_i is at most i; for Q_j it is j.
The ternary denominator of a is 3^18 and that of b is 3^3. There is no
binary denominator in Q or P: for k>=1, c b^k has numerator 3*2^(4k-1),
and F_0=1. Therefore the *odd integer*

    K=3^V,  V=29H+18(m-1)=261n^2-73n+11               (12)

clears every coefficient of P and Q. No primitive-content gain is used.
The full clearing cost (12) is charged in the norm bound below.

## Exact common error valuation

For ell>=L put

    E_ell=binom(ell,2)+2nm+n(n-1)-2n ell.

In each factor of (10), the nonconstant term has negative dyadic valuation:
36(k-ell)<=-36, and even adding v2(a/b)=15 keeps it negative. Thus the
valuation of every factor 1-u is exactly v2(u). The first bracketed summand
of (10) has valuation

    36E_ell+19ell-15n,

and the second has valuation

    36E_ell+4ell+15n-1.

Their difference is 15(ell-2n)+1>0, so the second is the unique lower term.
Moreover E_(ell+1)-E_ell=ell-2n>0. Therefore the coefficient at ell=L is
also the unique least-valued coefficient in the convergent error sum at z=1.
With J=E_L=binom(5n,2)-n(n+1),

    v2(Q(1)F_2(1)-P(1))
      =e=36J+35n-1=414n^2-91n-1.                       (13)

Multiplication by K loses no valuation because K is odd. This is an exact
error calculation, not a lower bound inferred from a finite tail.

## Positive evaluation sign, with an explicit uniform bound

The r-exponent of each term of q_j is at least
j(m-(j+1)/2)>=2nj, while a,b<1. Hence

    delta=sum_(j>=1)|q_j|
      <=(1+r^(2n))^(2n)-1
      <=4n r^(2n)<=4r^2<1/65536.

The second inequality follows from exp(t)-1<=2t for 0<=t<=1; here
t=2n r^(2n)<=2r^2. The last bound uses n r^(2n)<=r^2.
In particular 0<Q(1)<2 and Q(1)>1-delta.

For k>=1, |F_k|<= (1+c)r^binom(k,2). Since P is the truncation below m,

    |Q(1)F_R(1)-P(1)|
      <=(1+delta)(1+c)r^binom(2n,2)/(1-r^(2n))
      <1/100.

Together with (9), this gives

    0<(1-delta)/9-1/100 < P(1) < 2.                    (14)

Thus both evaluated integers A_n=K P(1) and B_n=K Q(1) are strictly
positive and less than 2K, for every n>=1. Positivity is proved from the
actual compressed coefficients. Formal nonrationality or evaluation rank is
not being substituted for it.

## The original positive bank is excluded at every order

If rho=M were a fixed positive integer, then (8), (13) give

    0<A_n+3M B_n<2K(1+3M),
    v2(A_n+3M B_n)=e.

Consequently

    e<=V log2(3)+log2(2(1+3M)).                         (15)

But

    e-V log2(3)
      =(414-261log2(3))n^2
        +(73log2(3)-91)n-1-11log2(3) -> infinity.

The quadratic coefficient is positive by the exact integer comparison

    2^46=70368744177664 > 68630377364883=3^29.

This contradicts (15) for any fixed M. The compatible bank of this particular
infinite shallow-burst tape is **not a positive integer**. The same proof,
after multiplying by the fixed denominator, excludes every positive rational
bank. Irrationality of the bank is not asserted: the positive sign is used
only to exclude the positive rational alternative.

An arbitrary fixed original prefix is paid explicitly. If

    rho_s=(3^S_s M+E_s)/2^T_s

is the starting bank of this tail, the actual original-bank linear polynomial
is

    W_n(M)=2^T_s A_n+3E_s B_n+3^(S_s+1) B_n M.

It is nonzero and positive at every positive M, has valuation e+T_s on a
putative compatible integer orbit, and obeys

    W_n(M)<2K[2^T_s+3E_s+3^(S_s+1)M].

After dividing the inequality by 2^T_s, its additional cost is the fixed
factor 2[1+3(E_s+3^S_s M)/2^T_s]. Both E_s and the initial-depth factor are
retained. Thus a finite arbitrary prefix does not affect the contradiction.
No unrelated positive residue, rational family or dyadic realization replaces
the one original integer in this argument.

## Controls and current verification

The constant-bank controls do not pass the positive-root step. For the
3x+1 depth-one/gap-one cycle, the cancelling factor at 2/3 is 1-2x=-1/3,
so the required common positive sign fails. For the 3x-1 depth-two/gap-one
cycle, the factor is 1/9, but the bank identity has the *opposite* toll sign:
the compressed value is +M, and at M=1 the linear form vanishes. For the
5x+1 depth-two/gap-three cycle, its factor at 2/5 is 1-8x^2=-7/25; its
constant compressed value is 7, again exactly consistent with bank one.
Thus the proof uses the actual +1 sign and the multiplier-three real
inequalities. It preserves the original cyclic controls and the retained
Delta(s)=9(s-7)/4096 identity.

The complete argument above is author-recorded. It proves positive rational
bank exclusion only for the specified tape and every fixed prefix. Its
geometric word property is not a counterexample to the integer conjecture.
The exact evidence reconstructs the anchor word, the compressed terms and
the Gaussian pairs. The infinite valuation and norm bounds are the written
argument, not an extrapolation from finite cases.
