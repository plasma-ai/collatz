---
name: theory/models_computation/L13106_even_block_polynomial_lifting/_proof
title: "Proof of the uniform even-block polynomial lift"
desc: "An adjacent-matching content argument and an elementary Mahler-measure estimate control every supplied polynomial lift independently of its shift."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Proof of the uniform even-block polynomial lift

[[theory/models_computation/L13106_even_block_polynomial_lifting/_index|Claim and standing]].

This is an author-derived argument, without independent verification. It
advances the lifting part of [[theory/models_computation/L11220_coupled_polynomial_schur_lift/_index|the actual-source polynomial construction]];
it does not establish L11213, irrationality of the source, or a supplier
for any of [[research/models_computation/source_arithmetic_tools/mahler/applications|the seven unchanged-original interfaces]]. In particular,
existence of a rational solution is not existence of a polynomial lift.

## Exact statement

Use the complete source, with both components,

```text
r=2/3, rho=32/27, q=1024/6561, z=2^38/3^27,
c0=-51/5, c1=(56/5)rho^5,
epsilon_l=popcount(l) mod2, E_l=sum_(i=0..l) epsilon_i,
M_l=(7*2^(28+5l)-51*3^(15+3l))/5,
w_l=r^E_l(c0+c1 rho^l)=r^E_l M_l/3^(3l+15).
```

Fix an even integer m>=2, an odd J>=1 and d>=m. In rows t=0,...,m-1
use the consecutive pivot columns i=0,...,m-1 of
K_(t,j)(Q)=Q^(tj) w_(J+t+j). Give the remaining columns integer
polynomials Y_j, m<=j<=d, of degree at most D_free and coefficient
supremum H. Take D_free and D to be nonnegative integers. Let P_i
be the unique rational-function solution of

```text
sum_(i<m) K_(t,i)P_i = -sum_(j=m..d) K_(t,j)Y_j.
```

Assume that every P_i is a polynomial, and let D bound the degree of
the entire tuple P=(P_0,...,P_(m-1),Y_m,...,Y_d). Then

```text
L P belongs to Z[Q]^(d+1),
L=2^m*3^(3d+floor(d/2)+m),
||P||_coeff,infinity <=64(D_free+1)m!3^m 2^D H.
```

These bounds do not depend on J, the degree of the pivot determinant,
or a separation of its roots from the unit circle. They charge L as a
real coefficient cost. They do not identify L with the content of the
individual specialized source pair. The zero free tuple has the zero
lift; for the height assertion one may restrict to H>0.

## The determinant and its complete integer content

Set a=m(m-1)(m-2)/6 and B=(K_(t,i))_(t,i<m). Strict rearrangement gives

```text
ord_Q det B=a,
[Q^a]det B=(-1)^(m(m-1)/2) w_(J+m-1)^m,
deg det B=sum_(t=0..m-1)t^2.
```

The reversing permutation is the unique least-degree term. All weights
are nonzero, so B is invertible over Q(Q).

Write

```text
W=r^E_J/3^(3J+15), v=m(m-1)/2,
lower=v-m/2, upper=v+m/2,
Fhat=3^(3m(m-1)+upper)*2^(-lower)*W^(-m)*Q^(-a)*det B.
```

For any permutation, let e be the sum of E_(J+t+i)-E_J over its entries.
The identity

```text
E_l=(l+1)/2+delta_l,
delta_l=0 if l odd, and delta_l in {-1/2,1/2} if l even
```

gives lower<=e<=upper. Each normalized determinant term has integer
coefficient

```text
2^(e-lower)*3^(upper-e)*product M_(J+t+i).
```

Thus Fhat is an integer polynomial of degree binom(m+1,3).
Let g be its positive coefficient gcd. Its constant coefficient has
absolute value

```text
2^(e0-lower)*3^(upper-e0)*M_c^m,
c=J+m-1, e0=m(E_c-E_J).
```

Since c is even and J is odd, e0 is either lower or upper. Also every
M_l is odd and prime to 3. Therefore v2(g),v3(g)<=m. To exclude every
other prime, suppose p>=5 divides g. The constant term forces p|M_c.
But

```text
M_(l+1)-32M_l=(51*3^15)*27^l,
gcd(M_l,(51*3^15)*27)=1,
gcd(M_l,M_(l+1))=1.
```

Consider the coefficient of Q^(m/2) in Fhat, modulo p. Express a
permutation as i=m-1-sigma(t). Its degree above a equals

```text
(1/2) sum_t (t-sigma(t))^2.
```

Every fixed point of sigma contributes M_c and makes that term zero
modulo p. A derangement has excess at least m/2. Equality forces every
displacement to have absolute value one; the only possibility is the
adjacent perfect matching (0 1)(2 3)...(m-2 m-1). Consequently

```text
[Q^(m/2)]Fhat =
 +/- 2^(m/2)*3^(m/2)*(M_(c-1)M_(c+1))^(m/2) mod p.
```

It is nonzero because consecutive M values are coprime. This contradicts
p|g. Therefore g divides 2^m3^m. The argument uses even m essentially;
it makes no corresponding assertion for odd blocks.

## Complete denominator of a supplied polynomial lift

Expand a Cramer numerator linearly over its free columns. Replacing
pivot column i by j>=m increases the total index sum by h=j-i>0.
Its product exponents satisfy

```text
lower+ceil(h/2) <= e <= upper+floor(h/2).
```

