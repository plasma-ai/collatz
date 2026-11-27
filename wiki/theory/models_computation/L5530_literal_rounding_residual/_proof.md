---
name: theory/models_computation/L5530_literal_rounding_residual/_proof
desc: "Full-conductor rounding, backward recurrence compilation, the height bound, and equivalence of collision with an integer cycle."
tags: []
sources: []
created: 2026-10-26T21:06:12Z
updated: 2026-10-26T21:06:12Z
---

# theory/models_computation/L5530_literal_rounding_residual/_proof

Fix the cyclic word in the statement. Indices are cyclic, including when
a segment wraps more than once. Write \(A=\sum_i e_i\). Its unique
rational solution has

\[
D=2^A-3^K>0,\qquad
x_i=\rho_i/D,\qquad
\rho_i=\sum_{j=0}^{K-1}3^{K-1-j}2^{e_i+\cdots+e_{i+j-1}}.
\]

The empty exponent sum is zero. Thus \(D\) and every \(\rho_i\)
are odd, \(3\nmid D\), and every rotation is positive. No fraction is
reduced. The exact recurrence is

\[
2^{e_i}x_{i+1}=3x_i+1. \tag{1}
\]

A maximal block starts immediately after an exponent greater than one
and has word \(1^{k-1},\ell+1\), with \(k,\ell\ge1\).
There is at least one such exponent since \(D>0\). Define
\(q_s=(x_s+1)/2^k\). The last rotation of the block has
\(v_2(x_{s+k-1}+1)=1\): its outgoing exponent is at least two,
so (1) gives \(x_{s+k-1}\equiv1\pmod4\). Across each preceding
exponent-one edge,
\(x_{i+1}+1=3(x_i+1)/2\). Consequently
\(v_2(x_s+1)=k\), and \(q_s\) has an odd full numerator over
\(D\). Congruences for rational numbers here are in the localization
whose denominators are coprime to the modulus.

## Small scalar residual

For a coordinate \(a>0\), choose the least \(t\ge0\) with
\(M=3^t>a/2\). Compute
\(a\bmod M\) from its full numerator and \(D^{-1}\bmod M\).
There is exactly one odd representative \(r\) in \([1,2M)\): take
the residue in \([0,M)\), and add \(M\) if it is even. This
includes \(M=1\), for which \(r=1\).

Both \(a\) and \(r\) lie strictly between zero and \(2M\).
Therefore

\[
z=(a-r)/M,\qquad |z|<2. \tag{2}
\]

Its full numerator is an even integer, because the numerator of
\(a-r\) is even and divisible by the odd integer \(M\).
It is nonzero precisely when \(a\ne r\). An odd integral \(a\)
itself lies in the representative interval, so then \(a=r\).

## Compiling division to literal coefficients

First take \(a=x_j\). For the preceding \(t\) letters set

\[
E_h=\sum_{v=0}^{h-1}e_{j-t+v},\quad E=E_t,\qquad
S=\sum_{h=0}^{t-1}3^{t-1-h}2^{E_h}.
\]

Composition of (1) gives

\[
M x_{j-t}=2^E x_j-S. \tag{3}
\]

For \(t>0\), take the unique integer \(u\) with
\(-M/2<u<M/2\) and \(u2^E\equiv1\pmod M\), and define

\[
v=\frac{1-u2^E}{M},\qquad C=\frac{uS-r}{M}.
\]

The first is an integer by definition. Equation (3) gives
\(x_j\equiv uS\pmod M\), hence the second is also an integer.
Direct substitution, without clearing away the desired division, yields

\[
z=u x_{j-t}+v x_j+C. \tag{4}
\]

For \(t=0\) set \(u=0,v=1,C=-r\); (4) still holds.

For \(a=q_s\), the same backward segment ends at \(x_s\), so

\[
M x_{s-t}=2^{E+k}q_s-B,\qquad B=S+2^E. \tag{5}
\]

Use the centered inverse of \(2^{E+k}\), and set
\(v=(1-u2^{E+k})/M\), \(C=(uB-r)/M\). This gives
\(z=u x_{s-t}+v q_s+C\), with the same convention at \(t=0\).

Finally replace \(C\) by the literal unit relation

\[
C=C(2^{e_h}x_{h+1}-3x_h).
\]

The resulting vector has integer coefficients, at most four coordinates,
and coefficient mass at most

