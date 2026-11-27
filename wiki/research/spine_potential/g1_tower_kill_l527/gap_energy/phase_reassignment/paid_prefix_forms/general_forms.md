---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/general_forms
desc: Full primitive height and nonvanishing prices for arbitrary prefix forms, with a periodic construction and its exact limitation.
tags: []
sources: []
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:10:00Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/general_forms

## 1. Complete finite comparator for arbitrary actual rows

Suppose one original positive odd integer u_0 supplies rows

    2^k_i u_(i+1) = q^D_i u_i + sigma*C_i,

with all banks odd and positive, C_i positive odd, q=3 or 5 and sigma=+/-1.
Let K_i=sum_(j<i) k_j, P_i=sum_(j<i) D_j. The full affine identity, including
every original toll, is

    2^K_N u_N = q^P_N u_0
                   +sigma*sum_(i<N)2^K_i q^(P_N-P_(i+1)) C_i.        (G1)

Choose h>=1 with D_i>=h and k_i>=h+1 throughout this finite prefix. Put

    z=2^(h+1)/q^h,
    c_i=C_i 2^[K_i-i(h+1)] q^[(i+1)h-P_(i+1)],
    F_N(X)=sum_(i<N)c_i X^i.

The c_i have nonnegative binary valuations and only q-power denominators.
The exact finite identity is

    q^h u_0+sigma*F_N(z)=2^K_N q^(h-P_N)u_N.                       (G2)

Take any rational polynomial Q, and let P be its low-degree convolution with
F_N. The tested dense construction chooses deg Q<=n, deg P<m, N=m+n and
forces coefficients m,...,m+n-1 of QF_N to vanish, with m>=n>=1 in the
implemented domain. It first solves with Q_0=1.
If that normalization is inconsistent, the homogeneous system still has a
nonzero solution; the checker chooses an explicit null vector and retains its
initial zero coefficients and their valuation. No invertibility or free
normalization is assumed. The sparse periodic construction below is another
explicit choice of Q. Both constructions keep the original toll tags in
the pairs (i,j) from Q_j c_i. These may overlap; no binary rank theorem follows.

Write a=Q(z), b=P(z), R=aF_N(z)-b. Let

    D=lcm(denominator(q^h a), denominator(b)),
    A=D q^h a, B=sigma*D b,
    G=gcd(A,B), A_0=A/G, B_0=B/G,
    L=A_0 u_0+B_0, M=max(|A_0|,|B_0|).

The definitions require (A,B)!=(0,0). These are ordinary integers, including
the whole denominator D with every prime and the whole common factor G.
There is no substitution of coefficient mass for the height M. From (G2),

    L=(D/G)[a*2^K_N*q^(h-P_N)u_N - sigma*R].                      (G3)

Writing infinity for the valuation of zero gives the guaranteed bound

    V=min(K_N+v2(a),v2(R))+v2(D)-v2(G),
    v2(L)>=V.                                                    (G4)

If the two contributions inside the minimum have unequal valuations, L is
nonzero and equality holds. Otherwise nonvanishing is a separate obligation.
It is enough that A_0 u+B_0 has no positive integer root; it is also enough to
prove nonvanishing at the fixed original u_0 by another argument. If L!=0,
then the same integer obeys

    2^V <= |L| <= M(u_0+1).                                      (G5)

For V<0 the lower bound is just weak; none is silently rounded up. For V>=0
the finite checker compares exact integers. The number V-log2 M is a useful
reported price, but the check is (G5), not a floating-point comparison.

A sequence of such forms at the same fixed source, with proved L!=0 and
V-log2 M tending to infinity, excludes that source. This is a sufficient
consumer statement. On the arbitrary actual-H1 domain it is still open and
is not claimed to be strictly weaker than L527. The ramp construction
supplies it on a precise infinite class, without using it as a premise.

## 2. Finite first tests and their exact limits

Every row in these tests is replayed as a positive integer row with one fixed
source for the entire tested prefix. The sources are different between
synthetic tests of different lengths. No inverse limit of them is assumed
to be an ordinary integer. The retained deep and CRT fixtures use their
original banks. The result files retain A_0,B_0,D,G, original source,
endpoint, all polynomial coefficients and exact valuations.

