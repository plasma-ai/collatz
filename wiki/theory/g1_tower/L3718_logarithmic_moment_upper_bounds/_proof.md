---
name: theory/g1_tower/L3718_logarithmic_moment_upper_bounds/_proof
desc: Hermite logarithmic majorants, two-node Gaussian evaluation, and constructive approximation of the parameter-Hardy energy infimum.
tags: []
sources: []
created: 2026-10-27T13:06:00Z
updated: 2026-10-27T13:25:50Z
---

# theory/g1_tower/L3718_logarithmic_moment_upper_bounds/_proof

This proof is author-recorded. All Haar measures have total mass one.
Put \(g=qG\), \(w=|q|^2+|g|^2\), and
\(M(G)=\int\log(1+|G|^2)\). A nonzero Laurent polynomial has finite
logarithmic mean, so

$$
\int\log w=M(G)+\int\log|q|^2\geq M(G).           \tag{1}
$$

Equality holds for the odd, switching and periodic seeds, since each is
a product of factors \(1-s^p\chi(r)\) with \(p>0\). It need not hold
for an arbitrary polynomial with constant monomial one: Jensen gives an
inequality, not equality. Every moment below is the complete moment

$$
\mu_j=\int w^j
=\sum_{i=0}^j\binom ji\|q^{j-i}g^i\|_2^2.         \tag{2}
$$

## Hermite majorants

Take distinct positive nodes \(z_1,\ldots,z_k\), and let \(A\) be
the polynomial of degree at most \(2k-1\) matching \(\log z\) and
\(1/z\) at all nodes. For \(x>0\) unequal to them, the repeated-node
interpolation remainder is

$$
\log x-A(x)=\frac{(\log)^{(2k)}(\xi)}{(2k)!}
\prod_{j=1}^k(x-z_j)^2\leq0,                       \tag{3}
$$

for some positive \(\xi\) in the interval containing the nodes and
\(x\). This remainder follows by subtracting the multiple of the displayed
product that vanishes also at \(x\), and applying Rolle's theorem
\(2k\) times, counting the double node zeros. The derivative
\((\log)^{(2k)}(\xi)=-(2k-1)!/\xi^{2k}\) is negative. At a node
there is equality. Boundary zeros of \(w\) cause no issue: they have
measure zero and the integrable logarithm can be obtained by a lower cutoff.
Equations (1)--(3) prove \(M(G)\leq\int A(w)\).

For a rational implementation define the Lagrange polynomials \(l_j\),
and the two Hermite basis polynomials

$$
H_j(x)=(1-2l_j'(z_j)(x-z_j))l_j(x)^2,\qquad
K_j(x)=(x-z_j)l_j(x)^2.
$$

Then \(A=\sum_j[(\log z_j)H_j+K_j/z_j]\). At distinct positive
rational nodes the coefficients of both bases are rational. The moments
(2) compute \(\int H_j(w)\) and \(\int K_j(w)\) exactly. Multiply
an upper logarithm bound by a nonnegative coefficient and a lower bound
by a negative coefficient. This gives a rigorous upper enclosure even
when the nodes are only rational approximations to Gaussian nodes.

For completeness, scale a positive rational \(x\) by powers of two into
\([1,2]\). With \(z=(x-1)/(x+1)\),

$$
2\sum_{j=0}^{m-1}\frac{z^{2j+1}}{2j+1}
\leq\log x\leq
2\sum_{j=0}^{m-1}\frac{z^{2j+1}}{2j+1}
+\frac{2z^{2m+1}}{(2m+1)(1-z^2)}.                  \tag{4}
$$

Apply the same bounds to \(\log2\) and restore the integer scale with
the appropriate interval signs. Thus an upper bound on \(M\) can be
converted to a rational upper bound \(R\) on \(e^M\) by checking that
a lower bound for \(\log R\) exceeds the proved mass upper bound.

## The two-node formula

Write \(e=\mu_1\), \(v=\mu_2-e^2>0\), and set

$$
A_1=\frac{\mu_3-e\mu_2}{v},\qquad
B_1=\frac{e\mu_3-\mu_2^2}{v}.
$$

The polynomial \(p(x)=x^2-A_1x+B_1\) is orthogonal to \(1,x\)
under the distribution of \(w\), by direct substitution. Its roots
\(\lambda_-<\lambda_+\) are positive and bracket \(e\).
One way to see positivity and reality is to represent multiplication by
\(w\), compressed to the span of \(1,(w-e)/\sqrt v\), by the matrix

$$
\begin{pmatrix}
e&\sqrt v\\
\sqrt v&(\mu_3-2e\mu_2+e^3)/v
\end{pmatrix}.
$$

It is positive definite, since \(w>0\) almost everywhere; its off-diagonal
entry is nonzero. Its characteristic polynomial is \(p\), and the
Rayleigh quotient of the first basis vector is strictly between its two
eigenvalues. Put

$$
\omega_+=\frac{e-\lambda_-}{\lambda_+-\lambda_-},\qquad
\omega_-=1-\omega_+.
$$

These positive weights integrate constants and linear functions correctly.
They integrate every polynomial of degree at most three correctly: divide
such a polynomial by \(p\), and use its orthogonality to linear
polynomials. Applying this quadrature to the cubic Hermite majorant gives

$$
M(G)\leq U_2=\omega_-\log\lambda_-+
\omega_+\log\lambda_+.                             \tag{5}
$$

If \(v=0\), the weight is constant almost everywhere and the bound is
simply \(M(G)\leq\log e\). Rational nodes near higher Gaussian nodes
are useful for (3), but no numerical root-finding assertion is needed for
the validity of the majorant. The evidence locates the desired nodes with
exact Sturm intervals and checks the Hermite basis identities directly.

## Finite multipliers approaching the optimal parameter energy

Let \(W=1+|G|^2\geq1\). In the ordered cone of
[[theory/g1_tower/L3717_ordered_character_corrections/_index|L3717's normalization lemma]],
consider finite multipliers with constant monomial one and all other
support in the cone. Their full energy is at least \(\exp M(G)\), by
Jensen and the nonnegative global logarithmic mean of the multiplier.
This lower bound is their infimum.

To construct approximants, choose \(C\geq\sup W\), with \(C>1\),
and truncate

$$
\log W=\log C-\sum_{j\geq1}(1-W/C)^j/j.
$$

The remainder after degree \(m\) is bounded uniformly by
\(C(1-1/C)^{m+1}/(m+1)\). Let \(L\) be this real Laurent
polynomial, with error at most \(\epsilon\), and split its full support
as \(L=L_0+L_++\overline{L_+}\) using the cone. Then
\(h=\exp(-L_+)\) satisfies

$$
e^{L_0-\epsilon}\leq |h|^2W\leq e^{L_0+\epsilon},
\qquad |L_0-M(G)|\leq\epsilon.
$$

Truncate the exponential at degree \(d\). The resulting finite
polynomial still has constant monomial one and remaining support in the
cone; its uniform error is at most
\(\exp(\|L_+\|_1)\|L_+\|_1^{d+1}/(d+1)!\).
The complete energy error tends to zero by the triangle inequality in
\(L^2(W)\). For a length-\(N\) graph, \(\|G\|_\infty\leq N\)
and \(C=1+N^2\) is explicit. First take \(m\), then \(d\), large
enough. This proves the infimum \(\exp M(G)\) with finite normalized
multipliers.

This is a parameter-Hardy optimum, not the bidisk-origin optimum or the
optimum subject to the stronger restriction \(h_0(U)=1\). The degrees
can grow with the prefix, and the argument gives no cofinal bound for
\(M(G_N)\) along an ordinary H1 orbit.
