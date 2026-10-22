---
name: theory/g1_tower/L941_proper_binary_contact_spans/_proof
desc: |
  A periodic binary rational function gives an explicit cheap
  determinant z^M(z-alpha). A large odd divisor at alpha forces
  all affordable rows into a proper hyperplane, while preserving
  independent evaluation at the prescribed small positive point.
tags: []
sources: []
created: 2026-10-21T16:57:52Z
updated: 2026-10-21T16:57:52Z
---

# theory/g1_tower/L941_proper_binary_contact_spans/_proof

***

This is the author-recorded proof by Plasma AI of
[[theory/g1_tower/L941_proper_binary_contact_spans/_index|L941]].
No external number-theoretic theorem is used. The finite evidence
checks the algebraic certificates separately from the asymptotic
argument.

The two-run identity and odd divisor are the linear boundary
case of the binomial conductor used in
[[theory/g1_tower/L756_renewal_degree_price/_proof|L756's conductor proof]].
There the residual degree is strictly below the binomial's
degree, forcing a common rational function at the stated price.
Here the residual may contain z-alpha; that factor is realized
by an explicitly cheap independent row. The required identities,
complete-span dimension and price bounds are proved below,
without applying L756 outside its degree hypothesis.

## 1. The binary model and a small Bezout relation

Use the statement's h, alpha, p, M, L_0 and L. Every period
of transitions contains h doublings. Therefore the actual
infinite periodic series is

```text
H_infinity=P/Q,
P=sum_(0<=j<p) min(2^j,alpha)z^j,
Q=1-alpha z^p.
```

Its coefficients are positive and at most 2^j. In particular
1<=P(q)/Q(q)<2 for 0<q<1/4. This is an explicitly known
periodic extension of the finite word, not an assertion about
an arbitrary continuation of that word.

Put

```text
A_0=(1-2z)(1-z)(1+alpha z^h),
B_0=(1-2z)(1+alpha z^h)+alpha.
```

Summing the two geometric pieces of P gives

```text
(1-2z)(1-z)P=(1-2z)Q+z(1-alpha z^h).
```

Multiply by 1+alpha z^h, and use p=2h+1 and
alpha z^p=1-Q. This proves the exact identity

```text
A_0 P-B_0 Q=z-alpha.                              (1)
```

The polynomials P and Q are coprime: a common factor would
divide z-alpha, whereas Q(alpha)=1-2^(h(p+1))!=0.
We have deg A_0=h+2<p and height(A_0)<=3alpha.

## 2. A cheap full-contact independent row

Let e=floor((M+h+2)/p) and lambda=alpha^e. Reduce
lambda z^M A_0 modulo Q using z^p=alpha^(-1).
The remainder is the explicit integral polynomial

```text
V(z)=sum_(j=0)^(h+2) (A_0)_j
       alpha^[e-floor((M+j)/p)] z^[(M+j) mod p].    (2)
```

Every exponent of alpha is nonnegative. The residues of the
distinct indices j are distinct because h+2<p, so

```text
deg V<p,  height(V)<=3alpha^(e+1).
```

There is an integer polynomial U such that
lambda z^M A_0=UQ+V. For one monomial this follows by
repeatedly replacing alpha z^p by 1-Q, without dividing
an integer coefficient; (2) sums those identities. Define

```text
W=lambda z^M B_0-U P.
```

Equation (1) now gives

```text
P V-Q W=lambda z^M(z-alpha).                      (3)
```

Thus W is integral. Alternatively it is exactly the quotient
(P V-lambda z^M(z-alpha))/Q. Since M>=2p-1,
deg(PV)<=2p-2<M+1. The quotient has degree
M+1-p=L_0; V has smaller degree. Set R_1=(W,V).
Because Q(0)=1, (3) shows V H_infinity-W is divisible
by z^M. The same full contact holds with H_M. No contact
or initial valuation is lost.

Here is a deliberately generous ordinary height bound. The
numerator N=PV-lambda z^M(z-alpha) has height at most
(3p+1)alpha^(e+2). Division by 1-alpha z^p, read
backwards in each residue class modulo p, gives

```text
height(W)<=height(N)/(alpha-1).
```

Indeed its coefficients obey w_j=(-N_(j+p)+w_(j+p))/alpha,
starting beyond the degree of W; sum the finite geometric
series. Both W and V therefore have height at most

```text
H_*=8(p+1)alpha^(e+2).                            (4)
```

The row R_0=(P,Q) has height alpha and degree p<=L_0.
Together (3)--(4) prove the priced determinant assertion.
At any real q other than 0 and alpha, this determinant is
nonzero. Every nonzero linear literal form on the evaluated
plane is consequently nonzero on at least one of these rows.

## 3. The odd divisor and its constraint on every cheap row

Write Z=2^(h(h+1)). The integers alpha-1 and
2alpha-1 are coprime, since gcd(h,h+1)=1, and both
divide Z-1. Hence

```text
C=(Z-1)/[(alpha-1)(2alpha-1)]
```

is an odd positive integer, coprime to alpha. Direct evaluation
of the two geometric pieces gives

```text
P(alpha)=C[(alpha-1)+Z(2alpha-1)],
Q(alpha)=-C(alpha-1)(2alpha-1)(Z+1).                (5)
```

Let R=(A,B) be any integral contact row of degree at most L
and height at most T. Since Q(0)=1 and H_M agrees with
P/Q through order M, contact is equivalent to

```text
P B-Q A=z^M E_R,
deg E_R<=L+p-M=delta+1.                           (6)
```

Equations (5)--(6) give C dividing alpha^M E_R(alpha).
As C is odd,

```text
C divides E_R(alpha).                            (7)
```

There are p coefficients in P, each at most alpha in
absolute value; Q has coefficients 1 and -alpha. Thus
height(E_R)<=(p+2)alpha T. Since alpha>=2,

```text
|E_R(alpha)|<=2(p+2)alpha^(delta+2)T.              (8)
```

The statement's strict inequality makes (7)--(8) force
E_R(alpha)=0. This applies to every integral row below
T, independently of any reduction algorithm, chosen basis,
row relation or numerical optimizer.

## 4. Exact dimension of the complete affordable span

Consider first the whole real contact space K. The map
R -> E_R in (6) is onto the space of polynomials of
degree at most delta+1. To see this, invert P modulo
Q over Q[z], possible by (1). For any rational E in
that degree range choose B, of degree less than p,
congruent to z^M E/P modulo Q. Then

```text
A=(P B-z^M E)/Q
```

has degree at most L and gives the required row. Passing
from rational to real coefficient spaces preserves this rank.
The kernel of the map consists exactly of polynomial multiples
of the coprime pair (P,Q), of multiplier degree at most L-p.
Therefore

```text
dim K=(L-p+1)+(delta+2)=2L-M+2.                   (9)
```

The condition E_R(alpha)=0 is one nonzero linear condition,
so its solution space in K has dimension 2L-M+1.
The following integral rows all have height at most H_*:

```text
z^j R_0,  0<=j<=L-p,
z^j R_1,  0<=j<=delta.                            (10)
```

Their caps and full contacts hold without a scalar enlargement.
They are linearly independent. Taking a determinant with R_0
in a putative relation first makes the multiplier of R_1
zero by (3), then the multiplier of R_0 is zero. Their
number is (L-p+1)+(delta+1)=2L-M+1.

If T>=H_*, (10) lies in S_T; if also (8) is strictly
below C, every integral row generating S_T lies in the
same hyperplane. This proves exact equality with that
hyperplane, not merely an upper bound for a sampled subspace.
Its formal and evaluated ranks follow from R_0,R_1.

If S_H subset V subset S_(F H) and both heights satisfy
these conditions, the two outer spaces are this same
hyperplane. Thus V equals it as well. This application does
not assume that an arbitrary complete prefix equals S_H;
it proves equality in this particular height interval.

## 5. Logarithmic scales, all permitted enlargements, and one word

At the scales in the statement choose L_0 with the specified
parity. It differs from floor(5M/8) by at most one. Then

```text
h=3M/16+O(1), p=3M/8+O(1), d=O(log M),
log_2 C=h^2-h-1+o(1), log_2 H_*=O(M).
```

Taking delta=floor(5M/8)-L_0 recovers the unmodified nominal
cap. The argument also permits every larger nonnegative
delta=o(M).

For every nonnegative delta=o(M), log_2 F=O(M), and
log_2 H=(M/4)log_2(3^d)+o(Md), we have H>=H_*
eventually. Also

```text
log_2[2(p+2)alpha^(delta+2)F H]
 =O(log M)+h(delta+2)+O(M)+O(Md)+o(Md)
 =o(M^2),

log_2 C=(9/256)M^2+o(M^2).
```

The required strict inequality follows eventually. In particular
the certified complete-prefix enlargement
F=2(L+1)2^ceil(t/2), t<=L+1, is covered. Neither its
height inflation nor any permitted sublinear degree enlargement
restores the last kernel direction in this family.

Finally M/k tends to zero. The transition windows beginning at
k=2^n, of length M-1, are disjoint for all sufficiently
large n. Put the indicated periodic finite word in each such
window, choosing all remaining bits arbitrarily. This defines
one infinite binary word whose complete priced spans have
the stated proper formal-rank-two behavior at every sufficiently
late selected window. The finite words need not be tails of
one fixed periodic sequence; all the arguments use only their
actual ordered coefficients within their own windows.

For the prescribed q in (1/8,1/4), q!=0,alpha, so (3)
gives direct separation at each of these windows. The row R_0
also has the bounded comparison from section 1. Its actual
error against H_M is the tail of its known periodic model,
of absolute value at most (2q)^M/(1-2q).

Both rows have degree at most L, full contact M and height
H_*<=H. Their normalized integer weights
W_j=c_(L+1-j)Q_j satisfy every normalized contact equation.
The reverse lift multiplies the same pair by c_(L+1)<=2^(L+1),
an exp(O(M)) cost. For each hypothetical rational literal seed,
one of the two evaluated rows separates; because both are in
S_H, one of the original complete priced generators separates
as well. Thus the same-row integer, valuation and height
interface in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|supplier sketch]]
applies with no contact loss or inverse-width price.

This defeats the formal-rank-to-full-affordability implication,
including its cofinal and permitted-inflation versions. It is
not a negative example for the actual evaluated supplier. The
explicit determinant and bounded comparison give two independent
exits from that proposed obstruction.
