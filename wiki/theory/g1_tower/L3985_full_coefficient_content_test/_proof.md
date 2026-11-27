---
name: theory/g1_tower/L3985_full_coefficient_content_test/_proof
desc: "Prime order gives an exact full-coefficient content test; top-rank deficiency is only necessary."
tags: []
sources: []
created: 2026-10-29T05:13:09Z
updated: 2026-10-29T05:13:09Z
---

# theory/g1_tower/L3985_full_coefficient_content_test/_proof

***

Use the complete parity word beginning with 1110 and followed, for i>=0,
by 1^(7+5i+epsilon_i)0(11010)^(5+i), where epsilon_i=popcount(i) mod 2.
Let C_t be its cylinder carry, C_0=0 and
C_(t+1)=3^(omega_t) C_t+omega_t 2^t, and let O_t count odd letters.
The two-adic source is xi=lim(-C_t 3^(-O_t)). At the end of 2k blocks put

    t_k=20k^2+57k+4, b(k)=16k^2+37k,
    alpha_k=(C_(t_k)+2^(t_k))/3^b(k), A_k(X)=27X+alpha_k,
    lambda=3^32/2^40,
    D_(N,a)(X)=det(lambda^binom(a+i+j,2) A_(a+i+j)(X)).

All coefficients are at the same original X. The full primitive part
of a nonzero rational polynomial means clearing its least denominator
and dividing the gcd of all resulting integer coefficients, up to sign.
Write ||P||_1 for the sum of absolute coefficients and v2(0)=infinity.

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|The complete coefficient identity]]
gives O_(t_k)=b(k)+3, v3(alpha_k)=-b(k), alpha_k odd at two, and

    nu(k)=v2(A_k(xi))=20k^2+67k+11+epsilon_k.

Set k2=min_coeff v2(D), k3=min_coeff v3(D), and let C6 be the
positive gcd of the integer coefficients of 2^(-k2)3^(-k3)D.
It is coprime to six. The following argument tests its odd prime factors.

Fix a,N and lambda=3^32/2^40. Removing rational row and column
scalings whose prime support is in {2,3} leaves

    K(X)_(ij)=lambda^(ij)(27X+alpha_(a+i+j)).

Let l be a prime not dividing six and e the order of lambda modulo l.
If e>=N, the leading determinant is a unit modulo l, so l cannot
divide C6. For e<N, retain rows c=0,...,e-1 and subtract row c
from row i=c+me for every i>=e. The latter rows become the constant
rows

    Delta_i(j)=lambda^(cj)
       (alpha_(a+i+j)-alpha_(a+c+j)).

The polynomial det K has degree at most e modulo l. Its X^e
coefficient is 27^e times the determinant of the e rows
(lambda^(cj))_j and the N-e rows Delta_i. Thus

    l | C6  =>  rank[V;Delta] < N.                         (C)

The reverse implication is false: every lower coefficient must vanish
as well. For clarity, the full coefficient of X^j is the sum over
the j-element subsets of the first e rows of the determinant obtained
by choosing their Vandermonde parts, choosing the constant parts of
the other first e rows, and retaining all Delta rows, times 27^j.
Vanishing of all these coefficients, not just the top one, is the
exact divisibility test. Higher l-adic content requires every coefficient
of the original K to vanish modulo l^v. The degree drop and constant-row
formulas above hold modulo l; they cannot be reused unchanged modulo
l^v merely from the order of lambda modulo l.

Thus C6=1 does not imply full top rank at every relevant prime. Rank
deficiency alone supplies neither quasi-periodicity of the heads nor
a quantitative higher-adic valuation bound.

## A complete-source counterexample

At a=1,N=18,lambda=3^32/2^40 and l=5, e=1. Exact reconstruction
from the literal parity word gives

    rank[V;Delta]=17,
    det K(0)=2 mod 5.

Thus the degree-one coefficient is zero modulo 5, but the constant
coefficient is nonzero. This is consistent with the retained C6=1.
It directly refutes the extra full-rank inference; it does
not refute the necessary condition (C), which is proved above.

## Finite scope

The literal-prefix replay checks every prime from five through 200000
whose lambda-order e is less than N. For N=4,6,10,18 there are
respectively 11,15,31,58 such primes. Their top ranks are full in
11,15,31,57 cases, while a nonzero polynomial evaluation excludes
all 11,15,31,58 primes. The sole deficient top-rank witness is the
mod-five example above. This does not factor every Vandermonde factor
or bound content at all primes or all orders.

No positive integrality is used in this algebraic test. A certificate
consumer must separately evaluate the same original polynomial at one
positive integer M, retain a valid nonzero-value guard, and pay its
ordinary norm. The signed and multiplier-five cycle controls are not
excluded by this local divisibility criterion.
