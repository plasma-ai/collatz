---
name: theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/_proof
desc: "Positive Walsh degrees, endpoint conditioning, arithmetic carry bounds and two residue families exclude every finite subsequence degree."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/_proof

Standing: author-derived proof, not independently examined. The conclusion is
that **some native edge fails**. The telescoping proof does not assert that the
failing edge is odd. No orbit is proved unbounded.

Let T(n)=n/2 for even n and (3n+1)/2 for odd n, and L(n)=floor(log2 n).
Let S_u(n) count scattered occurrences of u in the binary word of n after its
leading one is removed. For any finite D and any positive semidefinite
quadratic form q on (S_u: |u|<=D), the value W(n)=L(n)+q(S(n)) cannot obey
W(T(n))<=W(n) at every n>=3.

Equivalently this excludes any finite homogeneous representation G_b=I+N_b
whose N_0,N_1 generate a nilpotent associative algebra, with a squared-norm
readout. Indeed its product expansion is a linear combination of these
subsequence counts. The converse representation of all counts is immediate.

## 1. Exact orbit consumer

For a j-bit integer B and m in [2^K,2^(K+1)), K>=2, every one of the first j
iterates of n=2^j m+B is at least m>=4. Consequently weakness implies

    E_m [ W(2^j m+B)-W(T^j(2^j m+B)) ] >= 0.                 (1)

This is an average of actual finite native orbit segments, not a statement
about a word ensemble substituted for a single integer orbit.

If v is a parity vector, with ones at k_0<...<k_(o-1), then on its unique
residue class modulo 2^j (by the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only),

    T^j(n) = (3^o n + sum_i 3^(o-1-i) 2^k_i)/2^j.

Thus for a fixed B the last term is C m+d with C=3^o and integer d>=0.
For the periodic parity word 1110 the periodic rational is -19/11:
its first three odd steps and then an even step return it to -19/11.
Its 2-adic digit preperiod is 1110 and its subsequent least-significant-first
period is 0111010001. A direct division recurrence proves these facts:
replace a/b by (a-e b)/(2b), e=a mod 2, when extracting digits, and use the
shortcut rational map for parities. Every ten-bit digit period has five ones.
For j divisible by 20 the residue B_j=(-19)*11^(-1) mod 2^j therefore has
imbalance I(B_j)=2 popcount(B_j)-j=4 and o=3j/4.
The other family is B_j=2^j-1, with imbalance j and o=j.

The rational points only specify residues. All integers in (1) are positive
and retain their actual leading one. The exact offset d may depend on j; K
will tend to infinity with j fixed before j is allowed to grow.

## 2. Positive Walsh degree bookkeeping

Factor q as a sum of squares and write its vector of scalar readouts as
f(w)=F G_w s. Put M=(N_0+N_1)/2, Dlt=(N_1-N_0)/2, A=I+M. A uniform digit
operator is A+xi Dlt, with independent signs xi in {-1,1}.

For a Walsh subset of a positions in a word of length K, let x_0,...,x_a
be the intervening gap lengths. Its vector coefficient is

    H_a(x_0,...,x_a)=F A^x_a Dlt A^x_(a-1) ... Dlt A^x_0 s.

The order convention can be reversed without changing the argument. Since
the algebra is nilpotent, A^x is a finite binomial polynomial and H_a is a
polynomial vector in its a+1 independent nonnegative gap variables. Let d_a
be its total degree, omitting identically zero H_a. Orthogonality gives

    p(K)=E ||f(U_K)||^2
        = sum_a sum_(x_0+...+x_a=K-a) ||H_a(x)||^2.          (2)

Each nonzero summand in a has degree a+2d_a as a polynomial in K. Its leading
coefficient is positive: after division by that power, the sum is the simplex
integral of the squared top homogeneous polynomial (a=0 is evaluation).
A nonzero homogeneous polynomial cannot vanish on the whole positive simplex,
because scaling that simplex fills the positive cone. Therefore

    e=degree p=max_a(a+2d_a),       d_a<=floor((e-a)/2).       (3)

There is no cancellation between these nonnegative leading coefficients.
If e=0, all H_a with a>0 vanish and H_0 is constant; q is constant on all
sufficiently long words. The all-ones growing segments already contradict
weakness. Hence assume e>=1 and put lambda=e*[K^e]p>0.

## 3. Endpoint conditioning lemma

