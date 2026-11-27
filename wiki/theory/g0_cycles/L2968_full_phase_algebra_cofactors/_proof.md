---
name: theory/g0_cycles/L2968_full_phase_algebra_cofactors/_proof
desc: "The full phase algebra keeps noncoprime components and makes every selected cyclic cofactor affine in the source minimum after its forcing factor."
tags: []
sources: []
created: 2026-10-28T00:58:36Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2968_full_phase_algebra_cofactors/_proof

***

**Verification record.** This is a complete author-recorded argument,
tier 0, with finite author checks. No independent review, formal proof,
claim of priority or proof of L526 is asserted. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/_index|portable exact evidence]]
reconstructs its stated controls. The general deductions use the written
proof; numerical experiments are not a universal premise.

Write mu*x_i+c=2^{e_i}x_{i+1} for one closed odd cycle,
with positive exponents, K phases, A=sum e_i, B_0=0 and
B_{t+1}=B_t+e_t. Extend x periodically and B by B_{t+K}=B_t+A.
Put D=2^A-mu^K and S_t=sum_{0<=u<t}mu^{t-1-u}2^{B_u}; S=S_K.
Then D*x_0=cS. For positive forcing and positive labels, D>0;
rotate to the minimum m=x_0. The target uses mu=3,c=1.
All signed and multiplier-five controls keep their native mu and c.
N_{2,3}(z)=|z|_infinity |z|_2 |z|_3 for nonzero rational z;
core_6(n) removes all factors two and three from |n|.

## Full phase algebra

**Proved.** For every positive exponent word, use the full algebra

    R = Q[X]/(X^K-2^A),
    P(X) = sum_(t=0)^(K-1) 2^B_t X^(K-1-t),
    V_t = 2^B_t x_t,
    Q(X) = sum_(t=0)^(K-1) V_t X^(K-1-t).

The ordinary affine rows, including the closing row, give

    (X-mu) Q = c P  in R.                              (7.1)

At intermediate coefficients this is V_(t+1)-mu V_t=c2^B_t.
At the constant coefficient it is 2^A m-mu V_(K-1)=c2^B_(K-1).
The determinant of multiplication by X-mu is, up to sign, D.
No component of R is discarded.

Put ell_t=ceil(At/K) and

    E_t=2^ell_t X^(-t),
    G=X^(-(K-1))Q=sum_t a_t E_t,
    a_t=V_t/2^ell_t=2^(B_t-ell_t)x_t.

The E_t form a basis even when gcd(A,K)>1. Its determinant relative
to the X power basis is, in absolute value,

    2^(sum_(t=1)^(K-1)ell_t-A(K-1))
      =2^((K-gcd(A,K)-A(K-1))/2).

For t>0, E_t=2^{ell_t-A}X^{K-t}, so the first determinant
expression follows from a permutation and the displayed scalings.
Pair t with K-t in the ceiling sum: ell_t+ell_{K-t} is A+1,
except at the gcd(A,K)-1 interior multiples where it is A.
This gives the second expression, including the noncoprime case.

This is a paid dyadic basis change, invertible over Z[1/2]; it is not
being called an integral maximal-order basis of index one.
In phase indices u,v, set t=(u-v) mod K. The multiplication matrix is

    M_(u,v)=2^(ell_t+ell_v-ell_u-A[u<v]) a_t.            (7.2)

The exponent outside a_t is either zero or one. If gcd(A,K)=1,
X=theta^A with theta^K=2 identifies E_t with theta^((-At) mod K).
Thus (7.2) is exactly the theta multiplication matrix after the declared phase
permutation. In this identification the two dyadic basis determinants
cancel; no Vandermonde or field-component index is dropped.

For (1,3), the full balanced algebra is Q[X]/(X^2-16), with
E_1=4/X and E_1^2=1. Its G is

    5/7+(11/14)E_1,

whose full norm is -3/28 and whose two/three norm is 1/7. The value
3/2 on one component loses the other component -1/14. This retains the denominator in the noncoprime 5/7 case. It does not supply a universal strict minor.

**False extension: primitive positive words need not have nonzero full
norm in this full algebra.** A reusable family takes four blocks of
length k, each with k-1 initial exponents one and final exponent making
its block total b-1,b,b+1,b. Before rotating to the minimum,

    P(X)=P_k(X) R(X^k),
    P_k(X)=sum_(j=0)^(k-1)2^j X^(k-1-j),
    U=2^b,
    R(Z)=(Z+U)(Z^2-(U/2)Z+U^2).

For b>k, P_k has no root of modulus 2^(b/k), and the quadratic factor
of R is nonzero at the four roots of Z^4-U^4. Therefore the exact gcd
of P and X^(4k)-2^(4b) is X^k+2^b. Multiplication by G has rank 3k.
Both tested words are primitive and have minimum greater than one:

| k,b | minimum-rooted word | minimum | rank/full dimension |
| --- | --- | --- | --- |
| 3,5 | (1,1,3,1,1,2,1,1,3,1,1,4) | 23579/8765 | 9/12 |
| 5,8 | (1,1,1,1,4,1,1,1,1,3,1,1,1,1,4,1,1,1,1,5) | 19373387/1619605 | 15/20 |

Their full norm is zero. Selected nonzero minors remain available;
primitivity alone cannot be used as their full-norm nonvanishing proof.

## Affine cyclic cofactors

**Proved; this specializes the retained L2962 Green-cofactor mechanism
to the full phase matrix and its row operations.** Extend B periodically
by B_(t+K)=B_t+A and put, for signed integer t,

    sigma_t=sum_(0<=i<t)2^B_i/mu^(i+1)              if t>=0,
    sigma_t=-sum_(t<=i<0)2^B_i/mu^(i+1)            if t<0.

The actual two-sided source gives

    mu^(-t) 2^B_t x_t = m+c sigma_t.

For signed lifts of the phase row/column indices, (7.2) becomes

    M_(u,v)=2^(ell_v-ell_u)mu^(u-v)(m+c sigma_(u-v)). (7.3)

Thus its free-root coefficient is a rank-one row/column product,
including masks crossing the cyclic seam. Subtracting a first row and
column, or expanding along the rank-one part, gives for every n-minor

    Theta=c^(n-1)(a m+b c),                           (7.4)

with all stated row/column scalars included in a,b. Their denominators
use only two and the native multiplier. Every fixed linear row operation
preserves rank at most one of the free-root part, so (7.4) also holds
for the integral unit transforms in L2969. It holds on the actual closed source;
one cannot replace cyclic rows by independently chosen open paths.

Let q be the reduced denominator of m. It divides D and is prime to
2*mu. Every phase has denominator q: the cyclic rational formula
gives a denominator dividing the odd D, and each affine row preserves
the denominator at primes dividing D because mu is invertible there.
Thus every original matrix entry has denominator dividing a power of
two times q. For c=1, q times any original or integrally row-transformed
raw minor is dyadic integral. In particular,
the remaining non-dyadic denominator divides q, even though the raw
polynomial has degree n. This follows by intersecting (7.4)'s denominator
bound with the original matrix bound, which has no multiplier-prime
denominator. It is not permission to change literal clearing: replacing
(m,c) by (qm,qc) still multiplies Theta by q^n.

In the declared adaptive degree repair, the
best original/modified adaptive cubic and its best quartic border reduce,
up to two/three units, to the same form

    c^(n-1)(4409721 m+4907449 c).

The third control's best cubic and quartic also have the same reduced
affine coefficients. The prime-cancelling control changes from
(615339,687211) to (28387,34211). These are computed identities, not a
claim that every border is proportional.
