---
name: theory/g1_tower/L11744_cheap_trace_contact_space/_proof
desc: A complete contact space of logarithmic height O(T) has polynomial rank two and a common residual degree at most k+19.
tags: []
sources: []
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T06:20:51Z
---

# theory/g1_tower/L11744_cheap_trace_contact_space/_proof

***

Let k>=3, r=2k, T=4^k-1, c=(T-1)/2, b=2k+21, h=c+b,
rho=T-h and R_k=4k+42. Fix a primitive alpha in F_(2^r).
Put s_i=(-1)^Tr(alpha^i), and change just s_c to obtain epsilon_i.
Let G=sum_(i=0)^(T-1) epsilon_i X^i. A contact pair (Q,R) has grade

    delta(Q,R)=max(deg Q,deg R+1),
    QG-R divisible by X^T.

The complete integer lattice K_h contains all such integer pairs of grade
at most h, with the Euclidean norm of EVERY coefficient of Q and R.
The pair component R and the lattice rank R_k are different objects.

## Short vectors in the complete metric

Let lambda_1<=...<=lambda_(R_k) be successive minima in the full pair
Euclidean metric. Each is at least one since the lattice is integral.
The cube of side 2/sqrt(R_k) lies inside the Euclidean unit ball, so
Minkowski's second theorem gives

    product_i lambda_i <= R_k^(R_k/2) covol(K_h).

For j=R_k-C, the last C+1 factors are at least lambda_j and the other
factors are at least one. Therefore lambda_j^(C+1) is bounded by the right
side. Substitution of [[theory/g1_tower/L11745_one_flip_partner_defect/_index|the complete covolume estimate]]
proves the stated H(k,C). The j independent vectors realizing this bound
include all Q and R coordinates, not a projection or truncated norm.

## Polynomial rank and the residual

[[theory/g1_tower/L11743_two_window_contact_grade/_index|The two-window argument]] gives minimum nonzero contact
grade at least c-k. A rational-function line of contact pairs has a minimal
polynomial contact generator. To check this, write its coprime polynomial
pair as (Q_0,R_0). If t=ord_X(Q_0G-R_0)<T, a contact multiplier must
contain X^(T-t); retain that required factor. If t>=T no factor is needed.
Every contact pair on the line is then a polynomial multiple of the retained
generator. Its grade-at-most-h subspace has dimension at most

    h-(c-k)+1=3k+22.

Since j>=3k+23, our j-dimensional space cannot have polynomial rank one.

For completeness, reduce its generated Q[X]-module to a basis B_1,B_2
with distinct leading positions, using component weights 0,1. Cancellation
of equal leading positions does not increase the greatest generator grade.
If their grades are delta_1,delta_2, the determinant has degree
 delta_1+delta_2-1 and generates the ideal of all pairwise determinants.
Thus delta_1+delta_2-1=T+deg F. Predictable degree gives dimension

    2h+2-delta_1-delta_2=2h+1-T-deg F=R_k-deg F

for the grade-at-most-h piece. It contains our j independent inputs, so
deg F<=R_k-j=C. This is also the general module argument of
[[theory/g1_tower/L10759_bounded_contact_defect/_index|L10759]]. Polynomial row reduction supplies no coefficient-height
bound and is not used to replace our short integer vectors.

## The asymptotic price and exact remaining gap

For C=k+19, the leading numerator term is (kT/2)(1+o(1)); the graph
and dimension terms are O(k^2). Division by k+20 proves
H(k,k+19)=(T/2)(1+o(1)). More generally any C(k)<=k+19 tending to
infinity makes H(k,C(k))=o(kT). Fixed C does not give that conclusion.

The common residual can still contain D=BX-A at the prescribed clock
A=2^(2k+25), B=3^(2k+18). Polynomial rank two is not specialized rank two.
The proof gives neither a last-minimum bound nor a cheap direction outside
this possible root hyperplane. [[theory/g1_tower/L11747_expensive_contact_escape/_index|A sparse non-trace control]]
shows why such an inference would require further source arithmetic.

At T=63,255,1023 the evidence checks j=32,35,38 complete independent
vectors and common residual degrees 14,0,0. Their full norm logarithms are
at most 2.713133,9.296835,31.305938; all contacts and both clock controls
are checked. These finite successes do not remove the cofinal root condition.
