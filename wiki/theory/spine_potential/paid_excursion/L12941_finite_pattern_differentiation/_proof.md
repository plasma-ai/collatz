---
name: theory/spine_potential/paid_excursion/L12941_finite_pattern_differentiation/_proof
title: "L12941: Proof"
desc: "Finite-pattern differentiation of survivor identities."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L12941: Proof

***

For shortcut T(x)=x/2 at even x and (3x+1)/2 at odd x, fix one
positive integer m. Put X_n=T^(4n)(m), O_n equal to the number of odd steps
before time 4n, p_n=3^(O_(n+1)-O_n), and

    16X_(n+1)=p_n X_n+b_n,  Y_n=X_n/3^O_n,  g_n=b_n/3^O_(n+1).

The full linear carry matrix at height h and width K has raw entries

    Araw_(i,j)=b_(i+j)3^(O_(i+K+1)+O_j-O_(i+j+1)), i<h, j<=K.

Dividing each row by its full nonzero integer gcd gives A(h,K); a zero row
remains zero. These equations are equivalent to sum_j c_j3^O_j g_(i+j)=0.
The original linear value is phi(c)=sum_j c_jX_j, with endpoint X_(h+K).

The coefficient stopping time sigma(m) is the first u>=1 with 3^o_u<2^u.
A positive coefficient survivor means sigma(m)=infinity. Every local word,
state and endpoint below belongs to this same original.

On a positive coefficient survivor no state can repeat. A repeated state gives
a positive cycle; its affine carry makes its coefficient multiplier less than
one, so repetitions eventually make the original coefficient dip. Hence the
positive integers X_n are distinct and X_n tends to infinity. This is where
ordinary positive integrality supplies escape, and is unavailable for arbitrary rational or 2-adic trajectories.

## Differentiation and the explicit root threshold

Fix K. For the actual length4K word starting at block n,

    Y_(n+j)=3^(-O_n)(a_j X_n+beta_(w,j)),
    a_j=16^(-j),
    beta_(w,j)=B_(w,j)/(16^j 3^(O_(n+j)-O_n)), 0<=j<=K.

There are finitely many beta vectors, one per local word. Let P be a rational
homogeneous polynomial and suppose P(Y_n,...,Y_(n+K))=0 for all sufficiently
large n. Then the one-variable polynomial P(a X+beta_w) vanishes at X_n.
All nonzero polynomials among this finite collection have a bounded set of
real roots. Since X_n tends to infinity, every sufficiently late occurring
word has P(a X+beta_w) identically zero. Its derivatives in X vanish too.
Consequently

    (D_a P)(Y_n,...,Y_(n+K))=0 eventually,
    D_a=sum_j 16^(-j) partial/partial z_j.             (ZD)

The argument can be iterated. This is a proved closure property of the ideal
of eventual homogeneous relations of this single orbit. It is not a claim
that unrelated finite kernel polynomials persist indefinitely.

There is also an explicit finite threshold. For a word of t=4j steps with r
odd positions s_0<...<s_(r-1),

    beta_j=2^(-t) sum_(l<r) 2^(s_l)/3^(l+1)
           <= 2^(-r)-3^(-r) <= 1/6,

and beta_j=0 when r=0. Let D=16^K 3^(4K), and let W be the sum of the absolute
integer coefficients of a degree-d P. Every coefficient of
D^d P(a X+beta_w) is an integer, with absolute sum at most
D^d W(7/6)^d. A nonzero such polynomial has every real root bounded by

    |X| <= 1+D^d W(7/6)^d.                            (ZR)

This follows directly by comparing a leading monomial with the sum of the
smaller ones for |X| greater than1+the maximum coefficient ratio. It makes
the local test effective for a specified P. It supplies no uniform escape
time for the orbit and no small W for a source-nonzero certificate.
For the displayed beta bound, the l-th odd position satisfies
s_l<=t-r+l. Summing (2/3)^l/3 gives beta_j<=2^(-r)-3^(-r).
This expression is at most 1/6 for integer r>=1 (equality at r=1);
for r>=2 it is no larger than 1/4-1/9. The common denominator D clears
every a_j and beta_j. The absolute sum of the coefficients of a monomial
after substitution is at most (7/6)^d; a nonzero integral leading coefficient
has absolute value at least 1. This verifies each constant in ZR.