For a fixed j-digit suffix B, or a fixed j-digit prefix B, there are constants
alpha and beta, depending on the chosen end and the readout but not on B or j,
such that

    E q(U_K B) = p(K+j) + K^(e-1) [alpha I(B)+beta(I(B)^2-j)] + O_B(K^(e-2)). (4)

For prefixes the analogous formula has its own alpha', beta'. The remainder
can be bounded by C(1+j)^M K^(e-2) for j=O(log K), with fixed C,M depending
only on the representation. For e=1 the negative-degree remainder is zero.

Here is the coefficient argument, including cancellation-sensitive cases.
Expand the scalar function ||f||^2 in Walsh characters. For a fixed set E of
h endpoint positions, its coefficient is a sum over pairs of Walsh subsets
whose symmetric difference is E. Write the common subset as J; if |J|=a
and |E intersect first subset|=r, the two kernels have degrees d_(a+r) and
d_(a+h-r). If a_1 of the common positions are also in the fixed endpoint
block, only a-a_1 positions are summed over the long random interval. Thus
its K degree is at most

    (a-a_1)+d_(a+r)+d_(a+h-r) <= e-h/2-a_1.                (5)

Integer degrees imply that h>=3 contributes at most K^(e-2). For h=1 or
h=2 only a_1=0 can contribute at K^(e-1). The highest-degree coefficient
then does not depend on the exact endpoint positions or on j: upon scaling
the free positions by K, every fixed suffix position tends to 1, or every
fixed prefix position to 0. Polynomial summation over ordered free positions
gives the corresponding integral and endpoint terms. All changes of a fixed
offset lower the degree. Therefore the h=1 coefficient is the same alpha
for every endpoint position, and the h=2 coefficient is the same 2 beta
for every endpoint pair. Summing their signs yields I and (I^2-j)/2.
The h=0 coefficient is exactly p(K+j).

All the sums are finite-degree polynomial sums: split them at the fixed
positions and sum monomials on each ordered simplex. Their coefficients and
their number grow at most polynomially in j, since there are at most 2D
positions. This also proves the uniform logarithmic-block remainder used
below; it is not an interchange of an uncontrolled fixed-j asymptotic.

## 4. Inserting prefix increments lowers mean-square degree

For any product N_u of k increments, uniform K-digit suffix w obeys

    E ||F G_w N_u s||^2 = O(K^(e-k)).                       (6)

To prove this, expand every N_b as M +/- Dlt. In one term let r of the k
factors be Dlt, and k-r be M. Its a-position suffix Walsh coefficient is
obtained from H_(a+r) by taking k-r finite differences in the prefix gap
variables, then setting all those prefix gaps to fixed values (zero is
enough). Indeed Delta_x A^x=A^x M. Each finite difference lowers total
polynomial degree by one. The resulting coefficient has degree at most
d_(a+r)-(k-r). Summing its square over a free suffix positions has degree
at most

    a+2d_(a+r)-2(k-r) <= e-2k+r <= e-k.

There are finitely many terms, so the squared norm of their sum has the same
upper bound. A negative bound means that the polynomial vanishes identically.
Cauchy-Schwarz consequently gives

    E | <F G_w N_u s,F G_w N_v s> |
       = O(K^(e-(|u|+|v|)/2)).                             (7)

This estimate controls each inserted prefix increment without assuming independence of the top and bottom digits.

## 5. Two elementary digit estimates

First, let t be uniform on integers in [H,2H), and let its binary word exclude
the leading one. Then, uniformly over all H>=1,

    |E I(t)| <= 8,             |E (I(t)^2-L(t))| <= 32.     (8)

For proof write r=floor(log2 H) and decompose [H,2H) into maximal aligned
dyadic blocks. At most two have a given length 2^k. On such a block the
lower k digits are fair independent, and the fixed prefix after the leading
one has length h<=r+1-k. If its imbalance is a, the conditional moments are
E I=a and E(I^2-L)=a^2-h. The block weight is at most 2^(k-r).
Consequently the two absolute expectations are bounded by

    2 sum_(t>=0) (t+1)2^-t = 8,
    2 sum_(t>=0) ((t+1)^2+(t+1))2^-t = 32.

Second, fix an odd C and 0<=c<=C. Let t be uniform on the 2^R integers

    C*2^R + C*h+c,              0<=h<2^R.                  (9)

The expectations of any product of at most two digit indicators of t,
including indicators excluding its actual leading bit, differ from those for
uniform t in [C*2^R,2C*2^R) by O_C(2^(-R/2)). Low-low moments agree exactly
because C*h+c modulo 2^R is a permutation. High-high moments have O_C(2^-R)
error by counting grid points in fixed carry intervals. For a mixed moment
involving low position i, use the better of two bounds:

* In the input h parameter, the low bit has period 2^(i+1); counting whole
  periods within each interval of the high carry gives O_C(2^(i-R)).
* In the output y=(C*h+c) mod 2^R parameter, the high carry is determined by
  y modulo C, except O_C(1) boundary points. Count each residue modulo C
  within the alternating intervals for bit i, giving O_C(2^-i).

Their minimum is O_C(2^(-R/2)). Leading-bit deletion changes only the functions
of the high carry, so it is covered. Summing at most O_C(R^2) such terms
proves the same estimate with that factor for S_u(t)S_v(t), |u|+|v|<=2.
No claim of total variation convergence of the full digit word is used:
the law in (9) is supported on one arithmetic progression.

## 6. The far-end expectation

Fix C odd and d>=0, let m be uniform on [2^K,2^(K+1)), and set n'=Cm+d.
Choose R=ceil((8D+20)log2(K+2)), and write

    n'=t*2^(K-R)+w,            0<=w<2^(K-R).

For all sufficiently large K, d<2^(K-R). The word w is exactly uniform.
Conditional on w, t has the distribution (9) for some c(w) in [0,C]. This
follows by writing m=2^K+v_0+2^(K-R)h, where v_0 is the unique solution
of C v_0+d=w mod 2^(K-R). No independence of t and w is assumed.

Expand the top state:

    q(G_w G_t s)=sum_(u,v) S_u(t)S_v(t)
                       <F G_w N_u s,F G_w N_v s>.         (10)

Terms with |u|+|v|>=3 have absolute expectation
O_C((log K)^(2D) K^(e-3/2))=o(K^(e-1)), by (7).
For the remaining terms the preceding digit estimate replaces the conditional
t law, uniformly in w, by independent uniform t in [C2^R,2C2^R), with error
o(K^(e-1)). Our large logarithmic coefficient makes its error negligible
even against the coarse bound O(K^e) for the coefficient in (10).
The same bound removes the high-order terms of this independent model.

Apply the PREFIX version of (4) to the independent model. Put r=L(t)-R;
then |r-log2 C|<=1 and the word t has length O_C(log K). Equations (4),(8)
give

    E q(Cm+d) = p(K) + K^(e-1)[lambda log2 C + E_C] + o(K^(e-1)), (11)

where

    |E_C| <= lambda + 8|alpha'| + 32|beta'|.                (12)

This constant is independent of C and d. Only the little-o threshold depends
on those fixed parameters. If E_C does not converge with K, use the same
upper and lower bounds for its limsup and liminf; that is sufficient below.
In fact the rescaled uniform interval moments have limits, but they are
unnecessary. The statement (11) may equivalently be read as an interval bound
for the normalized difference, avoiding a convergence assertion entirely.

This proof fixes the order-of-limits issue: for each fixed B, hence fixed C,d,
let K tend to infinity first. The remaining O(1) bound is uniform in B.

## 7. Contradiction using two residue families

Combine (1),(4),(11). The source has length K+j; the target expected length
differs from K+log2 C by at most 1. Dividing by K^(e-1) and using the uniform
bound (12) shows that for every fixed B,

    (lambda + [e=1])(j-o log2 3) + alpha I(B) + beta(I(B)^2-j) >= -C_*, (13)

where C_* is independent of B,j,o,d. For B=2^j-1 the quadratic coefficient
in j forces beta>=0. For B=(-19)/11 mod 2^j and 20|j, (13) becomes

    -[(lambda+[e=1])((3/4)log2 3-1)+beta] j
       +4 alpha+16 beta >= -C_*.

The bracket is positive. Sending j through multiples of 20 is impossible.
Thus at least one actual finite segment has a negative average, and hence
at least one actual native edge violates weakness.

## Scope and controls

The statement excludes a certificate class; it does not exclude a possible
Collatz trajectory. Bounded 3x-1 cycles cause no contradiction, and no argument
from a growing finite 5x+1 prefix to divergence occurs. The same polynomial
endpoint argument could be used for another odd multiplier only after its own
two required residue families are supplied. No control transfer is automatic.

The retained native witnesses in `evidence/assets/native_witnesses.json` are exact finite illustrations, not
the proof of the all-degree statement. The elementary-sign readouts of degrees
four and six even produce a selected failing EVEN edge; this reinforces the
need to keep the conclusion at some native edge.