\[
|u|+|v|+(3+2^{e_h})|C|. \tag{6}
\]

Coincident indices are merged; they can only lower these bounds. Since
all full coordinate numerators are odd and \(Dz\) is even, the
coefficient sum is even. Thus a nonzero (4) or (5) meets the literal
small-real-residual premise of
[[theory/models_computation/L5460_unit_shift_odd_residual/_index|L5460's unit conversion]].
For example, \(1-\operatorname{sign}(z)z\) has odd coefficient
sum and magnitude less than one. It cannot vanish: its full numerator
is odd. The conversion adds at most the mass of the chosen unit edge.

## Height-dependent coefficient bound

Assume every rotation exceeds one. Some exponent must equal one:
otherwise every edge would strictly decrease its input, since
\((3x+1)/4<x\) for \(x>1\). Such an edge supplies a unit of
mass five. Its output exceeds two, so the maximum rotation \(X=x_j\)
is greater than two, and its chosen \(t\) is positive.

For the preceding \(t\)-step segment, even with cyclic repetitions,

\[
2^E=\frac{x_{j-t}}{X}
\prod_{h=0}^{t-1}\left(3+\frac1{x_{j-t+h}}\right)\le4^t.
\]

Hence \(E\le2t\). Every exponent is at least one, so
\(E_h\le E-(t-h)\). Summing a geometric progression gives

\[
S\le 2^{E-t}(3^t-2^t)\le6^t-4^t.
\]

Also \(|u|\le M/2\),
\(|v|\le2^{E-1}+1\), and \(|C|\le S/2+2\), since
\(0<r<2M\). Substitution into (6) gives

\[
\|z\|_{\mathrm{coeff},1}
\le\frac{3^t+4^t+5(6^t-4^t)}2+11
\le3\,6^t+11. \tag{7}
\]

Here the left side denotes the mass of the constructed vector, not a
norm on rational values. Minimality of \(t\) gives
\(3^t\le3X/2\), proving the displayed height bound in the
statement. The odd vector adds at most five. This is a bound in actual
height, not a fixed mass or a polynomial bound in word length.

## Collision is exactly the integer-cycle case

If one rotation is integral, its successor from (1) has denominator a
power of two. It also has the full odd denominator \(D\), so it is
integral. Its full numerator is odd, so the integer is odd. Continue
around the word. Thus one integral rotation implies all are integral,
and their exact prescribed exponents follow from their odd successors.

An integral block quotient gives an integral block start by
\(x_s=2^kq_s-1\). Conversely, an integral block start makes its
quotient dyadic as well as having odd denominator, so the quotient is
an odd integer. Therefore any coordinate is integral if and only if
every rotation is integral. Combined with the representative interval,
this proves

\[
z=0\quad\Longleftrightarrow\quad a=r
\quad\Longleftrightarrow\quad
\text{the word is a positive integer cycle}.
\]

The construction succeeds for every nonintegral positive word and returns
zero for every integral word. Applied to all positive primitive words
other than \((2)\), a uniform noncollision assertion is consequently
equivalent to the cycle-exclusion target. The cost theorem does not prove
that assertion.

## Native controls

For \(2^{e_i}x_{i+1}=p x_i+c\), with
\(p\in\{3,5\}\), \(c\in\{-1,1\}\), use the positive
absolute full conductor and \(M=p^t\). The rotation transfer is
\(M x_{j-t}=2^E x_j-cS_p\), where \(S_p\) replaces the powers
of three in \(S\) by powers of \(p\). The literal unit is
\(1=c(2^{e_h}x_{h+1}-p x_h)\).

The native block coordinate is
\(q_s=((p-2)x_s+c)/2^k\), and

\[
(p-2)M x_{s-t}
=2^{E+k}q_s-c\{2^E+(p-2)S_p\}.
\]

The same inverse compiles the residual, with predecessor coefficient
\((p-2)u\). On the required cycles of \(3x-1\) through 5 and
17 and of \(5x+1\) through 13 and 17, every rotation and native
block quotient is an odd integer. Every rounding residual is therefore
zero. More generally every nonzero even-sum integer combination of their
coordinates has magnitude at least two. The constructor supplies no
extra hypothesis that distinguishes these integer controls from a
hypothetical nonterminal positive \(3x+1\) cycle; that missing
hypothesis must establish noncollision.
