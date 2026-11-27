---
name: theory/models_computation/sparse_transport/L8069_positive_contact_cone/_proof
title: "Positive contact forms exist at arbitrarily large orders"
desc: "Positive contact forms exist at arbitrarily large orders."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T17:43:34Z
---

# Positive contact forms exist at arbitrarily large orders

***

## The rational polynomial module

Let E_<J be the truncation and put

    M_J={(P,Q) in Q[X]^2 : QE-P is divisible by X^J}.

The rows (E_<J,1),(X^J,0) form a polynomial basis with determinant -X^J.
The leading position of a row is the last component attaining its maximum
degree. If two rows have the same leading position, subtract a rational
monomial multiple of the row of lower degree from the other to cancel that
leading term. On the changed row the integer 2*degree+leading-position
strictly decreases. The nonzero determinant prevents a zero row. This
terminates with different leading positions and determinant still -X^J.

For the resulting basis u,v, the leading positions imply

    degree u+degree v=J,
    degree(fu+gv)=max(degree f+degree u,degree g+degree v).

When the two degrees on the right tie, the component of the later leading
position cannot cancel. The same leading-position argument shows that the
leading determinant term cannot cancel, proving the degree sum.

## Balanced and unbalanced orders

Take J=3r+1. If both basis rows have degree at most 2r, their evaluations
at q have determinant -q^J and span R^2. The preimage of the strictly
positive quadrant is a nonempty open set of combinations. Choose rational
coefficients in it and clear denominators to get integer P,Q. For rational
q one can instead solve exactly for the evaluation (1,1).

If the larger degree exceeds 2r, the smaller e_r is at most r. The gcd
of that smaller row's two components divides X^J, so it is a rational
multiple of X^s_r. The row cannot have Q=0, since a nonzero row (P,0)
has degree at least J. Removing the common monomial gives a reduced
rational function R_r=P_r/Q_r of degree at most r-s_r, Q_r(0)!=0, with

    E-R_r=O(X^(3r+1-s_r)).

Indeed if the reduced Q vanished at zero, the displayed positive contact
would force the reduced P to vanish also, contradicting reduction.

Suppose the unbalanced case held for all sufficiently large r. The cross
product of R_r and R_(r+1) has degree at most 2r+1-s_r-s_(r+1), whereas
its zero order is at least the minimum of 3r+1-s_r and 3r+4-s_(r+1).
Both orders strictly exceed that degree. The cross product is identically
zero, so the fits all agree. Their contact orders tend to infinity;
therefore E is formally rational.

Thus a formally irrational E has balanced orders at arbitrarily large r.
If E is rational, use its fixed reduced identity QE=P instead. Bounded
coefficients make E analytic in the unit disk, and nonnegative nonzero
coefficients give E(q)>0. The reduced Q cannot vanish at q, because then
the analytic identity would force P(q)=0 also. Change common sign and
clear denominators. This fixed positive pair works for every large r.
No bound for its coefficients, nor for those at balanced orders, was used.

## Signed original-target forms

Now take the integer coefficient specialization in the statement. Formal
contact gives v2(Q(q)E(q)-P(q))>=63J in Q_2. The rational polynomial
denominators are powers of the odd A, so I=A^d(sQ(q)-tP(q)) is an integer
with the same lower divisibility. Its ordinary real sign is negative since
s<0<t and P(q),Q(q)>0. The coefficient triangle inequality at 0<q<1 gives

    2^(63J)<=|I|<=max(|s|,t) A^d(||P||_1+||Q||_1).

The real and 2-adic sums of E have not been equated. The proof uses real
values of finite polynomials for the sign and a separate 2-adic equality
for divisibility. It has no fixed coefficient ceiling, but gives no small
coefficient supply. In the actual-source application s/t retains the
original height, so the quantitative selection problem remains open.

The evidence checks the polynomial row reductions, their determinant,
degree sum, leading-position progress and reduced fits on 18 finite
prefix/order pairs. Its source tests use four fixed complete originals
at six orders each. These checks supplement the proof and do not turn
finite small coefficients into a uniform estimate.
