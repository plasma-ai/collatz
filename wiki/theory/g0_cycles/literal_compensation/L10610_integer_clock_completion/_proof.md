---
name: theory/g0_cycles/literal_compensation/L10610_integer_clock_completion/_proof
desc: "Exact integer clocks give a complete finite height-cap search and a sharp rational-interval criterion for rounded source tubes."
tags: []
sources: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10610_integer_clock_completion/_proof

***

Write Lr_i=2^e_i r_(i+1)-m r_i and D=2^A-m^K. The compatible
forcing at an integer state is b*2^v2(r_i), so its next state is uniquely
the one stated. At closure, divide each row by 2^h_i. Since y_i and b
are odd, m y_i+b is a positive even integer. Its equality to
2^(e_i+h_(i+1)-h_i)y_(i+1), with odd positive y_(i+1), forces a positive
exponent equal to its exact valuation. This includes the seam. Totals
telescope, retaining the presented counts(K,A).

The cyclic inverse has entries equal to b/D times positive products of
powers of 2 and m. The actual positive source formula x_i=b C(rot_i e)/D
implies b/D>0; hence b L^(-1) is entrywise positive even when b,D<0.
Since x=b L^(-1)1 and r=b L^(-1)2^h, normalization and the height cap
give x<=r<=2^H x componentwise. The seed range and every pruning bound
are therefore necessary. The deterministic recurrence plus explicit
seam check is also sufficient, proving finite completeness. Each seed
uses at most K transitions; the elementary operation bound is
O(K*2^H*x_0), apart from integer bit lengths and retained output.

At closure the full determinant identity is

    D r_0 = b sum_i m^(K-1-i)2^(S_i+h_i).

Thus every accepted ordinary target retains all prime powers of
d=abs(D)/gcd(abs(D),abs(b)). With b=1 this is full D admission.
The congruence has not disappeared: it is enforced by the final return.
The primitive-period/maximum rank must still be checked against the
original primitive source, never a repetition of it.

For the tube statement, floor(alpha*x_i) lies within R of r_i exactly
when

    (r_i-R)/x_i <= alpha < (r_i+R+1)/x_i.

All intervals intersect iff every lower endpoint is strictly less than
every upper endpoint. Cross-multiplication gives

    x_j*r_i-x_i*r_j < R(x_i+x_j)+x_i.

Solving these strict integer inequalities gives the stated maximum.
If radius R works for 2^q r, divide alpha and its error bounds by 2^q.
The resulting lower error R/2^q is no larger than R and the upper error
(R+1)/2^q no larger than R+1. The radius R interval for r therefore
also has a point. Scaling cannot improve the minimum.

This is a consumer and a finite search reduction, not nonemptiness.
For a nontrivial ordinary 3x+1 source all odd phases are at least3, so
2^A=product(3+1/x_i)<4^K. A same-count target cannot be the repeated
odd fixed point1, which would require A=2K; nevertheless a new closed
seed with smaller original rank has not been forced.
