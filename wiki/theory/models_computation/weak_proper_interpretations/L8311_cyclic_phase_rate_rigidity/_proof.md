---
name: theory/models_computation/weak_proper_interpretations/L8311_cyclic_phase_rate_rigidity/_proof
desc: "Sparse recurrent binary words force equality of two cyclic orbit polytopes, whose vertex equation has no nonzero root-of-unity mode."
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L8311_cyclic_phase_rate_rigidity/_proof

This is a self-contained author proof of the [statement](_index.md).
We first prove its algebraic intermediate assertion, then derive
that assertion's hypotheses from native weakness in this class.
All indices below are modulo d. Write mu=log r>0 and

    beta_i=log |a_(1,-1-i)/a_(0,-1-i)|,
    (S beta)_i=beta_(i+1),
    H_beta(c)=max_j sum_i beta_(i-j)c_i.

The reversed indexing only records that bit position i is counted
from the least significant end, whereas the matrices act in the
opposite order.

## 1. Exact product formula

Let p be divisible by d, and let c_i(a) count the one bits of a
whose positions are i modulo d, using exactly p bits. The product
P_a is diagonal: every digit advances the phase by one and the
total advance is zero. Starting at phase j, replacing a zero bit
at position i by one changes the logarithmic magnitude by
beta_(i-j). An all-zero word traverses each phase p/d times.
Therefore

    log rho(P_a)=p mu+H_beta(c(a)).                 (1)

Signs have no effect on this formula. Leading zero bits in this
block are allowed; this does not change the leading digit of an
integer prefix used to realize repetitions of the block.

## 2. Sparse words on genuine multiplication-three cycles

For p=2d(3N+1), the exact valuation is

    v_3(2^p-1)=1+v_3(d)=t.                        (2)

For completeness, write 2^p=4^(d(3N+1)). If 3 does not divide m,
(4^m-1)/(4-1) is m modulo three. Multiplying m by three raises
the valuation by one, since x^2+x+1 has valuation one whenever
x=1 modulo three. Iteration proves (2). Thus t is independent
of N. Multiples of 3^t modulo D=2^p-1 form a set on which
multiplication by three is a permutation: divide by 3^t and
work modulo D/3^t, which is coprime to three.

We claim the rate hypothesis implies, for every c in R^d with
nonnegative coordinates,

    H_beta(c)=H_((I+S)beta)(c).                   (3)

First take integral c. For each positive integer M, place M c_i
isolated one bits in phase i. Use one separate block of 2d
positions for each bit; consecutive occupied blocks then leave
at least d zero positions between their selected bits. A bottom
buffer, of fixed length B divisible by d, separates these bits
from a bottom correction. Choose B so that 3^(t+1)<2^(B-1).
Let h be the integer made from the isolated bits, all above this
buffer, and set

    a=h+z,  0<=z<3^t,  z=-h modulo 3^t.

The correction z has bounded length independent of M. Also 3z
fits strictly inside the bottom buffer. The upper part of 3a
therefore replaces each isolated one by the adjacent pair 11,
without any carries between pairs or from the bottom correction.
Its phase counts, apart from a vector bounded independently of
M, are the sums of the original counts and their one-position
shift. Hence

    H_beta(c(a))=M H_beta(c)+O(1),
    H_beta(c(3a))=M H_((I+S)beta)(c)+O(1).       (4)

Choose p of the specified form sufficiently larger than the
highest occupied position. Extra leading zero bits ensure
0<a<3a<D, and do not affect these counts. They can also ensure
both expressions in (1), for a and 3a, are positive: mu>0
and the count contributions have magnitude O(M). For example,
take p/M a sufficiently large fixed constant and then round
up to the required residue class modulo 6d. There are at most
6d additional positions in that rounding.

Thus a and 3a are nonzero members of a genuine finite
multiplication-three cycle, and clipping the radii at one is
inactive for both. The assumed equality and (1) cancel the
identical p mu terms. Divide (4) by M and let M tend to
infinity to prove (3) for integral c. Positive homogeneity
gives it for rational c; continuity gives all nonnegative real c.
The case c=0 is immediate.

Only bounded bottom changes and extra top zeros were used. No
claim about the digit statistics of 3^K, an arbitrary orbit,
or a typical word is needed.

## 3. The cyclic orbit polytope has no nonzero solution

Apply (3) at c=(1,...,1). It gives

    sum_i beta_i=2 sum_i beta_i,

so sum_i beta_i=0. Given any c in R^d, add a sufficiently large
multiple of (1,...,1) to make it nonnegative. Both support
functions in (3) are unchanged by that addition. Consequently
(3) holds on all R^d.

Let K be the convex hull of the cyclic shifts S^j beta. Equality
of support functions says

    K=(I+S)K.                                   (5)

Every distinct S^j beta is a vertex: all have the same Euclidean
norm, and the inner product with one of them is uniquely maximal
at that point. The map I+S is surjective, hence invertible, on
span K by (5). It permutes the vertices of K. In particular

    (I+S)beta=S^k beta                           (6)

for some integer k. If beta were nonzero, diagonalizing the
finite cyclic shift over C would give a root of unity zeta with

    1+zeta=zeta^k.

Taking absolute values forces Re zeta=-1/2. Thus zeta is a
primitive cube root of unity. But 1+zeta=-zeta^2 is not one
of 1,zeta,zeta^2, contradicting the equation. It follows that
beta=0. This proves equal digit magnitudes in every phase.

## 4. Native weakness supplies the needed cycle equalities

Suppose W is weak on every native start at least three. If s=0,
W=L fails 3->5, so s is nonzero. Let

    mu_b=(1/d) sum_j log |a_(b,j)|.

