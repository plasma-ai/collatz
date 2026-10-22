---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/moment_compression
title: "Balanced carrier moments and their arithmetic cost"
desc: |
  A small-entry presentation of the complete carrier, an explicit real
  inverse bound, and exact symmetric-power denominator and rank formulas.
  Grouping equal coefficient exponents does not itself give the missing
  original-gcd height saving.
tags: []
sources: []
created: 2026-10-20T19:32:10Z
updated: 2026-10-20T19:32:10Z
---

# Balanced carrier moments and their arithmetic cost

***

This author-recorded calculation by Plasma AI supports the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/_index|nonlinear
ideal estimate attempt]]. It preserves the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|complete
torsion carrier]], including every component when \(\gcd(K,A)>1\).
It proves the displayed identities and bounds, not a short binomial.

## A balanced basis and the original denominator

Put \(f_q=\lfloor Aq/K\rfloor\) for \(0\le q\le K\), and set
\[
 e_q=\eta^q/2^{f_q},\qquad 0\le q<K.
\]
The carrier's basis-transversal proof shows that these are exactly its
integral basis monomials in a different order; this notation does not
localize the lattice. Multiplication by \(\eta\) satisfies
\[
 Ce_q=2^{f_{q+1}-f_q}e_{q+1},
\]
with the index \(K\) interpreted as 0. The product of the cyclic weights
is \(2^A\), and \(C^K=2^A I\). If \(K<A\le2K\), each weight is 2 or 4.
Consequently
\[
 B=3I-C,\qquad \det B=-\Delta,\qquad \|B\|_\infty\le7. \tag{1}
\]
The endpoint \(A=2K\) is useful for the trivial-cycle controls; the
nontrivial integral target has strict \(A<2K\).

The coefficient of the word element at position \(q\) is \(2^{b_q}\), where
\[
 b_q=E_{K-1-q}+f_q,\qquad
 c_q=b_q-\min b,\qquad W=\max c_q.
\]
In particular \(0\le W<2A\). Set
\[
 \beta_*=(2^{c_q})_q,\qquad \gamma_*=B^{-1}\beta_*,
 \qquad D=|\Delta|,\quad q_w=D/g.
\]
Since \(\det B\) is odd, the coefficients of \(B^{-1}\beta_*\) have odd
denominators. Multiplying them all by \(2^{\min b}\) does not change their
least common denominator. The exact carrier recovery therefore gives
\[
                       \operatorname{den}(\gamma_*)=q_w.        \tag{2}
\]
This common rescaling changes neither the original gcd nor its quotient.

There is a useful direct formula. Let \(x_j\) be the cyclic rational
affine candidate with \(x_0=\rho/\Delta\) and
\(2^{e_j}x_{j+1}=3x_j+1\). Then
\[
                (\gamma_*)_q=-2^{c_q}x_{K-1-q}.                 \tag{3}
\]
Indeed the row of \(B\gamma_*=\beta_*\), divided by \(2^{c_q}\),
is exactly that affine equation. The wrap row uses \(f_K=A\).
Every rotated numerator is odd and \(\Delta\) is odd, so
\(v_2(x_j)=0\) and \(v_2((\gamma_*)_q)=c_q\). Formula (3) is valid
for both signs of \(\Delta\); it does not turn a rational candidate
into an integer one.

## A global real bound with its costs visible

Let \(R=2^{A/K}\) and suppose \(\Delta>0\), so \(R>3\). The product
of any \(r\) consecutive cyclic weights differs from \(R^r\) by a
factor less than 2, because it is a difference of two floor values.
Thus \(\|C^r\|_\infty\le2R^r\). The exact identity
\[
 (C-3I)^{-1}
   =\frac{\sum_{r=0}^{K-1}3^{K-1-r}C^r}{\Delta}
\]
has positive entries. It proves both the negative sign of every
coordinate of \(\gamma_*\) and
\[
 \|B^{-1}\|_\infty\le\frac2{R-3},\qquad
 \|\gamma_*\|_\infty\le\frac{2^{W+1}}{R-3}.           \tag{4}
\]
For \(H=2^A/\Delta\), the inequality
\[
 H^{-1}=1-(3/R)^K\le K(1-3/R)
\]
also gives
\[
 \|\gamma_*\|_\infty\le \frac{2KH}{R}\,2^W
                      <\frac23 KH\,2^W.             \tag{5}
\]
Using the qualified L328 width input \(H<1024K^{14}\) yields
\(\|\gamma_*\|_\infty<683K^{15}2^W\).
This cost is polynomial in \(K\), but exponential in the uncontrolled
spread \(W\). It is not a conductor upper bound.

## The exact moment system

