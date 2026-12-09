---
name: theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/_proof
desc: "A positive word gives contraction in mean; periodic alignment and Fourier rigidity bound all products, and finite parity prescriptions contradict strictness."
tags: []
sources: []
created: 2026-10-27T00:57:52Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/_proof

Write M_0=F, M_1=T. For a digit word w=b_1...b_l, put
M_w=M_{b_l}...M_{b_1}, in the left-to-right numeral convention.
The empty product is the identity. Fix a nonempty word z of length h
with Z=M_z entrywise positive.

## 1. Scalar comparisons and periodic radii

Starting from a, every binary state S(n)=M_w a is positive because each
binary matrix has positive row sums. Put H(n)=r S(n)>0. The given
inequalities imply

    H(2m)-H(m)=e S(m)>=0,
    H(2m+1)-H(3m+2)>=o S(m)>=0,  m>=1.

For the second comparison, rT>=rC compares the odd step to the mixed
numeral obtained by appending the ternary digit 2. Its value is 3m+2.
The six carry and three leading-unit inequalities normalize this mixed
numeral to its canonical binary numeral without increasing the state.
Nonnegative suffix matrices preserve every comparison. The terminal
odd step at 1 is not used.

We derive a periodic consequence valid without any assumption that
all binary products are positive. Fix a p-bit word u, 0<U<2^p-1, and
write 3U=q(2^p-1)+U', with q in {0,1,2}. Choose a suffix s=z b, where
b is one binary digit. Its row

    r M_s=r M_b Z

is positive: r M_b is nonzero by positive row sums, and Z is positive.
The two possible suffix values differ by one, so at least one satisfies
s+q*2^{h+1} not congruent to 0 modulo 3. Let d in {1,2} be this residue
and Q=(s+q*2^{h+1}-d)/3. It is an integer in [0,2^{h+1}).

