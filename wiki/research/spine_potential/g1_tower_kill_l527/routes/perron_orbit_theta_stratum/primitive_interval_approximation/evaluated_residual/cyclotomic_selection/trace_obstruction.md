---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/trace_obstruction
title: A binary trace obstruction to cyclotomic denominators
desc: |
  Finite-field trace words force a high-order modular pole. They
  exclude every dyadic cyclotomic-composition denominator at the
  enlarged degree, including a phase in the required formal branch.
tags: []
sources: []
created: 2026-10-21T02:51:44Z
updated: 2026-10-21T02:51:44Z
---

# A binary trace obstruction to cyclotomic denominators

***

This author-recorded argument by Plasma AI refutes the uniform row
supplier for the explicit class (1) of
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/_index|cyclotomic
denominators]]. That class has a valid signed value bound; it is
not large enough to supply every binary window. No rational
literal seed, failure of every affordable row, or solution of
L527 is constructed here.

## Parameters and conclusion

Let M,L_0,L,e be integers satisfying

```text
M/2<=L_0<=L<M,
e>=2,   h=1+e(e+1)/2,   N=(3^e-1)/2,
L+h<M,   phi(N)>2L,   N/2>M-L_0-1.                  (1)
```

There is a periodic binary word such that every length-M
coefficient window, at every phase, has the following property:
there is no nonzero integer row (P,Q) with degree at most L,
contact QH_M-P=0 modulo z^M, and

```text
Q=gamma z^w product_i Phi_(m_i)(2^(u_i) z^(v_i)),      (2)
gamma in Q\{0}, w>=0, u_i in Z, v_i,m_i>=1.
```

Moreover, at least one phase has lambda_1<=L_0 in the
reduced-degree conventions lambda_0+lambda_1=M of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|supplied
order-module interface]]. All coefficient-height bounds are
irrelevant to this exclusion: no row of form (2) exists even
with unlimited height.

For the logarithmic parameters, take L_0=floor(5M/8) and
any L=5M/8+o(M) with L>=L_0. Choose e=O(log M) so that
N>8L^2. The elementary bound phi(N)>=sqrt(N/2) gives
phi(N)>2L; also h=O((log M)^2) and (1) holds for all
sufficiently large M. Thus the failure persists with the
allowed sublinear degree slack. This is a pointwise failure
of the proposed uniform supplier, not a claim about rational
seeds of the constructed words.

## An exact binary word

In the finite field F_(3^e), choose a primitive element g.
For every integer j put

```text
a_j=Tr_(F_(3^e)/F_3)(g^j),
s_j=1+a_j^2 in {1,2},
t_j=s_j/s_0 in F_3.
```

Here s_0 is always nonzero. Set b_j=0 if t_(j+1)=t_j and
b_j=1 otherwise. Define the integer coefficients by
c_0=1 and c_(j+1)=2^b_j c_j. Then c_j modulo 3 is exactly
t_j, so the construction uses the discrete ratios one and
two, not a continuous relaxation.

Since g^N=-1, the s_j and the b_j have period N. The
finite-field generating function of the s_j is

```text
1/(1-z)
 +sum_(0<=i<e) 1/(1-g^(2*3^i) z)
 +2 sum_(0<=i<j<e) 1/(1-g^(3^i+3^j) z).             (3)
```

The h bases in (3) are all distinct. Their exponents below
3^e-1 have distinct base-3 expansions: a single digit 2,
two digits 1, or zero for the base 1. All coefficients in
(3) are nonzero. Therefore its reduced denominator B(z)
has degree h, and each displayed pole survives. Frobenius
permutes the bases, so B and the reduced numerator A lie
in F_3[z]. After division by s_0, the same is true for
the series of t_j. In particular, B has a root

```text
zeta=g^(-2),   ord(zeta)=N,   A(zeta)!=0.             (4)
```

At another phase i, the coefficient of each base in (3)
is multiplied by a nonzero power of that base and by
1/s_i. Its denominator and the pole (4) remain unchanged.

## Why a short row must contain the pole

Suppose an integer row with denominator (2) existed. Remove
its common power of 3 from Q and P. This is legitimate:
P is the degree-at-most-L part of QH_M, so every common
factor of the coefficients of Q also divides those of P.
Clearing powers of 2 from each factor in (2) gives an
integer polynomial whose constant and leading coefficients
are powers of 2 up to sign. Thus reduction modulo 3 of the
resulting Q is nonzero, has unchanged degree, and has the
form

```text
Q_bar=epsilon z^w product_i Phi_(m_i)(epsilon_i z^(v_i)),
epsilon,epsilon_i in {1,-1} subset F_3.
```

The reduced row satisfies Q_bar A-P_bar B=0 modulo z^M.
Its degree is at most L+h<M, so it is the zero polynomial.
Since gcd(A,B)=1, B divides Q_bar. In particular Q_bar
vanishes at zeta. This argument does not reduce q modulo 3;
q has a power of 3 in its denominator and no such reduction
is being used.