Let \(\mathcal I_m=\{\alpha\in\mathbb Z_{\ge0}^K:|\alpha|=m\}\) and
let \(v_m(y)=(y^\alpha)_{\alpha\in\mathcal I_m}\). Define \(Q_m\) by
\[
                    v_m(By)=Q_m v_m(y).
\]
Every row is an expansion of a product of \(m\) rows of \(B\), so
\[
 N_m=|\mathcal I_m|=\binom{K+m-1}{m},\qquad
 \|Q_m\|_\infty\le7^m.                              \tag{6}
\]
Let \(S_m=\{\alpha\cdot c:\alpha\in\mathcal I_m\}\), and define
\[
 (T_m)_{\alpha,s}={\bf1}_{\alpha\cdot c=s}.
\]
Its nonempty columns have disjoint supports. Hence its rank is exactly
\(R_m=|S_m|\le mW+1\), and
\[
 Q_m v_m(\gamma_*)=T_m(2^s)_{s\in S_m}.              \tag{7}
\]
The unknown vector on the left is a pure moment vector. Replacing it
by an arbitrary vector loses its multiplicative relations.

The determinant and denominator formulas are
\[
 \det Q_m=(\det B)^{\binom{K+m-1}{m-1}},\qquad
 \operatorname{den}(v_m(\gamma_*))=q_w^m.            \tag{8}
\]
For the determinant, the eigenvalues of \(C\) are the distinct roots
of \(X^K-2^A\), and hence \(B\) is diagonalizable over \(\mathbb C\).
Its degree-\(m\) eigenvalues are the corresponding degree-\(m\)
products. Each eigenvalue of \(B\) occurs with total exponent
\(mN_m/K=\binom{K+m-1}{m-1}\). This argument uses a complex matrix
diagonalization, not a field structure on \(\mathcal O\).

For the denominator, each moment denominator divides \(q_w^m\).
At every prime dividing \(q_w\), some coordinate of \(\gamma_*\)
has the full denominator valuation. Its pure \(m\)-th power occurs
among the moments and realizes \(m\) times that valuation.
This proves equality prime by prime. In particular
\[
             v_m(\gamma_*)\in\mathbb Z^{N_m}
             \quad\Longleftrightarrow\quad
             \gamma_*\in\mathbb Z^K.                \tag{9}
\]

The same point is visible at the full integer lattice. The carrier
quotient makes \(B\) integrally equivalent to
\(\operatorname{diag}(1,\ldots,1,D)\). Integer unimodular substitutions
induce integer unimodular substitutions on degree-\(m\) monomials.
For \(K\ge2\), \(Q_m\) is therefore integrally equivalent to a diagonal
matrix with entry \(D^j\), repeated
\[
                 \binom{K+m-j-2}{m-j}
\]
times, for \(0\le j\le m\). For \(K=1\) the sole entry is
\((\det B)^m\). On pure moments these divisibility requirements are
powers and products of the original one-coordinate condition. They
are not newly independent arithmetic information.

## Compression is different from small denominator

The compressed inverse \(Q_m^{-1}T_m\) has rank \(R_m\), and its
entries have denominators dividing \(D^m\). The upper bound follows
by applying degree-\(m\) substitution to \(B^{-1}\), whose denominator
divides \(D\). It is attained at the listed degrees for all three
nontrivial controls below.

| Word | \(D\) | \(g\) | \(W\) | \(\operatorname{den}(v_m(\gamma_*))\) | \(\operatorname{den}(Q_m^{-1}T_m)\) |
| --- | --- | --- | --- | --- | --- |
| \((1,1,1,2,1,4)\) | 295 | 5 | 2 | \(59^m\) | \(295^m\), \(m=2,3\) |
| \((1,2,2,2,2,2,2,2)\) | 26207 | 1 | 1 | \(26207^m\) | \(26207^m\), \(m=2\) |
| \((1,1,1,2,1,1,4)\) | 139 | 139 | 2 | 1 | \(139^m\), \(m=2,3\) |
| \((2)^5\) | 781 | 781 | 0 | 1 | 1 |

The first control retains the full determinant \(-295\) and the witness
denominator 59. The third has \(\Delta=-139\) and a positive integral
witness; its integrality does not distinguish the sign required by the
cycle target. The last has a constant moment curve and is nonprimitive.
For \((2)\) itself, \(D=g=1\).

For the entire near-trivial family \((1,2,\ldots,2)\),
\[
 \rho=2\cdot4^{K-1}-3^{K-1},\qquad
 \Delta=2\cdot4^{K-1}-3^K,\qquad g=1.
\]
The difference \(\rho-\Delta=2\cdot3^{K-1}\), and coprimality of
\(\Delta\) with 6, prove the last equality. Its small coefficient
spread cannot be relabeled as a relation modulo \(\Delta\).

**Post-mortem.** The attempted compression counts distinct right-hand
powers accurately, but it does not bound the height of an integral basis
for the inverse image, remove the \(D^m\) denominator, or construct a
binomial. Raising the degree without a new estimate repeats the original
integrality predicate. This rejects the proposed inference from
\(R_m\ll N_m\) alone; it does not rule out using the integer pure moment
point in a genuinely new height argument. The
[large-gcd family](large_gcd_families.md) further shows that even bounded
real height and subexponential denominator cannot replace exact
integrality. The [jet tests](jet_determinants.md) examine the attempted
repair by retaining both polynomial variables.
