---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/signed_blocks
desc: |
  Exact elimination inside an integer inverse block preserves a
  multiple-of-three transfer lattice. Uniform coordinate contraction
  fails there, while cancellation on the particular produced vector
  survives and is a different norm question.
tags: []
sources: []
created: 2026-10-21T09:15:18Z
updated: 2026-10-21T09:15:18Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/signed_blocks

***

This author-recorded argument by Plasma AI tests a signed-block
supplier for the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/_index|natural H1 norm gap]].
It permits exact signed cancellation inside every finite block before
taking a norm. The failure below concerns a uniform operator bound in
the restored integer coordinates. It does not prohibit cancellation
for the particular vector produced by one natural orbit.

## Restore the integer coordinates first

Use the strictly increasing depths \(d_i\) and literal restarted
zero coefficients \(c_i(k)\) of the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/depth_panels|depth-panel construction]].
Its residual matrix and inverse coefficients are

\[
R_{ij}=\sum_{k=d_i}^{d_j}
 c_i(k)2^{k-d_i}3^{d_j-k}\quad(j\geq i),\qquad R_{ii}=1,
\]
\[
C_0=1,\qquad C_j=3^{d_j-d_0}-\sum_{i<j}C_iR_{ij}.
\]

Subtracting consecutive columns of the equation \(CR=(3^{d_j-d_0})_j\)
gives

\[
B_0=1,\qquad B_j=-\sum_{i<j}B_iK_{ij},\qquad B_i=C_i/2^i,
\tag{1}
\]
\[
K_{ij}=
\sum_{d_{j-1}<k\leq d_j}
c_i(k)2^{k-d_i+i-j}3^{d_j-k}\quad(i<j).
\tag{2}
\]

Strict increase of the integer depths gives
\(k-d_i+i-j\geq0\). Every zero in (2) is after the first zero
of row \(i\), so its literal coefficient is divisible by three.
Consequently \(K_{ij}\in3\mathbb Z_{\geq0}\). Induction in (1)
also proves \(B_i\in\mathbb Z\). These conclusions use the exact
unit first coefficient, not just a limiting evaluation.

A real normalization of \(C_i\) by \(3^{d_i-d_0}\) would give
a different norm. All subsequent calculations use \(B_i\), with
no omitted diagonal weights.

## Signed finite-block elimination

Let \(A=I+K\), so that \(BA=e_0^{\mathsf T}\). Partition the
indices into consecutive, finite, nonempty blocks. For a new block
\(I=\{p,\ldots,q\}\), \(p>0\), let \(P=\{0,\ldots,p-1\}\)
denote the preceding indices. Solving its columns exactly gives

\[
B_I=-B_P L_I,\qquad
L_I=K_{P,I}(I+K_{I,I})^{-1}.
\tag{3}
\]

Since \(K_{I,I}\) is strictly upper triangular, its inverse is the
finite signed sum

\[
(I+K_{I,I})^{-1}
 =I-K_{I,I}+K_{I,I}^2-\cdots.
\tag{4}
\]

It is an integer unimodular matrix congruent to \(I\) modulo three.
Thus, even after all the cancellations in (4),

\[
L_I\in3\mathbb Z^{\,|P|\times|I|}.
\tag{5}
\]

For each ordinary induced coordinate norm \(\ell^p\), \(1\leq
p\leq\infty\), a nonzero matrix in (5) has operator norm at least
three: apply it to the coordinate unit vector meeting a nonzero
entry. Therefore a bound \(\|L_I\|<1\) forces \(L_I=0\).
The same statement holds after integer unimodular changes of bases
on the two coordinate lattices. An invertible such change cannot
turn a nonzero matrix into zero and preserves divisibility by three.

This also decides the proposed eventual uniform-contraction supplier
on an infinite natural depth chain. If every sufficiently late block
had \(\|L_I\|<1\), all those blocks would have \(B_I=0\).
That is impossible. Indeed the panel identities give

\[
\sum_{i\geq0}2^i B_i u_i=-3^{-d_0}\quad\text{in }\mathbb Z_2.
\tag{6}
\]

If \(B\) had finite support, the left side would be an ordinary
integer, while the right side is not, for \(d_0\geq1\).
The panel construction supplies (6) for an infinite collection of
natural states at increasing depths; a natural H1 orbit supplies
such a collection. No rate or pd/order alignment enters this
obstruction.

If a different representation divides a transfer row by a common
factor, that changes (3) unless it also rescales its input or output
lattice. Restoring that factor restores (5). A rationally rescaled
norm is a different candidate and must pay its integer weight before
claiming bounded \(B_i\).

## Why this does not kill particular signed cancellation

Consider a literal tail whose first four bits are zeros. Then
\(c(k)=3^k\) for \(0\leq k<4\). In the consecutive-depth,
same-odd-run construction on the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_blocks|pd-block page]],
\(K_{ij}=3^{j-i}\) for \(i<j<4\). Use the first and second pairs
of indices as blocks. Equation (3) reads

\[
L_{\{2,3\}}=
\begin{pmatrix}9&27\\3&9\end{pmatrix}
\begin{pmatrix}1&-3\\0&1\end{pmatrix}
=\begin{pmatrix}9&0\\3&0\end{pmatrix}.
\]

Its operator norm is large, but its actual prefix is
\(B_{\{0,1\}}=(1,-3)\), so \(B_{\{0,1\}}L_{\{2,3\}}=0\).
The tail is literal, and the pd-block page constructs positive natural
orbits with this pattern and whole-future pd status for the selected
rows. This example separates the operator bound from the produced
solution without changing the zero carrier.

**Post-mortem.** Exact internal cancellation does not make a nonzero
transfer small on the whole integer coordinate space. The proposed
uniform contraction cannot be the missing supplier, even with
arbitrary finite block sizes and integer unimodular bases. This
does not show that the produced vectors cannot cancel, as the
displayed example demonstrates. The changed attempt must bound
that produced vector together with its actual odd cores, or estimate
the signed determinant directly. Bounding a new matrix on all
integer inputs would repeat the same failure.

The consecutive pd-block construction carries that changed attempt
farther: it computes the produced vector by a reciprocal series,
then tests its core pairing, with all factors retained.
