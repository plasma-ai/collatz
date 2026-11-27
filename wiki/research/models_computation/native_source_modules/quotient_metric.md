---
name: research/models_computation/native_source_modules/quotient_metric
title: "Signed quotient overlap and the source price of grouping"
desc: "An exact cancellation objective for full native contacts, a scoped failure of uniform filter contraction, and primitive grouping bounds with every carry term retained."
tags: []
sources: []
created: 2026-10-30T01:20:00Z
updated: 2026-10-30T01:20:00Z
---

# Signed quotient overlap and the source price of grouping

The [complete contact representation](joint_lift.md) reduces each eligible
native cut to exact division by Delta=Q^2 V. Its positive Laurent inverse
does not, by itself, supply a strict contraction of excess price. The
missing information is how the two signs overlap after convolution at
contacts acquired from the same source. Grouping longer expanding blocks
has a separate cost: the reduced denominator of the normalized carry must
pay the original integer. Both conclusions below have author standing.
They decide between proposed metric shortcuts, without closing the
cofinal useful-height problem or the uniform arithmetic target.

## The exact signed objective

Use the notation of the joint-lift page. For a polynomial F, let
f_j=2^j [X^j]F. The weighted divisor has coefficients

delta_j=2^j [X^j]Delta/Delta(2), sum_j delta_j=1.

The Laurent inverse defines a probability measure mu on the integers:
its coefficients are those of Delta(2)/Delta(X), weighted at 2. They
are nonnegative and absolutely summable by (J9), and sum to 1.
Consequently, if h=delta*f, then f=mu*h exactly. These convolutions
are absolutely convergent, even though mu is not finitely supported.

For a real sequence h write h=h^+-h^- with disjoint nonnegative parts.
The elementary identity |a-b|=a+b-2 min(a,b) gives

||h||_1-||mu*h||_1
  =2 sum_j min((mu*h^+)_j,(mu*h^-)_j).                         (Q1)

Apply this separately to the two coordinates of a native pair (F,G),
oriented so Z=N F(2)+G(2)>0, and to its normalized numerator pair
(Delta F,Delta G)/Delta(2). Weight the head coordinate by N. If W is
the full quotient bill, W_H the full normalized numerator bill, and
Omega the correspondingly weighted sum of the two overlaps, then

W-Z=(W_H-Z)-2 Omega.                                          (Q2)

Thus the target W/Z-1=o(1/X_D) asks for overlap leaving
o(Z/X_D) negative mass. Positivity gives Omega>=0, but gives no
source-dependent estimate on that residual. Equation (Q2) is an exact
reformulation of the metric at these cuts, not a strictly weaker keystone.
It is not a nonvanishing theorem; Z=0 remains an excluded direction.

For the three retained exact head minima at the same original, the
fraction of input negative mass left after division is as follows:

| M | D | Fraction left | Normalized numerator excess |
| --- | --- | --- | --- |
| 98 | 57 | (0.00882,0.00883) | (40.802,40.804) |
| 126 | 71 | (0.000838,0.000839) | (30.989,30.991) |
| 126 | 79 | (0.001100,0.001101) | (16.500,16.502) |

The division makes a substantial finite improvement. Its complete
primitive affine pair and odd endpoint are unchanged. The resulting
excesses still fail the required source scale by more than 35 decimal
orders, as recorded on the joint-lift page. Neither a uniform gain nor
a primitive contradiction follows from these three comparisons.

## Why an operator-only strict contraction fails

For L>=4 set epsilon=1/floor(sqrt(L)). Let f have coefficients 1/L
on indices 0 through L-1, and -epsilon/L on L through 2L-1.
Its sum is 1-epsilon, norm is 1+epsilon, and total discrete variation
is 2(1+epsilon)/L. Translation by j changes its norm by at most j
times that variation. Since sum delta_j=1,

0<=||delta*f||_1-||f||_1
 <=[2(1+epsilon)/L] sum_j j|delta_j|.                           (Q3)

The lower inequality uses the positive inverse. Therefore

(||f||_1-(1-epsilon))/(||delta*f||_1-(1-epsilon)) -> 1,
||f||_1/(1-epsilon)-1 -> 0.                                   (Q4)

No factor theta<1 can bound the quotient excess by theta times the
numerator excess for all polynomials, even with quotient price tending
to 1. This is not a counterexample at a fixed hypothetical integer
survivor. The test at L=2^40 needs no enormous coefficient array: the
convolution is constant between the finitely many translated breakpoints.
Its exact ratio exceeds 0.99 for each of the three divisors.

There are also normal native finite controls, so normality and actual
window guards alone cannot supply a source-independent factor. In the
macro variable z set d=8L and take the word