Since A_1^d=(product_j a_(1,j))I, its powers are bounded if
mu_1<=0. The actual K-step all-odd segment from 2^(K+1)-1
to 2*3^K-1 would then have source value at most K+O(1) and
target value at least K log_2 3+O(1), a contradiction. Thus
mu_1>0.

Here is the exact rate transport used below. Fix p, put D=2^p-1,
choose 0<a<D with b=3a modulo D nonzero, and set c=floor(3a/D).
For any fixed positive prefix u and k>=2, put

    m=2^(kp)u+a(2^(kp)-1)/D,
    B=b(2^p+1)+2-c.

Then 0<=B<2^(2p) and the actual edge 2m+1 -> 3m+2 has states

    source = A_1 P_a^k X(u),
    target = P_B P_b^(k-2) X(3u+c),             (7)

where B uses exactly 2p bits. The identity follows by expanding
3m+2; all maps in (7) are invertible. The length difference is
bounded independently of k. Positive-definite q and native
weakness therefore bound the squared norm of the target by a
constant times the squared norm of the source plus a constant.

Two cases give R_p(b)<=R_p(a), for R_p(a)=max(1,rho(P_a)).

- If p is coprime to d, the permutation underlying P_a or P_b
  is one cycle. Its d-th power is a nonzero scalar multiple of
  I. Every nonzero vector consequently grows at that product's
  spectral rate, with fixed upper and lower constants. Apply
  (7) with any u.
- If d divides p, both products are diagonal. Choose a
  coordinate attaining rho(P_b). The support of X(n) is exactly
  the support of s rotated by L(n) positions, because every
  digit is an invertible weighted shift. The arithmetic class
  n=3u+c contains arbitrarily large integers of every prescribed
  binary-length class modulo d: sufficiently large dyadic
  intervals contain every residue modulo three. Choose one
  fixed u so that X(3u+c) has a nonzero entry in the chosen
  coordinate. The target in (7) then grows at rho(P_b), whereas
  the source grows at most at rho(P_a). Positive definiteness
  and invertibility of P_B prevent masking. This proves the
  clipped inequality again.

These are comparisons of actual finite positive-integer states.
They do not assume that every residue-class span is the whole
space. On any finite multiplication-three cycle the inequalities
force equality of the clipped rates.

Take arbitrarily large odd p=2dN+1, which are coprime to d.
Now 3 does not divide D, so every nonzero residue lies on a
cycle. A word with h one bits has

    log rho(P_a)=(p-h)mu_0+h mu_1,              (8)

because its phase permutation is one cycle. In particular,
a=D-1 has p-1 one bits and b=D-3 has p-2 one bits. As
mu_1>0, both rates exceed one for all sufficiently large p.
Their equality in (8) forces mu_0=mu_1>0.

Finally take p=2d(3N+1). These lengths are divisible by d, so
the second case of (7) supplies rate inequalities. By (2), all
nonzero multiples of 3^t belong to finite cycles. Their rates
are therefore equal under multiplication by three. All the
hypotheses of Sections 1--3 now hold, with r=exp(mu_0)>1.

## 5. Common norm and the final contradiction

Choose positive h_j with h_0=1 and

    h_(j+1)=|a_(0,j)| h_j/r.

The product defining r makes this consistent around the cycle.
For H=diag(h_j), both H^(-1)A_b H/r are signed permutation
matrices. Thus the norm ||x||_* = ||H^(-1)x||_2 satisfies

    ||A_b x||_*=r||x||_*.

For the actual initialization X(1)=s, every positive integer n
therefore satisfies

    ||X(n)||_*=r^L(n)||s||_*.

If s is nonzero and q is positive definite, fixed constants
0<c<=C give

    c r^(2L(n))<=q(X(n))<=C r^(2L(n)).

Now use the actual K-step all-odd segment

    x_K=2^(K+1)-1  ->  y_K=2*3^K-1.

At step j its value is 2^(K+1-j)3^j-1, so every one of the
K starts is odd and at least three. The binary length gain is
K(log_2 3-1)+O(1). Since r>1, the lower bound for q(X(y_K))
eventually exceeds the upper bound for q(X(x_K)), as well as
the required length comparison. Hence W(y_K)>W(x_K), and at
least one actual edge of this finite segment violates weakness.
If s=0, W=L and the edge 3->5 already violates it.

## Scope, controls and verification

The intermediate conclusion about digit magnitudes is algebraic
and consumes whole-space cycle equality. Section 4 derives that
equality for this restricted class, using one initialized
positive-integer representation and positive-definite q. For a
quotient of a larger affine
representation, a full-source bound and comparable readout remain
additional inputs, as in
[[theory/models_computation/weak_proper_interpretations/L8310_compact_normalized_prefix_obstruction/_index|the compact normalized prefix criterion]].

The expanding-zero premise matters. If both scalar digit maps
are contractions of different magnitudes, every clipped rate is
one and the equality premise holds without equal magnitudes.

The multiplication-three step uses more than a generic expanding
odd multiplier. For multiplication by five, isolated bits become
ones two positions apart, replacing I+S by I+S^2. The nonzero
six-phase vector

    beta=(2,1,-1,-2,-1,1)

satisfies (I+S^2)beta=S beta exactly. Thus that sparse-word
control does not force beta=0 for five. This is not a certificate
for 5x+1, whose full comparisons are separate. Bounded cycles
of 3x-1 are also compatible with the argument: a particular
expanding representation failing a weak-value test says nothing
against a constant value on a bounded cycle. None of the varying
finite starts x_K is asserted to form one divergent orbit.

The proof above is noncomputational and author-recorded. Exact
first tests of the carry construction and the cyclic vertex
equation were exploratory checks; no finite census is used to
justify the all-dimension argument. No independent review or
whole-conjecture conclusion is claimed.