Some factor Phi_m(epsilon z^v) must therefore vanish at
zeta. Write m=3^j m' with 3 not dividing m'. The roots of
Phi_m modulo 3 have order m': when j>0 its reduction is
Phi_(m')^(phi(3^j)), and when j=0 it is Phi_m itself.
It follows that zeta^v has order dividing 2m', and hence
N divides 2m'v. Euler's totient gives

```text
phi(N)<=phi(2m'v)<=v phi(2m')<=2v phi(m')<=2v phi(m).
```

The factor would have degree v phi(m)>=phi(N)/2>L,
contradicting deg Q<=L. This proves the all-phase exclusion.
For completeness, phi(N)>=sqrt(N/2) follows prime by
prime: (p-1)p^(a-1)>=p^(a/2) for odd primes p, and the
factor for p=2 loses at most sqrt(2).

## A phase in the required reduced-degree branch

It remains to show that the example is not confined to the
complementary formal-degree branch. The number of ones in
one period of the bits is

```text
H=2*3^(e-2),   gcd(N,H)<=2.                           (5)
```

Indeed, the linear functionals Tr(x) and Tr(gx) on the
e-dimensional F_3 vector space are independent. If a nonzero
linear combination vanished, multiplication by its nonzero
coefficient would imply that Tr vanishes identically. The
trace polynomial has degree 3^(e-1)<3^e and is nonzero,
so this is impossible. Each of the four pairs in F_3^2
having exactly one zero has 3^(e-2) preimages. None is the
zero field element. These are exactly the sign changes in
the full cycle g^j, whose length is 2N. The half-period
symmetry x to -x divides that count by two, proving (5).

Over Q, the infinite coefficient series is consequently

```text
F(z)=A_N(z)/(1-2^H z^N),   deg A_N=N-1.              (6)
```

Every irreducible factor of the reciprocal binomial
X^N-2^H has degree a positive multiple of N/gcd(N,H).
One direct proof uses an extension of the 2-adic valuation:
every root has valuation H/N, so the constant coefficient
of a monic rational factor of degree j has valuation jH/N.
That coefficient is a nonzero integer, forcing
N/gcd(N,H) to divide j. Since F is not a polynomial,
its reduced denominator retains at least one such factor.
Its degree is therefore at least N/2.

Put r=M-L_0-1. Suppose, to the contrary, that every phase
had a nonzero degree-at-most-r order-M row. At phase i
factor its common initial power z^(v_i), and let F_i be
the resulting rational model. Then

```text
deg F_i<=r-v_i,
F_i agrees with the normalized coefficient series to order M-v_i,
the denominator of F_i is nonzero at 0.
```

The normalized series at adjacent phases obey
F_actual,i=1+2^b_i z F_actual,i+1. Clear denominators in
F_i-1-2^b_i zF_(i+1). The resulting polynomial has degree
at most 2r-v_i-v_(i+1)+1 and order at least
min(M-v_i,M-v_(i+1)+1). Since L_0>=M/2 implies
M>=2r+2, the order exceeds the degree. Thus

```text
F_i=1+2^b_i z F_(i+1)                                (7)
```

exactly. Choose the models periodically in i; their input
windows repeat after N. Iterating (7) around the period
identifies F_0 with (6). But deg F_0<=r<N/2, a
contradiction. At least one phase therefore has
lambda_0>=M-L_0, equivalently lambda_1<=L_0 under the
supplied degree-sum identity. The leading zero powers and
their contact losses are included in this argument.

## Exact enlarged-degree witness

The retained instance uses the first fitting shifted-plateau
parameter n=11 and the field polynomial

```text
d=17, k=2048, M=1928, L_0=1205,
L=L_0+ceil(M/sqrt(d))=1673,
e=17,   f(X)=X^17+2X+1 in F_3[X],
h=154, N=64570081.
```

Here M<=k-1, so the window fits at the specified shifted
start. The exact evidence verifies irreducibility and
primitivity of f, regenerates the 1927 bits determining
H_M, and checks the rational function (3), including the
noncancelled pole. The last run's bit, which does not enter
H_M, may be chosen arbitrarily. It also verifies
N>8L^2 and L+h<M.

Phase zero itself is in the required branch. With c_j
reduced modulo 5, the matrix

```text
(c_(n-j))_(723<=n<1928, 0<=j<=722)
```

has rank 723. Thus there is no nonzero characteristic-zero
row of degree at most 722. The degree-sum identity gives
lambda_1<=1205. This finite rank calculation is an explicit
witness for the phase, not the proof of the all-parameter
statement above.

## The small modular recurrence does not lift

A separate replacement would lift the degree-154 modular
denominator B to an integer row of the same degree. Even
its first necessary step fails on the retained word.
Every such row whose constant denominator coefficient is
a unit modulo 3 reduces to a scalar multiple of B, by the
same degree-and-contact argument used above.
Normalize Q(0)=1 modulo 9 and write

```text
Q=B+3Delta modulo 9,   Delta(0)=0,   deg Delta<=154.
```

The 154 contact equations at indices 155 through 308
give an invertible linear system over F_3 for Delta.
The unique solution fails the next equation, at index
309, where the coefficient of z^309 in QH_M is 6 modulo 9.
Thus there is no normalized degree-at-most-154 lift with numerator
degree at most 154. Normalization loses no possible lift
whose constant coefficient is a unit modulo 3.

This is a specific modular lifting failure, not a height
lower bound for all larger-degree lifts. It excludes neither
an affordable general row nor a useful noncyclotomic common
value. The replacement must retain the full integer contact
conditions instead of treating the small modular recurrence
as their certificate.

## Verification and remaining route

The proof and computations are author-recorded, without
independent verification. The only supplied mathematical
interface used for the branch is lambda_0+lambda_1=M;
the trace, factor-degree and gluing arguments are given
above. The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/evidence/_index|evidence
entry point]] reconstructs the fixed witness and the failed
lift from retained exact inputs. It performs no word census.

The result rules out using the class (2) as the sole
denominator supplier, even though its real-value theorem
holds. Reopening that exact supplier would require changing
its degree or algebraic class, not enlarging its coefficient
height. A useful next construction must handle polynomial
factors outside (2), or avoid the common value by a priced
evaluated correction. No such uniform construction is
asserted here.
