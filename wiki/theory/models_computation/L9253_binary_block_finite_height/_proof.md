---
name: theory/models_computation/L9253_binary_block_finite_height/_proof
title: "Finite source exclusion for binary blocks \u2014 argument"
desc: "No normalized positive source at most 10^100 has 13567 legal binary blocks."
tags: []
sources: []
created: 2026-10-28T18:13:52Z
updated: 2026-10-28T18:13:52Z
---

# Finite source exclusion for binary blocks — argument

Put p=243, q=128, rho=p/q. Suppose that positive ordinary integers
v_0,...,v_13567 satisfy 128v_(j+1)=243v_j-9+epsilon_j with binary
epsilon_j and v_0<=10^100. We derive a contradiction.

## Integer trap and recurrence freezing

For comparison, BHS denotes the unproved hypothesis that, on each
hypothetical infinite chain, every sufficiently large m admits a rational
kernel spanning set of integer vectors of norm at most C^m, for some fixed
C<128^3/243^2. The finite proof below does not assume BHS.

Put p=243, q=128, R=p-q=115, rho=p/q. The actual normalized chain is

~~~text
q v_(j+1)=p v_j-9+eps_j,       eps_j in {0,1},
b_j=115 v_j-9,
q b_(j+1)=p b_j+R eps_j.
~~~

All endpoints are ordinary integers from one source. For a finite legal
prefix, extend its tape arbitrarily in {0,1} only to define a real error
series. Then, for every endpoint in that prefix,

~~~text
b_j=kappa rho^j-tau_j,   0<=tau_j<=1,   b_0<=kappa<=b_0+1.
~~~

For m>=2, d=2m+1, let M have rows eps_(i+j)-eps_i, 1<=j<m,
0<=i<=d. For an integer gamma in ker M write

~~~text
H=sum |gamma_i|,   G=sum gamma_i rho^i,
t=sum gamma_i eps_i,   N=sum gamma_i b_i+t.
~~~

The constant-column property gives, with the same t,
q N_(j+1)=p N_j for j=0,...,m-1. Thus q^m divides N. The final N_m
needs b_(d+m), but not a new constant-column equation at j=m. The endpoint needs no further constant-column equation. The real tail estimate is

~~~text
|N-kappa G| <= H rho^(-m).
~~~

It follows by comparing every later weighted column with t; all those
column sums lie in one interval of length H. In particular,

~~~text
H(kappa rho^(2m+1)+1)<q^m  ==>  N=0.                  (1)
~~~

If a Q-spanning set of the integer kernel satisfies (1), the vector
w=(b_i+eps_i) lies in row_Q M. Writing w as that row combination gives
b_i=sum ctilde_k eps_(i+k), deg ctilde<=m-1. Consequently

~~~text
e(X)=(qX-p)ctilde(X)-R,
sum e_k eps_(i+k)=0,       0<=i<=2m,
e(rho)=-R != 0.                                           (2)
~~~

If ell=deg e, this generates the tape through index 2m+ell, and in
particular its prefix of length 2m+1 has linear complexity at most m.

Here is the part of the Massey jump argument actually needed. If a recurrence
of length L generates n symbols but fails at the next, a recurrence generating
n+1 symbols must have length at least n+1-L. Otherwise the two recurrence
operators, evaluated in either order on the already common symbols, compute
the same next symbol, contradicting the failure. Thus, if
L(n)<=ceil((n-1)/2) for all n in an interval, a minimal recurrence chosen at
its first length cannot fail inside it: the required new length exceeds
ceil(n/2), the next available bound. This uses Theorem 1 of Massey (1969),
whose statement and commuting-recurrence proof were read locally; uniqueness
of a chosen implementation of Berlekamp–Massey is not needed for freezing.

If (2) holds at every sufficiently large m, the same recurrence generates
the infinite binary tape. There are finitely many binary states of its fixed
length, so the tape is eventually periodic. For a periodic tail of length P,
the affine b recurrence has fixed rational point b*<=0. If x=b_J-b*, then
b_(J+kP)-b*=rho^(kP)x. Integer b endpoints keep the left-hand 2-adic
valuation bounded below; the right-hand valuation tends to minus infinity
unless x=0. Positivity excludes that case. Thus the conditional BHS -> GE_bin
implication follows. The converse at the level of chain tapes is only an
equivalence in this restricted, hypothetical-chain sense; it is not a
strictly weaker keystone.



## Binary minor bound

Every column of M is either in {0,1}^(m-1) or in {0,-1}^(m-1), according
to eps_i. A column sign change therefore makes any square minor a binary
matrix. For a k by k binary matrix A,

~~~text
|det A| <= (k+1)^((k+1)/2)/2^k.                            (3)
~~~

For completeness, augment A to the (k+1)-square sign matrix with first row
and column all ones and lower block J-2A. Its determinant is (-2)^k det A;
Hadamard bounds its absolute determinant by (k+1)^((k+1)/2).