For every positive prefix P and j>=1, finite binary concatenation gives

    3[P u^j Q]+d=[(3P+q) (u')^j s],

with Q and s written in h+1 bits. This follows by substituting
U*(2^{jp}-1)/(2^p-1) for the repeated block. For d=2 the endpoint is
T(2m+1); for d=1 it is T^2(4m+1), where m=[P u^j Q]. These are genuine
integer segments and their inputs exceed 1 for large j.

The source H value is at most C*j^{d_0-1}*rho(M_u)^j, where d_0 is the
matrix dimension and C depends only on fixed prefixes and suffixes.
The endpoint is r M_s M_{u'}^j x with x=S(3P+q)>0 and r M_s>0.
Its j-th-root limsup is rho(M_{u'}). Taking j-th roots of weak descent
therefore gives rho(M_u)>=rho(M_{u'}). For odd p, multiplication by 3
permutes the nonzero residues modulo 2^p-1. Iterating around its finite
orbit proves

    rho(M_u)=rho(M_{u'})

for every odd p and 0<U<2^p-1.

## 2. A projective growth function and its variation in mean

Use transposed matrices A_b=M_b^t. Each A_b has positive column sums,
so it sends every nonzero nonnegative vector to a nonzero vector. It
may have zero rows. The product A_z=Z^t is positive.

For positive vectors use Hilbert distance

    d_H(x,y)=max_i log(x_i/y_i)-min_i log(x_i/y_i).

The same definition works on vectors with the same support by ignoring
their common zero coordinates. Nonnegative maps do not increase this
distance when their images are nonzero: inequalities alpha*x<=y<=beta*x
remain valid after applying the map. The image supports remain equal.

A positive matrix with entries in [m,M], m>0, contracts this distance
by a factor at most 1-(m/M)^2. To prove the bound, interpolate
x(t)=exp(log y+t(log x-log y)). The derivative of log(Ax(t))_i is the
average of log x-log y against probabilities

    p_ij=A_ij*x(t)_j/(Ax(t))_i.

For any two rows i,l one has p_ij>=(m/M)^2*p_lj. Removing this common
part bounds the difference of their averages by
(1-(m/M)^2)*d_H(x,y). Integrate and take the largest row difference.
A positive matrix also sends the whole nonnegative cone, excluding zero,
into a set of finite projective diameter. These facts apply to A_z.

Let E be the binary sequences containing infinitely many copies of z.
It has full fair-Bernoulli measure. For x in E, the normalized products

    A_{x_0}...A_{x_{n-1}}1

converge to a vector v(x) of coordinate sum one. To see this, use the
rightmost occurrence of z in a common prefix to put any two remote
terminal vectors into a fixed finite projective diameter, and each
earlier occurrence to contract that diameter. Arbitrary intervening
matrices are nonexpansive. The normalized images are Cauchy. Their
common support is fixed by the prefix before its first positive word;
zero rows cause no loss of the comparison argument.

There is a positive scalar a(x) satisfying

    A_{x_0} v(Sx)=a(x)v(x),
    a(x)=1^t A_{x_0} v(Sx),

where S is binary shift. Put f(x)=log a(x). Positive column sums of
the two A_b bound a(x) above and below by fixed positive constants,
so f is bounded even when v(x) has zero coordinates.

There are constants C>0 and 0<theta<1 such that, when x,y in E agree
in their first j bits,

    |f(x)-f(y)|<=V_j(x):=C*theta^{N_j(x)}.

Here N_j counts copies of z in disjoint aligned h-bit blocks among
positions 1 through j-1; omitting position 0 accommodates v(Sx).
If there are no such copies, boundedness of f gives the estimate. If
there are copies, the rightmost gives bounded projective diameter and
the others contract it. The logarithm of a positive linear functional
on normalized vectors differs by at most their projective distance.
Increase C to cover the first occurrence and short prefixes.

For fair binary prefixes, N_j is a binomial count with success
probability 2^{-h}. In particular there are C_1>0 and 0<eta<1 with

    ||V_j||_2<=C_1*eta^j,   E[V_j]<=C_1*eta^j.

These are exact consequences of
E[theta^{2N_j}]=(1-2^{-h}+2^{-h}theta^2)^{floor((j-1)/h)}
for j>=1. Thus f is continuous at each x in E, but need not be uniformly
continuous on all binary sequences.

For a periodic word u containing z, multiplication around the period
gives the eigenvalue exp(sum_{i=0}^{p-1}f(S^i x)) for A_u. Rotate u
so that it starts with z, writing it as z w. Then M_u=M_w Z is positive
because M_w has positive row sums. For this rotation its normalized
periodic eigenvector is positive and its eigenvalue is the spectral
radius, by comparison of component ratios. The periodic sum and the
spectral radius both remain unchanged under cyclic rotation. Therefore

    sum_{i=0}^{p-1}f(S^i x)=log rho(M_u).

Transposition is essential: A_u=A_{b_1}...A_{b_p}=M_u^t, so the integer
word has not been reversed.

## 3. Periodic rigidity with variation in mean

Identify f almost everywhere with a bounded function phi on the unit
circle through binary expansion. Write D(x)=2x mod 1 and
J(x)=3x mod 1, and put delta=phi-phi o J.

Use the three-interval Markov graph for D, with vertices i modulo 3
and edges i->2i and i->2i+1 modulo 3. A cylinder of j edges is an
interval with endpoints in (3*2^j)^{-1} Z. It refines both the j-bit
partition of x and the j-bit partition of J(x).

For almost every x, close its first n graph edges with a connector of
uniformly bounded length K to an odd-period closed walk. The connector
can also ensure that both its binary word and its J-image word contain
z. Here is why the additional requirement is finite: select one finite
Markov path whose x-code begins with z and another whose J(x)-code
begins with z. Each exists because the corresponding binary cylinder,
or its preimage under J, contains a Markov cylinder. Strong connectivity
allows paths from any vertex to these two fixed paths and back to the
starting vertex. Include vertices 0 and 1 and use at most one extra
self-loop at 0 to adjust parity. Their lengths have a common finite bound.

The resulting periodic point y is not a boundary point: an odd-period
boundary would have denominator dividing both 3 and 2^p-1, hence be 0;
its constant boundary itineraries were excluded by the connector.
Its binary word u and its image u' both contain z, so Section 1 and
the periodic eigenvalue identity in Section 2 give a zero sum of delta
over its full period.

The first n edges of x and y agree. At time i their x-codes and their
J-image codes share at least n-i binary bits. Consequently their delta
sum discrepancy is bounded by

    sum_{i=0}^{n-1}(V_{n-i}(D^i x)+V_{n-i}(J(D^i x))).

Both D and J preserve Lebesgue measure. By the L^2 bound in Section 2
and the triangle inequality, the L^2 norm of this sum is bounded by
2*sum_j ||V_j||_2, independent of n. The connector contributes at most
K*||delta||_infinity. Thus the Birkhoff sums S_n delta have uniformly
bounded L^2 norms.

Set v_N=(1/N)sum_{n=1}^N S_n delta. A subsequence converges weakly in
L^2. Since composition with D is a bounded linear operator and

    v_N-v_N o D=delta+(delta-S_{N+1}delta)/N -> delta

in L^2, its weak limit v satisfies delta=v-v o D. Fourier coefficients
of v tend to zero by Bessel's inequality.

Let L be the averaging operator (L phi)(x)=(phi(x/2)+phi((x+1)/2))/2,
and let c be the mean of phi. Averaging the prefix variation estimate
from Section 2 gives

    ||L^j(phi-c)||_infinity<=C_1*eta^j.

Indeed two fixed tails give averages differing by at most E[V_j];
averaging one tail then gives the mean c. This holds for tails in E,
including periodic tails containing z, and hence essentially everywhere.

For odd nonzero integers t, the series
V(t)=sum_{j>=0}phi_hat(2^j*t) converges absolutely by this bound.
Fourier telescoping of delta=v-v o D gives

    V(t)=0 if 3 does not divide t,   V(t)=V(t/3) otherwise.

Repeated division by 3 proves V(t)=0 for all odd t. Define the bounded
function psi=-sum_{j>=1}L^j(phi-c), whose series converges uniformly on E.
For R=phi-c-psi+psi o D, direct telescoping gives LR=0, so every even
Fourier coefficient of R is zero. Its odd coefficients are V(t)=0.
Thus R=0 almost everywhere by Fourier uniqueness in L^2.

The identity also holds at every periodic sequence containing z. Each
finite prefix average L^j phi is continuous there, by the projective
estimate of Section 2, and their series converges uniformly. Therefore
phi, psi, and psi o D are continuous there as binary-sequence functions.
An almost-everywhere zero function with this continuity is zero at that
point, since every binary neighborhood has positive measure. Telescoping
around the period now proves

    rho(M_u)=lambda^{len(u)},  lambda=exp(c)>0,

for every word u containing z, with no parity restriction.

## 4. Uniform norm bounds for every binary word

Let P=M_w be any binary product. The product PZ is positive because P
has positive row sums, and its word z w contains z. Therefore
rho(PZ)=lambda^{len(w)+h}. Also rho(PZ)=rho(ZP). If all entries of Z
lie in [m,M], every row sum of ZP lies between
m*sum_{i,j}P_ij and M*sum_{i,j}P_ij. The spectral radius lies between
the minimum and maximum row sums. It follows that

    c_0*lambda^{len(w)}<=sum_{i,j}(M_w)_ij<=C_0*lambda^{len(w)}

with fixed positive constants. No coordinatewise lower bound on M_w a
is inferred here: some rows may become small.

For a>0, the sum of coordinates of M_w a has the same two-sided bounds.
H(n) has the upper bound C*lambda^{len(w)} for every canonical word w.
If w ends with z, then M_w=Z M_v and rZ is positive, so H(n) also has
a lower bound c*lambda^{len(w)} on that suffix class.

## 5. Integer segments fix the growth factor

If lambda<1, the upper bound gives H(2^K n)->0, contradicting
H(2^K n)>=H(n)>0. Thus lambda>=1.

For lambda>1, choose infinitely many K divisible by the order of 3
modulo 2^h. Fix a positive integer M congruent to U_z+1 modulo 2^h,
where U_z is the value of z. Then 3^K*M-1 ends in z, and the exact
all-odd segment is

    T^j(2^K*M-1)=3^j*2^{K-j}*M-1, 0<=j<=K.

The source upper bound and endpoint suffix lower bound contradict weak
descent, since their binary-length difference is
K*(log_2 3-1)+O(1), tending to infinity. Thus lambda=1. H is now bounded
above globally, and every binary state's coordinate sum is bounded
below by a positive constant.

## 6. Prescribed finite parity segments force the strict row to recur

Let b be 0 if e is nonzero, otherwise 1, so the corresponding
nonnegative dynamic row d_b is nonzero. Put s=h+1 and choose a positive
integer n_* with low s bits z b. Let v be its first s shortcut parities.
The map from integers modulo 2^s to their first s parities is bijective.
An elementary induction proves this: at depth j, two lifts differing
by 2^j have j-th iterates differing by 3^o, where o is the number of
previous odd steps. This is odd, so the next parity selects exactly
one lift. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

For any K, prescribe K repetitions of v. The bijection supplies a
residue modulo 2^{Ks} realizing these Ks parities. Add a sufficiently
large positive multiple of 2^{Ks}. At time j<=Ks, increasing that
multiple by P increases the value by 3^{o_j}*2^{Ks-j}*P, so every
intermediate input can be made larger than 2^{s+2}.

At times 0,s,...,(K-1)s the next s parities are v. By the same
bijection, the low s binary bits are z b. Their prefix state before the
last bit is Z S(a_j), for a positive integer prefix a_j. Section 5
bounds the coordinate sum of S(a_j) away from zero. Positivity of Z
then bounds every coordinate of Z S(a_j) away from zero uniformly.
Thus d_b Z S(a_j)>=epsilon>0 for a fixed epsilon independent of K.

The scalar comparisons in Section 1 give at least epsilon decrease at
these K selected steps, and weak decrease at every other step. This
requires H(start)-H(end)>=K*epsilon. Since H is globally bounded and
positive, arbitrary K is impossible. This proves the theorem.

## Scope and standing

A word containing z need not itself have a positive product when binary
matrices have zero columns; even its powers can retain zero columns.
The cyclic rotation in Section 2 and the product order PZ in Section 4
are essential for handling this case.

The positive-word hypothesis is essential to the argument. It supplies
contraction in mean, a finite connector ensuring periodic regularity,
and the recurrent strict-step lower bound. Uniform positivity of all
long products and invertibility of any digit matrix are unnecessary.
No classification of semigroups having no positive product is supplied.

All Collatz comparisons concern finite positive integers. Periodic
circle points provide finite graph comparisons, and repeated parity
words prescribe arbitrarily long finite integer segments. Neither is
used as a rational or 2-adic rewrite loop. The theorem is an obstruction
to a certificate class, not a solution of integer cycle exclusion.
The entire argument remains author-recorded.
