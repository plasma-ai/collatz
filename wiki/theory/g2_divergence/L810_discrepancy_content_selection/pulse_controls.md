---
name: theory/g2_divergence/L810_discrepancy_content_selection/pulse_controls
title: Qualified successor windows, a trapped family and an affine repair
desc: |
  Four actual low-score successor windows. Whole filtered and affine
  families fail on two inputs; different exact constructions pay direct
  integer escapes at those same levels.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Qualified successor windows, a trapped family and an affine repair

***

These are author constructions by Plasma AI applying
[L810's exact constructors](_index.md). They use the literal periods
of the earlier L809 pulse example, but specify the entire enlarged
prefix through3R. No unspecified continuation is treated as fixed data.

## Three literal prefixes

Let l_1,...,l_128 be the 128 primes from1009 through1949 listed in
`evidence/assets/windows.json`. Put

```text
r0=sum_i(l_i-1)=186916, d=r0+1=186917,
N=3r0+1=560749, R=floor(N/2)=280374,
b_n=1-2 sum_i 1_(n=N mod l_i),
C=product_i(1+X+...+X^(l_i-1)), G=(1-X)C,
B=sum_(n>=0)b_n X^n=P/G.
```

For t_i=N mod l_i, direct geometric summation gives

```text
P=C-2 sum_i X^(t_i) product_(h!=i)(1+...+X^(l_h-1)),
deg P<=r0<d, G(0)=1, G(1)=0, leading(G)=-1.
```

The least pair product1009*1013=1022117 exceeds every |n-N|
for0<=n<=3R=841122. Thus two pulses coincide only at n=N
in that interval. There b_N=-255; everywhere else b_n is a sign.
For k in{0,1,13}, define the ENTIRE finite prefix by

```text
a_N=1,
a_(N+j)=-1 for1<=j<=k,
a_n=b_n at every other n in[0,3R].
E_k=256-2(X+...+X^k), with E_0=256.
```

All proposed changed positions N+j with1<=j<=13 originally have
b_(N+j)=1. The literal identity is

```text
F=B+X^N E_k mod X^(3R+1).                              (1)
```

It follows for every coefficient, not just sampled positions, that
[GF]_j=0 for d<=j<N and [GF]_N=256. This supplies the L810
prefix with L=r0. Both modular units hold over5 and23, and

```text
L_p(N-2)<=186916<373832<=L_p(N-1),
N1=560747, ceil((N1+1)/2)=280374=R.                    (2)
```

The triangular pivot proves full rank R. Nontrapping also holds
for all three prefixes, including the one with no escaping filtered
output. Indeed an affine row representation of the ones vector
would, after reversal and differencing, give a recurrence of order
at most R-1-u on3R-u-1 differences, for some0<=u<R. That
prefix includes the post-jump2R terms in(2), whose complexity
exceeds R. The contradiction proves augmented rank R+1.

The complete signed scan on EACH of these three enlarged prefixes
gives

```text
max(1750t-231(i+k))=23912 at(i,k,t,sigma)=(19,29,20,+1).
```

The longest signed agreements are respectively2016,1011 and1008.
The checker includes both signs, every lag, all starts and the
boundary at3R. Since243^250>2^1981,

```text
250 E_R<23912<25R=7009350.
```

Thus these are actual full and untrapped low-score jump windows.
The analytical [bounded-score extension](../L809_principal_block_certificate/bounded_score_extension.md)
applies to each finite prefix, producing an aperiodic continuation
with eventually E_r<r/10. This is an existence statement about
each fixed continuation, not unbounded recurrence of these windows.

## A paid inverse on the unchanged pulse tail

For k=0, all R discrepancies are256 times the coefficients of G.
L810(a) therefore has delta=256 and U=G mod X^R.
The polynomial is explicitly

```text
h=sum_(i=0)^(R-1)a_(N+i)X^i,
Q_0=256-G((h/G) mod X^R), Q_0(1)=256.                 (3)
```

Its cost is bounded without a dense matrix or a large computed
inverse. Every l_i<2048, so

```text
W(G)<=2 product_i l_i<2^1409.
1/G=(1-X)^127 / product_i(1-X^(l_i)).
I_R(G)<=2^127 product_i(1+floor((R-1)/l_i))<2^1279.   (4)
```

For the last inequality each of the128 factors is less than512.
The product overcounts the nonnegative geometric-series monomials
of total degree below R, which is sufficient for the one-norm
bound. L810(a) gives H(Q_0)<256+2^2688<2^2689<2^R.
This is a direct integer escape over both primes at the new level.

## One extra sign destroys common content and has a paid repair

For k=1, the first two discrepancies are

```text
e_0=256, e_1=256*127-2=32510.
```

Thus256 does not divide e_1. The normalized integer U of part(a)
does not exist. This failure of the common-content hypothesis is
qualified by(2) and the complete score, not an arbitrary continuation
outside the required class.

Put f=1+X^1008 and E=256-2X. Since
b_(N-1)=1 and b_(N-1009)=-1,

```text
[fB]_(N-1)=0, f(1)=2, E(1)=254.
```

The filtered constructor gives the explicit integer polynomial

```text
A=G tail_N(fB),
Q_1=Ef-G((A/G^2+Ef/G) mod X^R), Q_1(1)=508.           (5)
```

The latter is3 modulo5 and2 modulo23. All coefficients b_n
used in A have absolute value at most255. With W(f)=2 and
H(f)=1, (4) and the general bound give

```text
H(Q_1)<=258(1+W(G)I_R(G))+510 W(G)^2 I_R(G)^2
       <2^5386<2^R.                                  (6)
```

The actual output degree is at most d+R-1=467290<2R.
Thus loss of common content does not imply expensive selection.
Every consumed property is paid for the same literal window.

## A whole filtered family that primitive normalization cannot repair

For k=13, E=256-2(X+...+X^13) and E(1)=230. Consider
EVERY nonzero integer f with

```text
deg f<d-13,
[fB]_(N-j)=0 for1<=j<=13,                              (7)
```

and its filtered Q of L810(b). These outputs exist, are nonzero,
and all their primitive normalizations have coordinate sum divisible
by BOTH5 and23. There is no height restriction in this assertion.

To prove it, fix either p and write f=p^t f0, with f0 not zero
modulo p. The construction is integer-linear in f, so Q=p^t Q0.
If every coefficient of Q0 were divisible by p, reducing
Q0=E f0-G v0 modulo p would imply E f0=G v0. But E(0)=256
is a p-unit, G has unit leading coefficient and degree d, while
deg(E f0)<d. This is impossible. Therefore the coefficient
content of Q has exactly the same p-adic valuation t as that
of f. Since

```text
Q(1)=230 f(1),
```

division by the full coefficient content still leaves a factor p
in its sum. The identical degree argument over Q proves Q!=0.
This covers the entire family(7), not a chosen basis or pivot.

The boundary condition does not itself force f(1)=0 modulo p.
An explicit supplied filter is

```text
f=-11+sum_(j=1936)^1948 X^j, f(1)=2.                  (8)
```

For1<=t<=13, b_(N-t)=1. Among the13 indices t+j in
[1937,1961], exactly one,1949, is a multiple of a listed prime:
the preceding listed prime is1933, and twice the least is2018.
Thus sum_(j=1936)^1948 b_(N-t-j)=11, proving every boundary
equation in(7). Here W(f)=24,H(f)=11 and W(E)=282.
The height bound even gives H(Q)<2^5390<2^R, but Q(1)=460
and every primitive normalization remains trapped. The obstruction
is the error polynomial's evaluation, not unpaid height of this filter.

The same window is full and untrapped by(2). The next construction
leaves the family(7) and pays an integer escape directly.

## An affine boundary correction repairs the same thirteen-change window

Write J=128-X-...-X^13, so E=2J. Let

```text
S=sum_(i=0)^(R-1) b_(N+i)X^i=JZ+T, deg T<13,
T=sum_(i=0)^12 t_i X^i, t_13=0,
c_j=t_(14-j)-t_(13-j), 1<=j<=13,
f=sum_(j=1)^13 c_j(X^(1949-j)-1).                     (9)
```

All these are exact integer operations; J has leading coefficient-1.
The isolated pulse calculation used for(8) gives

```text
[fB]_(N-j)=-2c_j, 1<=j<=13, f(1)=0.
D_f[i]=-sum_(j=1)^(13-i)[fB]_(N-j)
       =2 sum_(j=1)^(13-i)c_j=-2t_i.                 (10)
```

Thus f satisfies the affine boundary equation, rather than the
zero boundary of(7). L810(c) constructs

```text
A=G tail_N(fB), W0=2+Jf,
Q_13=W0-G((A/(2G^2)+(Z+W0)/G) mod X^R), Q_13(1)=2.  (11)
```

Here every b_n is odd, so A/2 is integral. Degree f<=1948,
degree W0<=1961<d, and the output has degree at most467290.
The remainder T is nonzero: otherwise J would divide S, forcing
128 to divide its constant coefficient-255. Thus f is nonzero.
Equations(9)--(11) specify the whole polynomial without an unpaid
rational lift or an assumed saturation. Both primes escape.

It remains to pay division by J, which is no longer a scalar
inverse. On polynomials of degree below13 put
||u||_3=sum_(j=0)^12 |u_j|3^j. In Z[X]/(J),

```text
X^13=128-X-...-X^12,
128+sum_(j=1)^12 3^j<3^13.
```

Thus multiplication by X, followed by the canonical integer
remainder, has norm at most3. In a Horner division step, if t
is the previous remainder and a its degree12 coefficient, then

```text
q_new=Xq-a, t_new=(Xt+aJ)+s,
```

where s is the next coefficient of S. Induction shows that the
remainder of X^n has norm at most3^n, and its quotient has norm
at most(n-12)3^(n-13) for n>=13. The latter follows from
|a|<=3^(n-12) in the next step. Since S_0=-255 and every
other S_i is a sign, R>=6 gives

```text
H(T)<=||T||_3<=255+sum_(i=1)^(R-1)3^i<3^R,
H(Z)<R 3^R.                                         (12)
```

These estimates are for the full integer quotient and remainder.
They are not a determinant product or a bound on degree alone.
Equation(9) gives H(f)<2*3^R and W(f)<52*3^R. Hence
H(W0)<284*3^R. With K=255 and(4), L810(c) now gives

```text
H(Q_13)<3^R[284+6630 W(G)^2 I_R(G)^2
                         +(R+284)W(G)I_R(G)]
        <3^R 2^5390<2^(2R).                          (13)
```

The last strict inequality follows from3^5=243<2^8 and
2R>5*5390. All full/untrapped ranks, the actual jump and
complete low-score qualification were already proved on this
same window. Thus the trapped filter family has a paid direct
repair, not an all-witness obstruction.

The exact quotient remainder in(9) can be computed with thirteen
integer registers. The evidence reconstructs it by Horner division
and checks the resulting boundary equations; no dense output
polynomial is necessary for the proof or its finite input check.
This finite repair still supplies no unbounded favorable levels
of an arbitrary fixed residual source.

## A late error defeats the affine family and has a delayed inverse repair

The affine boundary equation is an additional input, even for this
rational pulse continuation. Let

```text
D={280358,280359,280360,280361,280362,280363,280364,
   280365,280368,280370,280371,280372,280373},
V=sum_(j in D) X^j, J=128-V, E=2J.
```

Define a FOURTH complete sign prefix by a_N=1, a_(N+j)=-1 for
j in D, and a_n=b_n otherwise through3R. All thirteen changed
b_(N+j) are+1. Thus F=B+X^N E exactly on the window. The same
first unit failure, actual jump and both full/untrapped ranks in(2)
hold. Its separate complete signed scan again has numerator23912,
with longest agreement2016. The same strict low-score inequality
therefore holds on this entire prefix.

Here e=deg J=280373 exceeds c=deg C=186916. Set
S=tail_N(B) mod X^R and T=S mod J, with the integer remainder.
There is NO rational f with f(1)=0, deg f+e<=2R and D_f=-2T.
This is a failure of the whole affine ansatz, regardless of height.

Indeed f=(1-X)u gives fB=uP/C. Since both deg f and deg(Jf)
are below N, the two tails have proper representations

```text
tail_N(fB)=K/C, tail_N(JfB)=L/C, deg K,deg L<c.
```

Consequently D_f=-2T would force

```text
L=JK-2CT, deg L<c.
```

Because e>c, the remainder of 2CT modulo J would then have
degree below c. Integer remainder commutes with reduction modulo5:
J has leading coefficient-1. The exact retained certificate is

```text
[X^186916]((2C(S mod J)) mod J)=3 mod5.              (14)
```

The checker reconstructs C, S and J from the literal periods and
positions and performs both polynomial divisions in F_5[X]. Thus
(14) proves a nonzero coefficient at degree c, contradicting the
necessary condition even over Q. No rank guess or chosen filter is
being treated as a proof of this family failure.

The delayed inverse gives a much cheaper repair at the SAME level.
Since min D=280358 and2 min D>=R, one has V^2=0 modulo X^R.
L810(d) with c=2, lambda=128 and k=1 gives

```text
h=tail_N(F) mod X^R,
Q_late=32768-G((h(128+V)/G) mod X^R),
Q_late(1)=32768,
H(Q_late)<=32768+141 W(G)I_R(G)<2^2696<2^R.          (15)
```

The output is integral, has degree at most467290 and satisfies every
original kernel equation. Both primes escape. The obstruction in(14)
therefore separates sufficient constructors; it is not an all-kernel
height lower bound. Dense errors beginning early and extending across
the window are not covered by this one-term inverse estimate, and no
source-uniform occurrence assertion is inferred from these four controls.

**Verification record.** Author proof plus a rerunnable complete
finite input check. The large polynomials in(3),(5),(11),(15) are exact
coefficient formulas; their order and height are proved above.
The checker does not claim to materialize their large coefficient
arrays. It reconstructs every sign, verifies the literal hypotheses,
the four entire collision domains, the filters, degrees, integer
height bounds and prime characters, and tests the polynomial
identities on complete small examples.
