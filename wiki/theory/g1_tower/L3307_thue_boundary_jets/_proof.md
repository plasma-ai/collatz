---
name: theory/g1_tower/L3307_thue_boundary_jets/_proof
desc: Dyadic summation, binary nonperiodicity and exact factor division determine the true boundary jets.
created: 2026-10-27T20:02:51Z
updated: 2026-10-27T20:02:51Z
---

# theory/g1_tower/L3307_thue_boundary_jets/_proof

## General literal reset jets

Let p_0=0, let p_j and G_j be strictly increasing nonnegative integers,
G_0=0, and let c_j=2^G_(j+1)-2^G_j. The series
Phi(Z)=sum c_j Z^p_j and all its Hasse derivatives converge at every
integral dyadic point. Telescoping and summation by parts give

$$
 \Phi(1)=-1,\qquad
 \Phi'(1)=-\sum_{j\geq1}2^{G_j}(p_j-p_{j-1}).
$$

For a sum through j=N-1 the latter identity has boundary term
2^G_N p_(N-1), which tends to zero dyadically.

If E=B Phi-A has contact L at zero and deg A,deg B<=D, all remaining
coefficients use only c_j with p_j>=L-D. Consequently every Hasse
derivative of E at 1 is divisible by 2^b0, where
b0=min{G_j:p_j>=L-D}. Extra precision may occur. Finite congruences
on these true jets are finite-index restrictions and have the normalized
scope proved in L3305; exact equations are different.

## The irrational first jet

For d_j=1+j+t_j after removing the initial depth, summing the depths
gives the displayed p_(2i) and p_(2i+1). Pairing the derivative terms gives

$$
 \Phi'(1)=\sum_{i\geq0}4^i(6i^2+16i+6+t_i)
          =\frac23+\sum_{i\geq0}t_i4^i.
$$

Here the dyadic geometric sums are
sum 4^i=-1/3, sum i4^i=4/9, and sum i^2 4^i=-20/27.

The base-four digits of the last sum are exactly t_i. A rational
element of Z_2 has an eventually periodic base-four expansion: in
the ordinary division recurrence for a fraction with odd denominator,
the integer numerator states eventually lie in a bounded interval.
There are only finitely many such states, and the update is deterministic.

The sequence t is not eventually periodic. If it had eventual period
p>0, then for all sufficiently large k,
t_(2^k-p)=t_(2^k)=1. But binary complementation in k positions gives
t_(2^k-p)=(k-s_2(p-1)) mod 2, which alternates with k. This proves
irrationality of Phi'(1).

## Exact single-boundary factor collapse

For K=1 the condition is A(1)+B(1)=0. For K>=2 the first two equations are

$$
 A(1)+B(1)=0,\qquad
 B(1)\Phi'(1)-B'(1)-A'(1)=0.
$$

Irrationality forces B(1)=A(1)=0. Divide both polynomials by Z-1,
integrally, and decrease the required number of vanishing jets by one.
Induction proves the stated equivalence for all K. The reverse
implication follows directly by multiplying the residual by (Z-1)^(K-1).
Division by Z-1 preserves contact at zero because its constant term is
a unit.

For the weighted coefficient norm
N_d(P)=sum_i |P_i|2^i3^(d-i), direct and reverse triangle inequalities give

$$
 N_{d-1}(P)\leq N_d((Z-1)P)\leq5N_{d-1}(P).
$$

In the lower bound, multiplication by the constant term contributes
3N_(d-1)(P), and multiplication by Z contributes 2N_(d-1)(P).
Lowering the clearing degree along with factor removal changes
3^d (Z-1)P(2/3) into -3^(d-1)P(2/3). Thus the primitive image is
preserved up to sign. The same factor divides the complete prefix
graph, so its removal does not increase the paid coefficient norm.

## Coupled boundaries

Put P_i=2i^2+4i and Q_i=2i^2+6i+3. For either t=0 or t=1,

$$
 (1+Z)Z^t+(Z-1)(-Z)^t=2Z.
$$

The even-indexed terms of Phi give the first sum in R. Since Q_i is
odd, the odd-indexed terms give the second. This proves the formal
identity. Each Hasse jet of R at 1 is a sum of 4^i times a rational
polynomial in i, hence rational by repeated differentiation of the
geometric series. In particular
R'(1)=2/3. Differentiating its definition gives
R'(1)=-1+2Phi'(1)+Phi(-1), proving the displayed relation 5/3.

For E=B Phi-A, impose
B(Z)-B(-Z)=O((Z-1)^(K-1)). The first K jets of
(1+Z)E(Z)+(Z-1)E(-Z) then equal those of
B(Z)R(Z)-(1+Z)A(Z)-(Z-1)A(-Z). For K=2 the resulting three rational
conditions are

$$
 \begin{split}
 B(1)&=B(-1),\\
 A(1)+B(1)&=0,\\
 5B(-1)-6B'(1)-6A'(1)-3A(-1)&=0.
 \end{split}
$$

They do not force B(1)=0. They also do not eliminate the companion
value Phi(-2/3) in an evaluation argument. No such arithmetic closure
is asserted here.