(0^(d-1)1)^2,
A_0=1-z^d, P_0=z^(d-1), A_1=z, P_1=z^d.

Their determinant is -z^(2d), and both contacts have precision K=2d.
Lift the first pair to

B=Q A_0(X^ell/p), C=U A_0(X^ell/p)+Q V P_0(X^ell/p),

and multiply both coordinates by

Psi_L(X)=L^(-1) sum_(j<L)(X/2)^j
         -(epsilon/L) sum_(L<=j<2L)(X/2)^j.

The full degree is D=ell(d+1)+2L-1 and M=2ell d. For all sufficiently
large L the actual window guard holds: each literal block contains an
odd step, and the window width grows linearly. Each finite word has a
positive ordinary original by its exact parity residue; every endpoint
uses that original. Originals may vary with L.

Here is a uniform estimate on these finite controls. For any coefficient
sequence b of positive sum B,

||b*f-B f||_1 <= TV(f) sum_j j|b_j|.                           (Q5)

At weight 2, the two lifted coordinate sums are

B=(1-beta)(1-beta^d)>0,
C=U(2)(1-beta^d)+(1-beta)V(2)beta^(d-1)>0.

Their norms and first absolute moments are bounded independently of d:
the remote terms are bounded by constants times beta^d and d beta^d.
Both sums also have positive lower bounds independent of d. The same
facts hold after convolution with delta, which preserves those sums.
Apply (Q5) to each coordinate and weight by any positive original N_L.
After dividing by Z_0=N_L B+C, the error is O(1/L), uniformly in N_L.
Both full normalized excesses are consequently

2epsilon/(1-epsilon)+O(1/L),

so their ratio tends to 1. This family refutes a contraction factor
uniform in source, cut and contact. It says nothing against a factor
depending on the unchanged source, a result about minimizing rows, or
cofinal acquisition under a hypothetical divergent orbit. The retained
first test checks L=4,8,16 in all three languages, including literal
parities, full contact, coefficient clearing, entire affine content and
the nonunit endpoint. The asymptotic statement follows from (Q5), not
from extrapolating those nine cases.

## The source-conditioned state repair and its unpaid step

One can retain the source by converting zero-value digit contacts to
contacts of the actual integer state sequence. This is the mechanism of
[[theory/models_computation/fixed_source_rigidity/L11283_cofinal_useful_module_pairs/_index|L11283]],
with the complete original price treated in
[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|L11295]].
The following whole-coefficient bound makes the conversion's cost explicit.

Clear a rational chart once, writing
q u_(j+1)=p u_j+h c e_j, c=p-q>0, u_j integers, h>0.
For D_K(z)=sum_(j<K)e_j z^j and S_K(z)=sum_(j<K)u_(j+1)z^j,

(q-pz)S_K=p u_0+h c D_K-p u_K z^K.                            (Q6)

Suppose integer polynomials A,P obey A D_K-P=O(z^K) and
p u_0 A(q/p)+h c P(q/p)=0. The primitive linear polynomial q-pz
divides T=p u_0 A+h c P over the integers. Its quotient B is integral,
has degree at most max(deg A,deg P)-1, and satisfies

(q-pz)(A S_K-B)=h c(A D_K-P)-p u_K A z^K.                     (Q7)

The full terminal bank is essential; precision K is retained. Conversely,
an integer state contact supplies an integer P precisely when
(q-pz)B=p u_0 A modulo h c, coefficient by coefficient.

Backward Laurent division at weight 1 has absolute norm 1/(p-q), so

||B||_1 <= ||p u_0 A+h c P||_1/c
        <=(p u_0/c)||A||_1+h||P||_1.                          (Q8)

This is a source-paid conversion, not a useful original value. The
universal zero A=q-pz,P=0 already gives B=p u_0 nonzero. Its original
evaluation is still zero. The full positive gamma fixture gives another
nonzero state contact, of degrees 13 and 12, with all 18 source states
and the terminal term retained. A small useful state representative
outside the source-zero module is still required. The cofinal normal
acquisition in L11283 and the exact quotient geometry in
[[theory/models_computation/fixed_source_rigidity/L11308_source_zero_quotient_geometry/_index|L11308]]
do not supply its uniform height.

## Grouping pays a primitive denominator at the original source

Consider any complete identity

P N+E=Q N', P>Q, E>=0, N,N' positive integers, gcd(P,Q)=1.

Put g=gcd(P-Q,E), h=(P-Q)/g and e=E/g. Then gcd(h,e)=1 and
gcd(g,Q)=1. Subtract QN from the identity. It follows that

