---
name: theory/g0_cycles/L2951_canonical_cut_fixed_divisors/_proof
desc: Newton fixed divisors at every canonical cut are compatible on one closed ordinary source.
tags: []
sources: []
created: 2026-10-27T13:24:38Z
updated: 2026-10-27T13:24:38Z
---

# theory/g0_cycles/L2951_canonical_cut_fixed_divisors/_proof


Let \(\Theta\) be the determinant of an \(n\)-row matrix whose \(j\)-th
column is one integer monomial in shifted labels, homogeneous of degree
\(d_j\). Set \(d=\sum_jd_j\). All shifts are cyclic phases of the same
closed orbit; repeated uses of a phase must use the same coordinate.
Use \(c\) for the forcing in \(3x+c=2^a x'\), and \(k\) for a cut.

At cut \(k\), represent phase \(j\) by the unique occurrence
\(r=(j-k)\bmod K\) in \(0\le r<K\). Iterating the row gives

\[
y_j(X)=\frac{3^rX+cC_{k,r}}{2^{E_{k,r}}},\quad
C_{k,0}=E_{k,0}=0,\quad
C_{k,r+1}=3C_{k,r}+2^{E_{k,r}}.
\]

Here \(E_{k,r+1}=E_{k,r}+a_{k+r}\). Replacing every entry by these
coordinates gives a polynomial determinant \(\Theta_k(X)\) of degree at
most \(d\). Multiplying each row by its largest dyadic entry denominator
produces \(P_k=2^{b_k}\Theta_k\in\mathbb Z[X]\). Define

\[
G_k=\operatorname{core}_6\gcd(P_k(0),P_k(1),\ldots,P_k(d)),
\qquad \Gamma=\mathop{\rm lcm}_kG_k.
\]

For a polynomial of degree at most \(d\), its integer values at
\(0,\ldots,d\) generate the same ideal as all its integer values. Indeed,
Newton interpolation writes it as
\(\sum_{j=0}^d\Delta^jP(0)\binom Xj\); the finite differences are integer
linear combinations of those initial values, and \(\binom Xj\) is integral
for every integer \(X\), including negative integers. Thus \(G_k\) divides
\(P_k(X)\) for every integer seed. Evaluating at the actual ordinary
\(x_k\) shows \(\Theta/G_k\in\mathbb Z[1/2]\). All cuts give the same
closed-source value, so prime-by-prime divisibility yields

\[
\Theta/\Gamma\in\mathbb Z[1/2].
\]

A nonzero actual minor makes every cut polynomial nonzero, so no zero fixed
divisor is used. Extra powers of two in the row clearing do not change \(G_k\).

## Closure and the change of cut

Substitute \(X'=(3X+c)/2^{a_k}\) into the cut \(k+1\) coordinates.
All phase coordinates except phase \(k\) agree with those at cut \(k\).
The remaining coordinate changes from \(X\) to its full return

\[
T_k(X)=X+\frac{cC_{k,K}-(2^A-3^K)X}{2^A}.
\]

The difference of the determinant polynomials is therefore divisible in
\(\mathbb Z[1/2][X]\) by \(T_k(X)-X\). If phase \(k\) is unused, the
polynomials agree after substitution. For every prime \(p>3\), this affine
substitution is a bijection modulo \(p^e\); hence the two fixed divisors have
the same \(p\)-valuation. It follows that \(G_k=G_{k+1}\) at unused phases.
Cut zero and the cuts immediately after used phases consequently cover all
possible divisors. This reduction is specific to multiplier three; the
multiplier-five controls enumerate every cut, including the prime five.

## Charges and limits

If every used label has absolute value at most \(H\ge1\), expansion into
\(n!\) signed products gives

\[
|\Theta/\Gamma|\le n!H^d/\Gamma.
\]

Writing \(U=3^K+|c|K\max(3^K,2^A)\), the sum of absolute values of
the coefficients of each affine numerator is at most \(U\). After total
row clearing \(2^{b_k}\), the coefficient sum of \(P_k\) is bounded by
\(n!2^{b_k}U^d\). This coarse bound charges all path lengths, coefficient
heights and denominators; it provides no favorable lower bound on \(\Gamma\).

For an integer polynomial with content \(t\) and fixed divisor \(\delta\),
\(t\mid\delta\mid d!t\). The first inclusion is immediate. For the second,
integer interpolation at \(0,\ldots,d\) shows that every coefficient of
\(d!P\) is divisible by \(\delta\). Thus beyond coefficient content, fixed
divisors gain at most \(\operatorname{core}_6(d!)\). In degree at most two
they give exactly the prime-to-six content. This is not a uniform estimate
for the content of a polynomial varying with the word.

If \(x_i=n_i/q\) is a rational unit-offset cycle with reduced common
\(q\) prime to six, replacing labels by \(qx_i\) multiplies the minor
by \(q^d\), column by column. Its recurrence has forcing \(q\), so the
normalization must be recomputed as \(\Gamma_q\). Multiplicativity of
\(N(z)=|z|_\infty|z|_2|z|_3\) gives

\[
N(\Theta_{\rm clear}/\Gamma_q)
=q^d\frac{\Gamma_1}{\Gamma_q}N(\Theta/\Gamma_1).
\]

For the word \((1,1,3)\) and triangle \((1,x_i,x_{i+1})\), cut zero gives
\(-19(X+c)^2/16\). Its divisor is 19; the other two divisors are one.
At \(c=1,X=19/5\), the raw norm is \(19/25\) and normalized norm \(1/25\).
At \(c=5,X=19\), the normalized value is \(-36\) and has norm one.
The four words \((1,1,3+2\cdot3^{N-1})\), \(1\le N\le4\), also have
\(\Gamma_1=\Gamma_q=19\); the full clearing charge remains necessary.

**Verification scope.** Exact finite-difference and coefficient calculations
are checked independently on sampled polynomials; cut reduction is compared
with every cut, and evaluation at every sampled cyclic seed is checked.
Ordinary native controls preserve their actual multipliers and forcing signs.
The construction is valid, but no uniform nonzero selection with a strict
norm bound is supplied.
