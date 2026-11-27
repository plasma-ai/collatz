---
name: theory/g1_tower/L12285_native_contact_cofinal_image_rank/_proof
title: A common contact annihilator would make a constant quadratic vanish
desc: Scalar Hankel normality, a three-power polynomial identity, and fixed-order division by z-q prove the full native image-rank statement without a height estimate.
tags: []
sources: []
created: 2026-10-29T10:03:00Z
updated: 2026-10-29T10:03:00Z
---

# A common contact annihilator would make a constant quadratic vanish

This proves [[theory/g1_tower/L12285_native_contact_cofinal_image_rank/_index|the cofinal native image-rank statement]].
All vector spaces in the argument are over Q.

## A finite normal-order statement

Write F=sum c_l z^l, put s=ord_z(F-c_0), and suppose k>=2s and

$$
 H_k=(c_{i+j+1})_{0\leq i,j<k}
$$

is nonsingular. In the 2k-dimensional space A=Q[z]/(z^(2k)), the
classes of z^a and z^a F, 0<=a<k, form a basis. Indeed, the first
k columns are the low monomials, and the remaining high coefficient
block, after reversing its columns, is H_k.

Suppose the classes

$$
 z^a\quad(0\leq a<k),\qquad
 z^a F^j\quad(1\leq j\leq3,\ 0\leq a\leq k-2)
 \tag{1}
$$

do not span A. They already include all but one member of the basis
above. Thus a nonzero linear functional L annihilating (1) exists,
and L(z^(k-1) F) is nonzero.

Set lambda_l=L(z^l). Then lambda_l=0 for l<k. Define

$$
 Q(z)=\sum_{i=0}^{k-1}\lambda_{2k-1-i}z^i.
$$

This is a nonzero polynomial of degree at most k-1. For j=1,2,3,
annihilation of z^a F^j says that the coefficients of QF^j at
degrees k+1,...,2k-1 vanish. Therefore, with P_j=[QF^j]_(<=k),

$$
 QF^j-P_j=O(z^{2k}),\qquad \deg P_j\leq k.
 \tag{2}
$$

Write h_j=[z^k]P_j. The basis assertion gives
h_1=L(z^(k-1)F)!=0.

Each of the following differences has order at least 2k. Its degree
is at most 2k, and its leading coefficient is displayed explicitly:

$$
 \begin{aligned}
 P_1^2-QP_2&=h_1^2z^{2k},\\
 P_1P_2-QP_3&=h_1h_2z^{2k},\\
 P_2^2-P_1P_3&=(h_2^2-h_1h_3)z^{2k}.
 \end{aligned}
 \tag{3}
$$

For the first two identities, the terms QP_j have degree at most 2k-1.
The order claims follow by substituting (2), without dividing by Q.
The polynomial identity

$$
 Q(P_2^2-P_1P_3)
 =P_1(P_1P_2-QP_3)-P_2(P_1^2-QP_2)
$$

and (3), after cancelling z^(2k), yield

$$
 h_1^2P_2-h_1h_2P_1+(h_2^2-h_1h_3)Q=0.
$$

Using (2) again gives

$$
 Q\bigl(h_1^2F^2-h_1h_2F+h_2^2-h_1h_3\bigr)=O(z^{2k}).
 \tag{4}
$$

A nonzero quadratic polynomial B(Y) with leading coefficient h_1^2
has ord_z B(F)<=2s. To see this, expand at c_0: if its constant
term is nonzero the order is zero; otherwise the order is s when
its linear term is nonzero, and 2s when the linear term is zero.
The leading coefficient excludes the zero polynomial.
Since ord_z Q<=k-1 and k>=2s, the left side of (4) has order at
most k-1+2s<2k. This contradiction proves that (1) spans A.

## The original image at the same contact order

Put n=k+1 and N=2k. Let U_n be the space of five polynomial tuples
with degree caps n-1 on Q_0 and n-2 on Q_1,...,Q_4. Let U_(n-1)
have every cap lowered by one, with the contact order still N.
Define the jet map

$$
 T(P)=\sum_{j=0}^4 Q_jF^j\pmod {z^N},
$$

and the evaluation map E(P)=(Q_0(q),...,Q_4(q)). The preceding
section shows that T(U_(n-1))=A, already using only the first
three powers of F.

Because q is nonzero, z-q is invertible in A. Polynomial division
in each component gives

$$
 \ker(E|U_n)=(z-q)U_{n-1},\qquad
 T(\ker E)=(z-q)T(U_{n-1})=A.
$$

For any v in Q^5, choose the constant tuple P with E(P)=v.
Choose R in ker E such that T(R)=-T(P). Then P+R has contact
order N and image v. This proves surjectivity at the precise native
degree caps. It does not replace N by the lower cap's normal order.

When F has integer coefficients, these are rational solutions of
integer linear equations. Clearing the denominators in five solutions
whose images form a basis makes all five tuples integral and preserves
independence. The denominators have not been bounded.

## Nonrationality supplies unbounded normal orders

For completeness, consider the nonrational Laurent series

$$
 L(t)=F(t^{-1})-c_0=\sum_{i\geq0}c_{i+1}t^{-i-1}.
$$

Its formal continued fraction does not terminate. Let p_j/q_j be its
coprime convergents and N_j=deg q_j. The polynomial-part algorithm
gives the recursions p_j=a_jp_(j-1)+p_(j-2) and
q_j=a_jq_(j-1)+q_(j-2), with deg a_j>0 after the initial step.
Their determinants are units, N_j increases without bound, and

$$
 \deg(q_{j-1}L-p_{j-1})=-N_j.                 \tag{5}
$$

For the last assertion, substitute the next complete quotient theta_j:
L=(p_(j-1) theta_j+p_(j-2))/(q_(j-1) theta_j+q_(j-2)). The error
has a nonzero constant numerator and a denominator of degree
deg q_(j-1)+deg a_j=N_j.

If H_(N_j) were singular, a nonzero polynomial R of degree less
than N_j, with S the polynomial part of RL, would satisfy
deg(RL-S)<=-N_j-1. The polynomial

$$
 q_{j-1}(RL-S)-R(q_{j-1}L-p_{j-1})
$$

has negative degree by (5), so it is zero. Coprimality implies
(R,S)=D(q_(j-1),p_(j-1)) for a nonzero polynomial D. Its error
then has degree deg D-N_j>=-N_j, a contradiction. Thus every
H_(N_j) is nonsingular. Cofinal such orders exceed 2s and the
finite statement applies.

## Scope and controls

The proof gives five independent images, not five inexpensive images.
It does not determine the integral image lattice or prevent its members
from having large coefficients. A selected price at the same cofinal
orders remains a separate obligation.

A rational cycle series has only finitely many nonsingular leading
Hankel orders and is outside the nonrational hypothesis. No integer-orbit
conclusion follows from this algebra alone. In particular, the argument
does not use a positive source sign or the multiplier-three size margin;
those belong to the separate original-source consumer.

**Verification record.** The complete argument above is author-recorded.
No independent review, Lean construction, or quantitative height warrant
is claimed.