g divides N'-N,
hN+e=Q (N'-N)/g >= Q,
Q/h <= N+E/(P-Q).                                            (Q9)

This uses integrality of the unchanged original and endpoint. The
normalized carry E/(P-Q)=e/h has reduced denominator h. Thus a common
integer clearing H for grouped normalized digits must satisfy H>=h;
a proposed free modulus gain Q/H is bounded by the right side of (Q9).
This rules out amplification based on treating those denominators as
uniformly free. It does not rule out a construction that pays H and
obtains a different gain. The primitive form hN+e is positive and at
least Q; (Q9) itself supplies no small nonzero forbidden affine form.

The whole carry has a useful convexity bound. For an expanding chain
q_j N_(j+1)=p_j N_j+c_j, p_j>q_j>0, c_j>=0, write
w_j=(product_(k>j)p_k)(product_(k<j)q_k). Then

E=sum_j c_j w_j,
P-Q=sum_j(p_j-q_j)w_j.

Consequently E/(P-Q) lies between the extreme c_j/(p_j-q_j).
For the three literal block alphabets their upper bounds are 7,
287/115 and 2491/139. Any mixture of these blocks therefore satisfies

Q/h <= N+2491/139,                                            (Q10)

independently of time, switches and term count. This is a bound on a
specific primitive grouping price; it is not the missing phase or root
credit estimate. The finite test covers all 8190 GE words through length
12, all 126 words through length 6 in each other alphabet, and all 1554
mixtures of one through four blocks, checking every literal prefix.

For the complete reset, d_j=6+j+Thue(j), a_j=3^d_j and
b_j=2^(d_(j+1)+1). Since d_j>=6 and d_(j+1)<=d_j+2,

a_j-b_j >= 3^d_j-2^(d_j+3) >= 217.

With the full i-term bank E_i, the same telescoping identity gives

3^S_i-2^T_i
 =sum_(j<i)(a_j-b_j)2^T_j 3^(S_i-S_(j+1)) >=217 E_i.

At a fixed positive integral source M, (Q9) therefore becomes

h_i >= 217*2^T_i/(217M+1),
h_i=(3^S_i-2^T_i)/gcd(3^S_i-2^T_i,E_i).                       (Q11)

The forty-term check retains the original selected at precision T_40,
all forty summands, S_40=1040, T_40=1120, and its 1648-bit positive
odd, 3-free endpoint. Its reduced return endpoint still has 1646 bits.
The primitive return form has valuation 1123 and a 1643-bit odd part;
its entire positive coefficient bill divided by 2^1123 is that odd part.
The inequality does not give nonintegrality of this special tape, nor
of arbitrary H1 tapes. It specifies the cost a grouped-base repair must
retain. No endpoint is replaced by a unit.

## Controls, scope and the remaining input

The 3x-1 cycles at 5 and 17 have full (P,Q,E) equal to
(9,8,-5) and (2187,2048,-2363): positive deposition fails.
The 5x+1 cycles at 13 and 17 have (125,128,39) and (125,128,51):
P>Q fails. Their original return forms vanish, as they must.
The signed convolution identity itself excludes no orbit.

| Interface | Consequence and remaining supplier |
| --- | --- |
| GE root credit | The exact quotient metric and grouping cost are exposed. No lower bound on R_* or affordable cofinal original form is supplied. |
| Three ratios | Both arguments apply at each stated ratio, with full charts and contents paid. No infinite native language is excluded. |
| Mixed phase | (Q10) pays the complete mixed carry. It does not estimate cumulative phase or acquire a useful signed contact. |
| Thue reset | (Q11) keeps the entire growing sum and nonunit endpoint. Special-tape nonintegrality, arbitrary H1, cofinal selection and stabilization remain open. |
| Fixed-u0 stabilization | No stabilized residue is acquired from the finite original families. |
| Native re-entry | A later start must retain its full pullback to N; (Q9) at N_i is not an original-price estimate. |
| Common-endpoint tails | Primitive content is exact for each row, without a bound on populations or their common endpoint. |

The next useful construction must control the residual in (Q2) at
contacts actually acquired from one source, or bound a useful lift in
the state module with (Q8)'s full price. Source-independent filter
coercivity and free denominator amplification have failed at their
precise scopes. The broader arithmetic families remain live. The full
conjecture consumer still requires admissible generation, nonzero
primitive evaluation at the unchanged integer and universal occurrence.

Run `evidence/main.py --part quotient_metric` from this owner's evidence
entry point as documented in [its evidence index](evidence/_index.md).
All predicates use exact integers or rationals and remain active under
Python optimization; displayed decimals are only presentation.
