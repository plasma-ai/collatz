---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/selected_tensor_minors
title: "Selected tensor minors do not supply conductor divisibility"
desc: |
  Transpose and tensor operations on integral cut projectors give genuine
  nonlinear minors. Their exact Vandermonde factors need not contain the
  original gcd, even at an attained integral control. Numerator scaling
  inserts a conductor power with the same unavoidable height charge.
tags: []
sources: []
created: 2026-10-21T02:53:09Z
updated: 2026-10-21T02:53:09Z
---

# Selected tensor minors do not supply conductor divisibility

***

This author-recorded test by Plasma AI attempts a nonlinear supplier for
the [whole-conductor certificate](./_index.md), beyond the ordinary
triangular products in [integral splitting](integral_splitting.md).
It uses actual integral orbit coordinates before making a height
estimate. The selected family fails at the original-gcd transfer.
Its failure does not exclude other polynomials or minors.

## The selected expression and its complete determinant

For distinct integral orbit states \(x_i\), let

\[
 P_i=\begin{pmatrix}0&x_i\\0&1\end{pmatrix},\qquad
 H_m(i,j)=\operatorname{tr}(P_iP_j^{\mathsf T})^m
                         =(1+x_ix_j)^m,\quad m\ge1.           \tag{1}
\]

This is integral at exact denominator one. Transposition and the tensor
power leave the affine-linear matrix algebra: the entry has degree
\(2m\) in the states. The full kernel has rank at most \(m+1\).

Choose row states \(x_0,\ldots,x_m\) and column states
\(y_0,\ldots,y_m\), each list distinct. These may be different
subsets of the same orbit. With

\[
 C_m=\prod_{r=0}^m\binom mr,\qquad
 V(x)=\prod_{0\le i<j\le m}(x_j-x_i),
\]

the complete selected determinant is

\[
             \det[(1+x_i y_j)^m]_{i,j=0}^{m}
                         =C_m V(x)V(y).                       \tag{2}
\]

Indeed expand \((1+xy)^m=\sum_{r=0}^m\binom mr x^ry^r\).
The selected matrix is the product of two square Vandermonde matrices
and the diagonal matrix of binomial coefficients. This proves (2),
including its sign and nonvanishing. For a principal minor it is
\(C_mV(x)^2>0\), of total degree \(m(m+1)\).

The intended certificate needs a nonzero integer divisible by a large
power of the **original** \(g\), at height smaller than the forced
divisibility. Integrality and nonvanishing in (2) do not supply that
divisibility. For example, if a prime \(p\mid g\) exceeds \(m\)
and the diameters of both selected integer sets, then (2) is a unit
modulo \(p\). No binomial coefficient has a prime factor above \(m\),
and every nonzero difference has absolute value below \(p\).
This is a conditional obstruction to this minor, not a claim that
every conductor has such a prime.

## The attained original-gcd test

The minus-forcing word \((1,1,1,2,1,1,4)\) has

\[
 (K,A)=(7,11),\quad \Delta=-139,\quad \rho=2363,
 \quad g=139,\quad q=1,
\]

and its positive integer orbit is

\[
                     17,25,37,55,41,61,91.                    \tag{3}
\]

Every edge satisfies \(3x_i-1=2^{e_i}x_{i+1}\), including closure.
All states are distinct and their diameter is 74. Taking the first
\(m+1\) states, \(1\le m\le6\), therefore gives a nonzero
determinant coprime to the original \(139\). At \(m=1\) it is
\(64\); at \(m=2\) it is \(7372800\).

The claimed transfer from an integral projector to a conductor-divisible
minor is sign-blind, and (3) disproves it. The positive plus integral
complement remains unknown. A new positive-specific argument for some
different minor would be an additional hypothesis or proof, not a
consequence of (1).

## Numerator scaling charges back every inserted power

Keep the literal original data at every rotation. Put
\(D=|\Delta|\), \(q=D/g\), and \(a_i=q x_i\in\mathbb Z\),
where the \(x_i\) are the rational orbit states for the chosen sign.
The signed full numerator is \(R_i=Dx_i=g a_i\), an integer even
when \(q>1\). Applying (2) to these numerator states gives

\[
 \det[(1+R_iR_j)^m]_{i,j=0}^{m}
       =g^{m(m+1)}C_mV(a)^2
       =D^{m(m+1)}C_mV(x)^2.                                 \tag{4}
\]

Thus this repair does give whole-gcd divisibility, with exponent
\(m(m+1)\). It does so on rational words as well. On \(q=1\),
the entire extra factor is already visible in the height:

\[
 \log\left|\det[(1+R_iR_j)^m]\right|
        =m(m+1)\log g+\log C_m+2\log|V(x)|.                   \tag{5}
\]

For distinct odd integral states, sorting them gives

\[
 |V(x)|\ge 2^{m(m+1)/2}\prod_{j=1}^m j!.
                                                               \tag{6}
\]

Each sorted difference is at least twice its index gap; multiplying
these inequalities proves (6). In particular, the last two terms of
(5) are nonnegative, and their sum is strictly positive for \(m\ge1\).
Dividing out the displayed conductor power returns (2), whose required
congruence has already failed. No saving follows from the factorization.

For rational input, the denominator of the unscaled determinant divides
\(q^{m(m+1)}\), with cancellation possible. It is not asserted to
equal that power. A full numerator and the original gcd are never
interchanged in (4).

## Costs and disposition

The selected matrix has \(m+1\) rows and columns; it uses that many
distinct states, so \(m<K\) on a primitive orbit. Its degree is
\(2m\) per entry and \(m(m+1)\) in its determinant. If all chosen
states have absolute value at most \(M\), (2) gives the explicit bound

\[
 |\det H_m|\le C_m(2M)^{m(m+1)},\qquad
                         C_m\le2^{m(m+1)}.                   \tag{7}
\]

There is no uniform new bound on \(M\), on the number of runs, or on
the original rank \(K\). Enlarging \(m\) changes these displayed
costs and does not repair the missing congruence. A repeated trivial
word has equal state coordinates, so the minors of size at least two
vanish; this is not a nonzero binomial alternative. The gcd-one rational
control imposes no conductor condition. The \((6,10)\) rational
control retains \(g=5,q=59\); its full carrier norm is still \(-295\).
The [evidence](evidence/_index.md) checks these controls at their actual
signs and denominators.

For smaller principal minors of a larger tensor degree, Cauchy--Binet
expresses the determinant as a sum of positive binomial weights times
squares of generalized Vandermonde determinants. This identity alone
also supplies no original-gcd divisibility; it is not a proof that
every such smaller minor fails or that no signed construction can work.

The first-principles failure is a separation of two arithmetic facts.
Denominator one makes values at the integer orbit integral; it does not
make those values vanish modulo the cycle conductor. The numerator
repair supplies vanishing only by inserting its full height cost.
The next live auxiliary-polynomial question needs a different source of
whole-gcd multiplicity, coupled to exact unit forcing, together with
nonvanishing and a proved height saving. No such supplier follows from
this tensor kernel, its rank, or its positive Gram structure.