The reported gain is V-log2 M. It is not an asymptotic inference.

| Construction | N | V | bit length of M | gain |
| --- | ---: | ---: | ---: | ---: |
| deep fixture | 5 | 2565 | 812 | 1753.499 |
| deep fixture | 10 | 5135 | 4871 | 264.410 |
| deep fixture | 15 | 6163 | 4871 | 1292.410 |
| deep fixture | 19 | 9769 | 9761 | 8.801 |
| CRT fixture | 2 | 417 | 473 | -55.156 |
| affine ramp, dense Padé | 40 | 1364 | 1253 | 111.658 |
| bounded Thue--Morse perturbation of ramp | 40 | 1376 | 2321 | -944.981 |
| each depth repeated six times | 40 | 786 | 837 | -50.936 |
| logarithmic-depth tape | 40 | 841 | 798 | 43.144 |
| spatial-moment diagnostic tape | 40 | 473 | 394 | 79.594 |

Except the CRT row, these dense systems use n=floor(2N/5), m=N-n.
The CRT row has m=n=1. The deep N=15 system has no solution with Q_0=1;
the homogeneous repair works and pays its nonunit Q(z). It is therefore
incorrect to identify that failed normalization with failure of signed forms.

The synthetic tapes use d_i=16+i; d_i=16+i+tau(i); d_i=16+floor(i/6);
d_i=16+floor(log2(i+1))+tau(i), respectively, with unit gaps. Here
tau(i) is binary digit-sum parity. The moment diagnostic uses
d_i=4+floor(log2(i+1))+tau(i), g_i=floor(d_i/2), with its complete gap
toll 2^g_i-1. They are prescribed finite words, not actual infinite orbits.

For the perturbed ramp at N=40, the denominator of the rational polynomial
construction has an outside-{2,3} factor of bit length 1050. Clearing it
and then dividing the full common factor still leaves the negative gain
shown. Thus the smooth Gaussian price cannot be extended verbatim to a
bounded perturbation. This does not rule out another polynomial, shape or
signed operation.

A larger periodic sweep uses p=2 or 6, d_i=16+floor(i/p), N=60,80,120,
and n in {N/4,2N/5,N/2-1}. Every one of these tested dense choices has
negative gain. At N=120,n=48 the p=2 gain is -7021.382, with an outside
denominator factor of 7380 bits; for p=6 it is -3772.985, with 4060 bits.
This is evidence against this extrapolation, not a theorem against all
periodic constructions. The next subsection tests a repair that removes
those outside denominators exactly.

## 3. Explicit periodic repair with only powers of three

Let p>=1 and consider d_i=h+floor(i/p), g_i=1. Put t=2/3 and

    S_s=sum_(0<=i<=s)floor(i/p),
    c_s=t^S_s, z=2^(h+1)/3^h.

For s=pj+r with 0<=r<p,

    S_s=p*j(j-1)/2+j(r+1),
    c_(s+p)=t^(s+1)c_s.                                         (P1)

Choose m>=pn+1 and define

    A(Y)=product_(l=m+1..m+n)(1-t^l Y)=sum a_j Y^j,
    Q(X)=sum_(j=0..n)a_j t^[-p*j(j+1)/2] X^(pj).

For s>=pn,

    [X^s](QF)=c_s A(t^[-s-1]).                                  (P2)

Consequently m,...,m+n-1 vanish exactly. Take P as the part below m,
N=m+n. All Q coefficients are polynomials in t with integer coefficients:

    Q_(pj)=(-1)^j t^e_j G_(n,j)(t),
    e_j=(m+1)j+j(j-1)/2-pj(j+1)/2>=0.                          (P3)

The degree of this coefficient is
j(m+n+1)-(p+1)j(j+1)/2. Its contribution to P_s has degree at most

    S_s+j(m+n-s)-j(j+1)/2.

For fixed j on s>=pj this is nondecreasing in s, because its increment is
floor((s+1)/p)-j>=0. Its maximum over s<m, j<=n is therefore

    E=S_(m-1)+n(n+1)/2.

