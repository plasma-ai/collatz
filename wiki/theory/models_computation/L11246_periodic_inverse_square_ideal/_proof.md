---
name: theory/models_computation/L11246_periodic_inverse_square_ideal/_proof
title: "The periodic square-ideal obstruction"
desc: "The primitive linear inverse pays one ideal, while every complete product inverse pays its square."
tags: []
sources: []
created: 2026-10-30T01:06:39Z
updated: 2026-10-30T01:06:39Z
---

# The periodic square-ideal obstruction

***

Use the boundary factors, product-contact matrix C and lower jet shift S
of [[theory/models_computation/L11244_cofinal_useful_contact_families/_index|L11244's complete useful family]].
Here D=J+1, K=2J-1, and the word is long enough to determine every contact.
The native parameters are p=243, q=128, R=p-q=115, r=p/q,
y_i=115t_i-9 and original n=36t_0-5. Its strict primitive payer is

    81(y_0+1)^2 r^3 ||Q||_1 < (128/r)^K odd(g_Q),

where g_Q is the entire coefficient content of
(36 q^D)^2 Q(Y(n)). A source-dependent constant must refer to this same
positive ordinary original at every horizon. All statements here have
author standing only; finite checks supply no cofinal upper bound.

## Hankel normalization

Let N=J+1 and H=(e_(i+j))_(0<=i,j<N) be nonsingular. Choose one extra moment
e_(2N-1). For the source-pair application it is the actual next digit, not
a freely assigned zero. Define rational polynomials

    U=X^N + sum_(i<N) u_i X^i,
    H (u_i)=- (e_N,...,e_(2N-1))^t,
    V=sum_(i<N) v_i X^i, H(v_i)=(0,...,0,1)^t.

For the moment functional L(X^i)=e_i, these equations give
L(X^j U)=0 for j<N, and L(X^j V)=[j=N-1]. Define the coefficient matrix
of (U(X)V(Y)-V(X)U(Y))/(X-Y) to be Bez(U,V). It equals H^(-1).

Here is a direct proof. Put k_j(X)=L_Y(Y^j Bez(U,V)(X,Y)). The divided
difference identity gives k_(j+1)=X k_j for 0<=j<N-1. Each k_j has
degree less than N, so k_0 is constant. The coefficient of X^(N-1) in
k_(N-1) equals L(Y^(N-1)V)=1. Thus k_j=X^j and Bez(U,V)H=I.

After complete primitive integer normalization let u=aU, v=bV, with a,b>0.
Both are integers: a is u's leading coefficient and b=L(X^(N-1)v).
Then, with tau=ab,

    Bez(u,v) H=tau I,
    ||Bez(u,v)||_1 <= N ||u||_1 ||v||_1.                  (B1)

The coefficient bound follows by expanding each divided monomial difference;
it has at most N monomials. This is a priced inverse of H, not of C.
The standard connection was checked against Fuhrmann, *Remarks on the
Inversion of Hankel Matrices*, Theorems 1.1-1.2; the proof just given does not
assume an unproved source-specific transfer from that paper.

Primary locator: https://www.math.bgu.ac.il/~paf/hankelinversion.pdf

## The balanced product lift pays a second inverse

Let B_lin be the first-J jet matrix of the L_i. Its inverse gives rational
U_a(phi)=z^a+O(z^J), 0<=a<J. Express the balanced products
U_floor(l/2) U_ceil(l/2) in the full product basis and collect their columns
in R_bal. Their jet matrix is

    T=C R_bal=I+N_nil, N_nil^h=0, h=ceil(log2(2J)).

The complete rational right inverse is R_bal T^(-1), not R_bal. Every
denominator of that product must be cleared before the L11244 family is
available. Its nilpotent inverse is an additional higher-jet price; (B1)
does not bound it to first power in the primitive pair heights.

`evidence/util/bezout_test.py` checks the inverse identity at extra moments 0,1,-3, full
product contacts, the entire right inverse, its scalar and both AC and ASC
prices on all 22 retained cases through J=24 and the three named mandatory
cases. The zero-extra-moment pairs in that comparison are distinguished from
the actual-extra-moment source pairs in `evidence/util/source_pairs.py`.

| native J | balanced-lift payer | retained reduced payer |
|---|---:|---:|
| 6 | 2845944 | 1892 |
| 12 | 8031013437779008 | 9412 |
| 16 | 80512747354205795004280 | 16664 |
| 24 | 6220340187594210591992155797062925447322696036716080 | 61052 |

These are exact costs of two constructions, not lower bounds on the best
inverse. The large balanced cost alone would not refute a better transfer.
The next argument does refute the unqualified first-power transfer.

## A whole-image counterfamily

### Statement

There is no absolute constant c for which every normal binary block admits
the L11244 whole inverse payer

    B <= c J^2 ||u||_1 ||v||_1,                           (B2)

where u,v are the actual-next-moment primitive pair in the Hankel normalization below. This remains
false on odd-normal blocks. The counterexamples are finite periodic prefixes,
each realizable from a positive ordinary native original. They can also be
completed to nonperiodic binary words. This does not refute a source-dependent
cofinal bound on one hypothetical infinite native path.

### Construction and linear image

For d>=5 take J=d-1 and the period-d word with ones exactly at 0,1,3. Put

    P(z)=1+z+z^3, Q(z)=1-z^d,
    alpha^3+alpha+1=0, O=Z[alpha], I_d=(1-alpha^d),
    t_d=min{t>0:t in I_d},
    s_d=min{s>0:s in I_d^2}.

P is irreducible over Q by the rational root test. Its discriminant is -31,
so O is the full ring of integers. The cyclic Hankel H has the same cokernel
as multiplication by P on Z[z]/(z^d-1), hence

    coker H = Z[z]/(P,z^d-1) = O/I_d.

Its least inverse scalar is exactly t_d. P has no unit-circle zero: at such
a zero |1+z|=1 would force z to be a primitive cube root, inconsistent with
1+z+z^3=0. Consequently H is nonsingular for every d. The actual primitive
pair is u=X^d-1 and v=t_d H^(-1)e_(d-1), so ||u||_1=2. The integer vector
v is primitive; otherwise its common divisor would also divide t_d and give
a smaller inverse scalar, since the inverse columns are cyclic permutations.

For x=cos(theta),

    |P(exp(i theta))|^2=1+4x^2+8x^3-4x
       >=(47-14sqrt(7))/27 > 1/3.

Diagonalizing cyclic convolution at d-th roots of unity gives each inverse
coefficient magnitude less than2. Thus

    ||v||_1 <= 2d t_d.                                  (B3)

### The product image must pay the square ideal

For the periodic tails phi_i write phi_i=P_i/Q, with deg P_i<=d-1. The
boundary linear forms L_i=phi_i-e_(i-1)phi_t have numerators N_i of degree
at most d-2, since their leading coefficients cancel. At alpha,

    P_i(alpha)=-alpha^(-i) Q(alpha) sum_(a<i)e_a alpha^a.

The element alpha is a unit, so N_i(alpha) belongs to I_d. Every integral
combination of N_i N_j therefore evaluates into I_d^2.

Suppose C A=delta I. The column for the constant jet represents delta modulo
z^K, K=2d-3, by products L_i L_j. Multiplying by Q^2 gives a polynomial of
degree at most K-1 equal to

    delta (Q^2 mod z^K)=delta(1-2z^d).

Its value at alpha lies in I_d^2. Modulo I_d^2 the other factor is
-1+2(1-alpha^d), a unit with inverse -1-2(1-alpha^d). Hence delta belongs
to I_d^2, and

    s_d divides delta, B>=4delta>=4s_d.                 (B4)

This lower bound concerns every integral right inverse, not the displayed
balanced lift, and it retains the omitted image scalar explicitly.

### The square cannot be absorbed by a fixed polynomial price

The standard ideal factorization facts used here are the discriminant-index
formula and Dedekind-Kummer in a monogenic maximal order. The primary
locators are Sutherland's MIT 18.785 Lecture 12, the native price stated below2.4, and Lecture 6,
Theorem 6.14. They imply that all primes except31 are unramified here; at31,
P=(X-14)^2(X-3) modulo31, so the indices are2 and1.

https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec12.pdf

https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec6.pdf

Explicitly, if I_d has valuations a_P and p has ramification indices e_P,
the exponents in t_d and s_d are respectively

    max_(P|p) ceil(a_P/e_P),  max_(P|p) ceil(2a_P/e_P).

They double exactly away from31, and lose at most one at31. Therefore

    t_d^2 divides31 s_d, so s_d>=t_d^2/31.              (B5)

For completeness the growth used here is explicit. The real root of P has
absolute value a between2/3 and3/4; the two other roots have modulus
b=a^(-1/2)>sqrt(4/3). For d>=6,

    |Norm(1-alpha^d)|>(4/3)^d/16.

Indeed the real factor is at least1/4, and each complex factor has magnitude
at least b^d-1>=b^d/2. Since O/I_d is generated by three elements and is
killed by t_d, t_d^3>=|Norm(1-alpha^d)|. Combining (B3)-(B5), every whole
inverse satisfies

    B/[J^2 ||u||_1||v||_1] >= t_d/[31 d(d-1)^2] -> infinity.

This proves the stated counterfamily. Odd normality does not repair it:
P is irreducible over F2, its roots have order7, and det H is odd whenever
7 does not divide d. The same lower bound grows on that subsequence.

The proof uses the cubic quotient to price this specific inverse transfer;
it does not assert a general logarithmic obstruction or revisit the earlier
binary measure estimate. An unspecified phrase 'up to image content' cannot
erase (B4): the extra factor must be paid. No primitive original refund of
this scalar has been proved, and the retained scalar-25 and J=24 refund
counterexamples remain in force.

### Exact checks and the paid periodic exception

`evidence/util/periodic_transfer.py` computes the whole contact image through d=41, and
the explicit three-dimensional ideal matrices through d=257. It checks the
linear scalar, square-ideal scalar, divisibility, root-based norm lower bound
and full source prices for d=13,25,41. For these displayed d, s_d=t_d^2;
the proof needs only (B5).

The three periodic original prices include
the sharper weighted norm1+r^d, not only the coarser2r^d ceiling.

| d | t_d | least product scalar | norm1(v) | necessary c in (B2) |
|---|---:|---:|---:|---:|
| 13 | 159 | 25281 | 379 | >0 |
| 25 | 13953 | 194686209 | 40583 | >16 |
| 41 | 6405351 | 41028521433201 | 19238343 | >2665 |

Every finite word has a positive lift in the native coset, but the lift
changes with d. There is no infinite positive periodic native path. The
separate useful row Y_d-Y_0 has norm2 and contact K on these prefixes, with
positive source value. Its complete degree-one original test is

    9(y_0+1)(1+r^d) < q^K odd(g).

The three retained finite originals fail that strict test, despite its
positive value. Thus the counterfamily blocks a specific whole-inverse
transfer and does not block the separately paid useful-row repair.