Every such determinant is divisible by Q^a: after sorting its column indices, each is at least the corresponding original index, so rearrangement bounds its least exponent below by a. Multiplying its normalized
version by 3^e_d, where e_d=3d+floor(d/2), makes all coefficients
integral: the only possible additional denominator is
3^(3h+e-upper), bounded by 3^e_d, and no binary denominator remains.
The integer Y_j preserve this property under multiplication and sum.
Thus the exact Cramer equations have the form

```text
Fhat*P_i=3^(-e_d)*N_i, N_i in Z[Q].
```

As Fhat/g is primitive, Gauss's lemma implies
3^e_d*g*P_i is integral whenever P_i is a rational polynomial.
Since g divides 2^m3^m, the displayed L clears every head. It also
clears the given integral free coordinates. No large M_l prime is
refunded without proof, and none is required in this denominator.

## A coefficient bound without a root-location hypothesis

Put

```text
zeta=-c0/c1=731794257/1879048192 <1/2,
tau=rho*sqrt(r), tau^2=2048/2187<(63/64)^2,
C=c1*sqrt(r), alpha=sqrt(r)*(1-zeta), beta=1/sqrt(r).
```

For every l>=0,

```text
w_l=C*tau^l*theta_l,
alpha<=theta_l<=beta, beta/alpha<3.
```

For a Cramer term replacing column i by j, the sum of its weight
indices is m(J+m-1)+j-i. Relative to the reversing coefficient
w_(J+m-1)^m, the product of its weights is at most
3^m*tau^(j-i). There are m! permutation terms. Summing over all free
columns and all coefficients of Y_j therefore bounds the coefficient
one-norm of the complete normalized numerator N(Q) in

```text
F(Q)*P_i(Q)=N(Q), F=Q^(-a)det B,
```

by

```text
||N||_1/|F(0)| <=64(D_free+1)m!3^m H.
```

This includes every free column; truncating the geometric sum only
improves it.

For completeness, define the Mahler measure of a nonzero complex
polynomial A=a product(Q-r_j) as M(A)=|a| product max(1,|r_j|).
Factoring polynomials proves multiplicativity and the coefficient bound
|[Q^i]A|<=binom(deg A,i)M(A). The mean of
log|exp(it)-r| is log max(1,|r|), obtained by the convergent logarithmic
Fourier series inside or outside the unit circle and its integrable
boundary limit. It follows that M(A)<=||A||_1. Also M(F)>=|F(0)|.
Apply these facts to FP_i=N:

```text
||P_i||_infinity <=2^D*M(P_i)
                  <=2^D*||N||_1/|F(0)|.
```

This proves the stated head norm, even when F has roots on or inside
the unit circle. The given tails already have norm H. The use of Mahler
measure here is the elementary factor-coefficient inequality, not a
functional-equation theorem or a source nonvanishing result.

## The unchanged source and the remaining useful class

The full source is h_l=z^l w_l, f_l=q^binom(l,2)h_l,
S=sum f_l in Q_2, xi=-(35+(2^11/3^7)S)/27. At n canceled rows,
set lambda_j=z^(-j)P_j(q), mu_j=q^(-binom(j,2)-Jj)lambda_j,
H_k=sum_(l<k)q^binom(l,2)h_l, U=sum mu_j and
V=sum mu_j H_(J+j). Its full pair is

```text
(27U,35U+(2^11/3^7)V),
27U*xi+35U+(2^11/3^7)V=-(2^11/3^7)(S*U-V).
```

Scaling by L scales both coordinates. Clearing their least common
denominator and dividing their entire common integer content therefore
gives the same primitive pair. This is an exact individual refund;
it does not remove L from a bound on polynomial coefficients.
A common scaling shifts all Newton valuations equally and preserves
whether an odd number attain their minimum. All specialization-zero
vectors and source-pair-zero vectors remain in the domain.

For even n=m, odd J within a bounded distance of floor(9n/4),
d=ceil(3n/2), D=ceil(21n^2/25), a sufficient new tail supplier is:
integer tails of degree<=D and height<=2^(eta_tail*n^2+O(n log n)),
whose Cramer lifts are polynomials of degree<=D and whose specialized
Newton minimum is attained an odd number of times, with

```text
eta_tail <9781/3280-21/25=35129/16400.
```

The proved lift bound then meets L11213's original full-coefficient
threshold after a strict quadratic slack absorbs O(n log n). L11212
makes the source value nonzero, and L11209 pays all original coordinates,
denominators and contents. Under xi=p/s rational, the final nonzero
integer ap+bs obeys 2^K<=|ap+bs|<=(|p|+|s|)max(|a|,|b|), giving the
fixed-source contradiction if K-log2 height tends to infinity.

The tail supplier remains open. It includes polynomial divisibility,
the final degree cap and the useful character. Neither its strictness
relative to the other suppliers nor a keystone classification is proved.
The rational head price is controlled; affordable acquisition of its
useful integral tail is the remaining arithmetic task. Native orbit
encoding and every application in [[research/models_computation/source_arithmetic_tools/mahler/applications|the seven unchanged-original interfaces]] remain additional gaps.

## Controls and scope

The determinant-content proof uses the exact two-term sequence M_l and
its adjacent coprimality, plus the Thue cumulative-count bound. The norm
proof uses positivity, zeta<1/2 and tau<1. It does not use an ordinary
source until the conditional fixed-source consumer. No representation
of the 3x-1 cycles through 5 or17, the 5x+1 cycles through13 or17,
or an arbitrary native tape by this quadratic source is supplied.
The three positive zero-evaluation fixtures are consistent with the
lemma: it promises a priced lift, not a nonzero original evaluation.
Growing reset endpoints and all three fixed-ratio languages retain their
whole prices. No conclusion about those consumers follows from the
lifting lemma alone.