It also bounds the degrees of Q since pn<=m-1. Evaluation clears with

    H=E+h(m-1).                                                (P4)

The first residual at s=N has exact valuation

    V=S_N-n(n+1)/2+N(h+1).                                    (P5)

Successive residual valuations increase by floor((s+1)/p)-n+h+1>0.
The complete actual endpoint has valuation K_N=S_N+N(h+1), strictly
larger than V by n(n+1)/2. Thus the nonzero integer

    L=3^H[3^h u_0 Q(z)+P(z)]

has v2(L)=V. For z<=1/8, e_j>=2j, G_(n,j)(t)<=3^j, and c_s<=1
give the same bounds |Q(z)|<=6/5, |P(z)|<=48/35. Hence

    2^V<=|L|<=2*3^H(3^h u_0+1).                               (P6)

This is a genuine priced periodic correction, with no outside primes. It
does not yet provide a favorable asymptotic comparison for repeated depths.
For fixed h,p and m/n tending to a finite x>=p, its quadratic terms are

    H ~ (x^2+p)n^2/(2p),
    V ~ (x^2+2x+1-p)n^2/(2p).

When p>=2,

    (x^2+2x+1-p)/(x^2+p) < 3/2 < log2 3,

since (x-2)^2+5p-6>0 and 8<9. Therefore this displayed height estimate
has a negative quadratic margin. It cannot reproduce the ramp exclusion
at p>=2. This conclusion concerns (P6), not an optimal lower bound on all
coefficient heights after all possible common-factor cancellations.

The first exact tests also use the fully reduced integers from (G3), allowing
any common factor to help. With m=2pn and n=2,4,8,16, the p=1 gains are
4.299,11.219,23.639,52.091. For p=2 they are
-34.650,-78.036,-200.307,-567.899; for p=6 they are
-183.439,-415.053,-1021.142,-2830.816. Every outside denominator factor
is one. Thus clearing extraneous determinant factors is not, by itself,
the missing ingredient in these tested periodic cases.

## 4. Controls force the nonvanishing obligation

The full general operation is repeated on retained ordinary-integer control
prefixes in y=x+1, y=x-1 and y=3x+1. For q=5, both endpoint banks retain
2^d u=1 mod 3. The initial seed-27 positive control has paid gains
2.846,-5.248,-52.919 for N=5,10,20. The multiplier-five seed-7 control
has -3.044,-12.686,-63.982.

More sharply, the negative-toll seed-5 cycle has d=2,g=1,u_i=1 and
8u_(i+1)=9u_i-1. Dense Padé reduces to A_0=1,B_0=-1, so L=0 although
the guaranteed divisibility exponent grows as 3N. Dropping nonvanishing
would falsely exclude this actual cycle. The multiplier-five seed-1 cycle
has d=2,g=3,u_i=1, 32u_(i+1)=25u_i+7 and reduces to A_0=-1,B_0=1,
again L=0 with V=5N. Both tests explicitly reject the nonzero condition.

The ramp proof does not have this defect: its endpoint and residual
valuations are unequal, proving L!=0 independently of its coefficients'
ordinary signs. Its negative-toll version excludes only an increasing-depth
word. Its multiplier-five margin is negative. The diagnostic
Delta(u)=9(u-7)/4096 remains unchanged, in particular Delta(7)=0.

## 5. Exact remaining link

The ramp case supplies an infinite, same-source arithmetic exclusion that
was not provided by finite phase optimization. The extension to arbitrary
H1 is open at the simultaneous production of (i) nonzero integer forms and
(ii) unbounded valuation minus the fully reduced height, on cofinal prefixes
of the same source. The exact general comparator is proved; its supplier is
not. Finite positive gains on the deep or moment fixtures are not that
supplier. The bounded-perturbation and periodic tests isolate its two costs:
extra determinant denominators, and binary cancellation precision lost to
widely separated polynomial supports even after those denominators disappear.

The capacity route's signed support, global source ranks and accumulated
remainder are also still open. These arithmetic forms bypass those obligations
on the ramp class; they do not assert them in general. A useful next attempt
must change the selection of coupled original-prefix forms, or prove a new
actual-H1 restriction on the coefficient sequences, while keeping (G3)--(G5).