Let k=rank M. Choose k independent rows and pivot columns. For every other
column, Cramer's rule gives an integer kernel vector, supported on that column
and the k pivots, whose entries are k-minors. These vectors are independent
and span the rational kernel. No assertion that they are a Z-basis is needed.
By (3) and k<=m-1 their l1 norms are at most

~~~text
B_m = m^(m/2+1)/2^(m-1).                                  (4)
~~~

The rank-zero case uses the unit vectors and also satisfies (4). This improves
the generic Hadamard estimate but still grows superexponentially, so by itself
it cannot prove BHS.

### 2.2 Freeze a sufficiently long binary prefix

Set V=10^100, K=115V, a=133, b=4522, N=2b+1=9045. For a legal chain
with v_0<=V we have kappa<=115V-8<K. We claim

~~~text
B_m(K rho^(2m+1)+1)<128^m,       a<=m<=b.                  (5)
~~~

This is an exact comparison at just the two endpoints, plus concavity.
Indeed, the logarithm of the right side divided by the left side is concave
for real m>=2: log B_m has second derivative (m-2)/(2m^2)>=0, and
log(K rho^(2m+1)+1) is convex. At either integer endpoint the squared,
cleared-denominator comparison is

~~~text
m^(m+2) (K p^(2m+1)+q^(2m+1))^2
    < 2^(2m-2) q^(6m+2).                                  (6)
~~~

The exact checker obtains floor(right/left)=3 at m=133 and 312 at m=4522.
Hence (5) holds throughout the entire interval, not just on a sampled grid.

Equations (1)–(5) give L(2m+1)<=m at all these m. The jump argument freezes
one recurrence of length ell<=133 on eps_0,...,eps_(9044). All the traps
are available from 3b+1=13567 legal transitions at the original block clock.

### 2.3 Complete the finite recurrence argument

A long finite recurrence prefix alone does not make the actual infinite tape
periodic. The following finite-dimensional completion is required.

Extend the frozen recurrence over Q. Its state has dimension ell. The sequence
a_j^2-a_j has a linear realization in the direct sum of that state space and
its symmetric square, of dimension at most ell(ell+3)/2. Here

~~~text
ell(ell+3)/2 <= 133*136/2 = 9044 < N.
~~~

Its first 9044 terms are zero, so Cayley–Hamilton makes every term zero.
Thus the *recurrence extension* is binary forever. It need not yet have been
identified with the actual tape beyond the checked prefix.

Write its generating function as P(X)/Q(X), with Q(0)!=0,
deg P<ell and deg Q<=ell, using the minimal recurrence. The pair is coprime:
a common factor would reduce its realization length below ell, contrary to
the minimality on the already checked prefix. Its binary coefficients make
P(r)/Q(r)>=0 at r=q/p, and Q(r)!=0 (a reduced rational generating function
of a bounded sequence has no pole in |r|<1).

Take integer P,Q and put F_N(X)=sum_(j=0)^(N-1) epsilon_j X^j.
Uniqueness of the length-ell recurrence after at least
2ell symbols gives ell independent equations in its ell coefficients.
Cramer on their binary entries and right sides bounds each coefficient by
ell!, after a common determinant is cleared. Consequently one may use

~~~text
H=sum |Q_i| <= (a+1)^(a+1),
sum |P_i| <= a H.
~~~

For ell=0 use P=0,Q=1. Exact summation of the actual first N transitions
gives q-adic precision N for F_N(r)+p b_0/R. Since QF_N-P vanishes to
order N at X=0, the ordinary integer

~~~text
I = p^a [p b_0 Q(q/p)+R P(q/p)]
~~~

is divisible by q^N. It is nonzero: its bracket is
Q(r)[p b_0+R(P(r)/Q(r))], with b_0>0. On the other hand,

~~~text
|I| <= p^a (a+1)^(a+1) [p(115V-9)+115a] < q^N.             (7)
~~~

The left bound in (7) has 2348 bits, while q^N has exponent 63315 in base 2.
The exact integer inequality is checked, not inferred from the displayed bit
counts. This contradiction proves the finite theorem.



## Verification and scope

The proof is author-recorded. The checker verifies the exact endpoint and
final height inequalities, not the recurrence argument. The jump theorem used
above is Theorem 1 of Massey, *Shift-Register Synthesis and BCH Decoding*
(1969), over Q; the [[../library/massey_1969_shift_register_synthesis/_index|source
card]] records that source. The commuting-recurrence argument above identifies
the version consumed. No p-adic value of an aperiodic series is identified
with its real value. Ordinary integrality is used for N and I; positivity
only proves I nonzero after the recurrence extension is proved binary.

For the native controls, the signed three-map has the changed offset and
digits {0,-1}; its cycles are not excluded by the present binary language.
The analogous five-map multiplier is 3125/128 and q^3/p^2<1, so the
height budget used here fails. The result is a finite source exclusion in
this normalized block language, not a verification of Collatz to 10^100.
