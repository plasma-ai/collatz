---
name: theory/models_computation/fixed_source_rigidity/L11301_finite_source_ceiling/_proof
title: "L11301: proof"
desc: "Hadamard forcing on a finite interval of orders and the constructed boundary signs give explicit finite source ceilings."
tags: []
sources: []
created: "2026-10-29T16:00:00Z"
updated: 2026-10-29T16:12:35Z
---

# L11301: proof

***

All indices below are measured from the fixed shift s, and every endpoint
through s+2b+1 belongs to the same ordinary source. Write E(X) for its
finite binary digit polynomial through degree2b, extended by zeros.
Let B(0)=1 and B(k)=(k+1)^((k+1)/2)/2^k.

## Integral circuits force column membership

Every t-by-t zero-one determinant has magnitude at most B(t): adjoin a
row and column of ones, turn the remaining entries into plus or minus
ones, and apply the row-norm determinant bound to the resulting
(t+1)-by-(t+1) matrix. B(t) is nondecreasing for integer t>=0.
The rational left kernel of a zero-one matrix with k columns is spanned
by its minimal row dependencies. Each such dependency has at most k+1
rows and an integral cofactor representative with coefficients bounded
by B(k). A zero row is the rank-zero case. Dividing all coefficients by
their gcd can only decrease this bound.

For H_(r,j)=e_(s+r+j), 0<=r<=k+1 and0<=j<k, every integral kernel row
lambda has Phi=sum lambda_r y_(s+r) divisible by q^k. The geometric
bound gives

    sum_(r=0)^(k+1) y_(s+r) < (y_s+1)rho^(k+1)p/c.

Thus the strict inequality

    B(k)(Y+1)rho^(k+1)p/c < q^k                       (H)

makes every circuit value zero. Their rational span is the entire left
kernel, so the state vector (y_s,...,y_(s+k+1)) is in the rational column
space of H. The logarithm of the right-to-left ratio in(H) has second
derivative -1/[2(k+1)] on real k>=0. It is concave, so the two assumed
endpoint inequalities establish(H) for every integer d<=k<=b.

## A chain with its actual boundary value

Choose rational mu_0,...,mu_(k-1) expressing that state vector in the
columns and put

    M_k(X)=sum_(j<k) mu_j X^(k-1-j),
    A_k(X)=(q-pX)M_k(X)-c X^k,
    P_k(X)=(A_k E)_(<k).

The k+1 state recurrence equations at starts0,...,k imply

    A_k E-P_k=O(X^(2k+1)), deg A_k<=k, deg P_k<k,
    A_k(beta)=-c beta^k !=0.

The cross-determinant A_(k+1)P_k-A_k P_(k+1) has degree at most2k
and vanishes to order at least2k+1, so it is zero. All P_k/A_k agree.
Reduce the pair at order b. Removing its polynomial gcd loses at most
b powers of X, leaving contact at least b+1. Reintroducing the factor
for the order-d pair cannot lower that contact. Hence

    A_d E-P_d=O(X^(b+1)).                            (1)

This argument allows defective denominators and common factors at X=0.

The order-d construction has the additional identity

    P_d(beta)=p beta^d y_s.                          (2)

Indeed, in degrees below d the term-c X^d contributes nothing. Evaluating
the truncation of(q-pX)M_d E at beta telescopes to
q beta^(d-1)(M_d E)_(d-1), and that last coefficient equals y_s.
Thus A_d(beta)<0 and P_d(beta)>0, and
p y_s A_d(beta)+c P_d(beta)=0 exactly. Treating this last expression as
a nonzero integer would be an invalid branch of the argument.

## Paying the coefficients and closing by sign

Let t<=d be the rank of H at order d. It is positive because its column
space contains a positive state vector. Choose t independent columns
and a nonsingular t-row restriction. Cramer's rule gives a solution
supported on those t columns. Each entry has magnitude at most
t B(t-1) max_(r<=d+1)y_(s+r), since the nonzero integer denominator has
absolute value at least1. Therefore

    ||mu||_1 <= d^2 B(d-1)(Y+1)rho^(d+1)=M.

The absolute determinant D of the selected minor is a positive integer,
D<=B(d), and clears every coefficient. Replace(A_d,P_d) by D times
that pair, writing(A,P). Then

    ||A||_1 <= D[(p+q)M+c],
    A(beta)=-Dc beta^d<0, P(beta)=Dp beta^d y_s>0.

Since E(beta)>=0, |A(beta)E(beta)-P(beta)|>=P(beta). On the other hand,
(1), b+1>d and binary coefficients give the upper tail estimate

    |A(beta)E(beta)-P(beta)| <= ||A||_1 beta^(b+1)/(1-beta).

Combining the two estimates and using1-beta=c/p yields

    Dc y_s <= ||A||_1 beta^(b+1-d)
            <= D[(p+q)M+c]beta^(b+1-d) < Dc.

This contradicts y_s>=1. D cancels; no conductor or odd denominator is
silently discarded, and no positivity of an arbitrary Padé numerator
is assumed.

## Certified instances and limits

The evidence evaluates the logarithms of the two(H) inequalities and
the final strict inequality using160-bit Arb enclosures. Every lower
endpoint is strictly positive for these exact integer choices:

| p/q | Y | d | b | Excluded endpoint |
| --- | --- | ---: | ---: | ---: |
| 9/8 | 10^3 | 8 | 173 | s+347 |
| 243/128 | 10^840 | 1596 | 13693 | s+27387 |
| 2187/2048 | 10^125782 | 120576 | 14121039 | s+28242079 |

These are certified cutoffs, not optimized ceilings. The exact symbolic
reduction extends each three-inequality check to every smaller positive
source and every intermediate order. No enormous digit-word enumeration
is being substituted for that reduction.

The native charts transfer these exclusions only when their actual
y_s lies under the stated cutoff. They give no estimate for every
original, and no constants uniform over unbounded shifted states.
The opposite-carry3x-1 controls fail the sign/positivity setup; complete
5x+1 cycles have p/q<1. The positive3/2 infinite control does not meet
these three sufficient inequalities. Signed0,-1 fail y_s>=1.
