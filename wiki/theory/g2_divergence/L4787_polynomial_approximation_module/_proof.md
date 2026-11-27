---
name: theory/g2_divergence/L4787_polynomial_approximation_module/_proof
title: Elementary reduction and the exact evaluation kernel
desc: Leading-position cancellation preserves the monomial determinant and gives predictable degrees; primitive linear divisibility identifies the integer evaluation kernel.
tags: []
sources: []
created: 2026-10-28T11:53:37Z
updated: 2026-10-28T11:53:37Z
---

# Elementary reduction and the exact evaluation kernel

***

This proves
[[theory/g2_divergence/L4787_polynomial_approximation_module/_index|L4787]]
at author standing. The degree of a pair is the maximum of its
coordinate degrees; deg(0)=-infinity.

The rows (X^m,0),(F,1) are a Q[X]-basis of M_m and have
determinant X^m. For a nonzero row, its leading position is
the last coordinate attaining its degree. If the two rows have
the same leading position, subtract a suitable scalar times
a monomial multiple of the lower-degree row from the other
row to cancel the latter's leading term. Equal degrees permit
either row as the row being changed.

This elementary row operation preserves the basis and determinant.
For the changed row, the integer measure
2 deg(row)+leading_position strictly decreases: either its
degree decreases or the same degree has an earlier leading
position. Neither row becomes zero because the determinant is
nonzero. The sum of the two nonnegative measures therefore
decreases until the leading positions differ.

For two rows with different leading positions, their leading
coefficient vectors are independent. The determinant's degree
is the sum delta_1+delta_2, so that sum is m. Polynomial multiples
preserve each leading position. If the degrees of P V_1 and
Q V_2 differ, the larger cannot cancel; if they agree, their
independent leading coefficient vectors cannot cancel. Thus

    deg(P V_1+Q V_2)=max(deg(P)+delta_1,deg(Q)+delta_2).

This proves the asserted description of the degree-at-most-d
space, including the convention that a negative allowed degree
forces the multiplier to be zero.

At nonzero rational x the determinant of V_1(x),V_2(x) is
x^m, hence these two evaluated vectors are independent.
Each eligible row is itself in the degree-at-most-d space.
All of its polynomial multiples evaluate to scalar multiples
of it, so the evaluation rank is exactly the number of eligible
rows. Integer pairs span the same rational space after clearing
denominators; this does not assert an integral basis.

Finally suppose an integer pair (A,B) of degree at most d
vanishes at x=b/a with gcd(a,b)=1 and ab nonzero. Each nonzero
coordinate is divisible in Z[X] by the primitive polynomial
aX-b, by the rational root theorem and Gauss's lemma. Write
(A,B)=(aX-b)(A',B') with integer coordinates of degree at most d-1.
As aX-b has nonzero constant term, the X-adic order of

    (aX-b)(A'-B'F)

equals that of A'-B'F. The original pair lies in M_m exactly
when the quotient does. This proves both inclusions in

    ker(ev_x on K_d)=(aX-b)K_(d-1).

Clearing the denominators of each reduced rational row and
removing its integer content produces primitive integer rows
whose determinant is c X^m for some nonzero integer c.
That factor and every coefficient height must be retained.
The argument gives no subexponential bound for those heights
or for short independent integer combinations. Its algebra
also holds for signed and quinary analogues; no positive-orbit
exclusion follows from rank alone.
