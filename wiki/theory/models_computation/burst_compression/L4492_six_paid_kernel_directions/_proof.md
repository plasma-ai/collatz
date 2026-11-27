---
name: theory/models_computation/burst_compression/L4492_six_paid_kernel_directions/_proof
title: "Six directions from degree slack and primitive exterior coordinates"
desc: "A counting proof separates function-field directions and an explicit factor price makes their arithmetic specialization affordable."
tags: []
sources: []
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T12:00:00Z
---

# Six directions from degree slack and primitive exterior coordinates

***

Use [the statement](_index.md), with $M=18n$, $q=8/9$, $N=2n+1$,
full column support $0,\ldots,2n$, and

$$\mathcal A_{ik}(Y)=Y^{u_{i-k}},\qquad
u_h=\binom h2+C_{M+h}-C_M,\qquad 1\le i\le n.$$

The matrix entries are polynomials since $u_h\ge0$.
[[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|L4476 supplies full row rank and the kernel degree-sum bound]]

$$\overline D=\frac{(n+1)(35n^2+16n)}{48}.$$

Put $L=\lfloor3n^2/4\rfloor$, $m=N(L+1)$ and let $K_L$ be the
rational coefficient space of polynomial kernel vectors of degree at
most $L$. Write $\kappa=\dim K_L$ and $s=m-\kappa$. Expanding the
polynomial equations gives a zero-one coefficient matrix with at most
$N$ ones in each row. Keep $s$ independent original rows; they have the
same kernel. L4476 gives

$$\kappa\ge(n+1)(L+1)-\overline D,\qquad
s\le n(L+1)+\overline D.$$

## Several short function-field directions

For an integer $k\ge1$, put $t=(k-1)(L+1)$ and $c=\kappa-t$.
Suppose $c>0$ and choose an integer $B$ with $(B+1)^c>N^s$.
The coefficient cube $\{0,\ldots,B\}^m$ has $(B+1)^m$ points and
at most

$$(NB+1)^s\le N^s(B+1)^s$$

images under the retained rows. Consequently one fiber has more than
$(B+1)^t$ points. Subtract one point of that fiber from all its other
points. These differences are integral polynomial kernel vectors of
degree at most $L$ and coefficient sup norm at most $B$.

They cannot span a $\mathbb Q(Y)$-space of rank at most $k-1$.
Intersecting such a space with $\mathbb Q[Y]^N$ gives a free polynomial
submodule of that rank. A column-reduced basis has nonnegative degrees;
its predictable-degree property bounds its degree-$L$ section's rational
dimension by $(k-1)(L+1)=t$. An affine rational subspace of dimension
at most $t$ meets the cube in at most $(B+1)^t$ points: choose coordinate
projections injective on its direction space. This contradicts the
fiber size. Hence there are $k$ function-field independent differences.
This step does not assert independence after specialization.

For $k=6$ and $n\ge400$, the preceding dimension bounds imply

$$c\ge\frac{n^3-195n^2-16n-240}{48}\ge\frac{n^3}{100},\qquad
s\le\frac{71n^3+51n^2+64n}{48}<\frac32n^3.$$

For example the two final inequalities reduce to positivity of
$13n^3-4875n^2-400n-6000$ and $n^3-51n^2-64n$; both have all positive
coefficients when expanded at $n=400$. Thus $B=N^{150}$ suffices,
since $150c>s$. No bound for the largest polynomial minimal index is used.

## Primitive exterior specialization and its complete price

Let $R_1,\ldots,R_k$ be the independent relations just obtained.
Their $k$-by-$k$ minors $P_I(Y)$ have degree at most $D=kL$ and
coefficient height at most

$$H=k!(L+1)^{k-1}B^k.$$

Indeed a coefficient in a product of $k$ polynomials has at most
$(L+1)^{k-1}$ contributing tuples, and a determinant has $k!$ terms.
Let $g$ be the greatest common divisor of the nonzero $P_I$ in
$\mathbb Z[Y]$, including the common integer content. Gauss's lemma
gives integral $W_I=P_I/g$ with polynomial gcd one over $\mathbb Q[Y]$.
Put $d=\max_I\deg W_I\le D$. The integers

$$w_I=9^dW_I(8/9)$$

are not all zero, since otherwise $9Y-8$ would divide all $W_I$.

The common-factor division needs an archimedean price. For a nonzero
integer polynomial $p$, its Mahler measure $\mathcal M(p)$ satisfies

$$1\le\mathcal M(p)\le\sqrt{\deg p+1}\,H(p).$$

The lower bound and multiplicativity follow from the root product; the
upper bound follows by Jensen's inequality and Parseval on the unit
circle. For a polynomial $v$ of degree $e$, each root $a$ satisfies
$|8/9-a|\le(17/9)\max(1,|a|)$, hence

$$|v(8/9)|\le(17/9)^e\mathcal M(v).$$

For $W_I$ of degree $e$, retain the entire common denominator:

$$|w_I|\le9^{d-e}17^e\mathcal M(W_I)
\le17^D\sqrt{D+1}\,H=:W_*.$$

Here $\mathcal M(W_I)=\mathcal M(P_I)/\mathcal M(g)$ and
$\mathcal M(g)\ge1$. No invariance of coefficient height under
polynomial division has been assumed.

Choose $I$ with $w_I\ne0$. Make $k$ chart rows with $w_I$ on their
pivot diagonal and the signed replacement minors in all other columns.
They are independent integer vectors, bounded by $\max_I|w_I|$,
in $\ker\mathcal A(q)$. To check kernel membership, first make the
same chart from the polynomials $W_I$. Cramer's rule puts each row in
the function-field span of the $R_j$. Its entries are polynomial, so
its product with $\mathcal A$ is the zero polynomial identity and
remains zero after specialization and clearing $9^d$.

This does not assert that the integral polynomial image is saturated.
[[theory/models_computation/burst_compression/L4491_permanent_specialization_index/_index|The permanent prime-seven example]]
is compatible with it. The following saturation is in the ordinary
integer plane and may add vectors outside that polynomial image; its
height is bounded separately.

Let $V$ be the rational plane of the chart, and let
$\Gamma=V\cap\mathbb Z^N$. The specialized exterior vector is
decomposable, as the chart identities show. Divide its coordinates by
their integer gcd. The resulting primitive exterior vector gives,
up to sign, the maximal minors of a basis of $\Gamma$. This also
follows from Smith normal form: saturation makes the gcd of maximal
minors one, and two nonzero exterior vectors of the same plane are
proportional.

Choose a largest absolute primitive minor $\Delta$ and project onto
those coordinates. The projected lattice has determinant $\Delta$;
its Hermite normal form basis has entries bounded by $\Delta$.
Each remaining coordinate is a Cramer linear form whose coefficients
have absolute value at most one, by maximality of the chosen minor.
Lifting that basis therefore gives an integer basis of $\Gamma$ with

$$\max_j\|r_j\|_\infty\le k\Delta
\le k\max_I|w_I|\le kW_*.$$

This is joint saturation, with every prime included, rather than
individual primitive-vector division or a polynomial basis assertion.

## The six-direction budget

For $k=6$, the complete bound is

$$6W_*\le6\cdot17^{6L}\sqrt{6L+1}\,720(L+1)^5(2n+1)^{900}.$$

Use $17<18$, $18^{40}<2^{167}$, $L+1\le n^2$,
$\sqrt{6L+1}\le3n$, $2n+1\le n^2$ and $6\cdot720\cdot3<2^{14}$.
As $6L\le9n^2/2$, these give

$$6W_*<2^{14}n^{1811}2^{1503n^2/80}.$$

For $n\ge400$, $\log_2n\le n/40$. It holds at 400 because
$400<2^{10}$; the difference has positive derivative thereafter.
Alternatively $(401/400)^{40}<2$ and monotonicity of $1+1/n$ prove
the integer induction. Consequently

$$\log_2(6W_*)<\frac{1503n^2}{80}+\frac{1811n}{40}+14
<19n^2+3<\log_2\bigl(9^{n^2+1}2^{16n^2}\bigr).$$

The middle inequality is equivalent to $17n^2-3622n-880>0$,
whose expansion at $n=400$ has positive coefficients. The final one
uses $9>8$. This proves the claimed basis bound and hence the sixth
successive-minimum bound.

The rank-six lattice is the saturated lattice of a six-dimensional
rational subspace. It is not a finite-index subgroup of the full
kernel, whose rank is $n+1$. The six vectors need not have two
independent source pairs, and the cube argument has selected no
particular odd class or source functional.

## Controls and ordinary integrality

The counting, gcd and saturation arguments do not use an orbit's affine
offset sign. For $q=8/25$, the corresponding denominator is $25^d$
and the root-product factor is $33^D$. The ternary numerical budget
therefore does not transfer unchanged. The complete multiplier-five
integer consumer has leading margin $524-330\log_2 5<0$.

No ordinary-integer hypothesis is used in this kernel theorem. It enters
only in the separate cofinal consumer: one fixed source $w$ makes a
nonzero $Bw-A$ an integer whose absolute size can contradict its exact
two-adic divisibility. Neither six independent kernel vectors nor a
formal word supplies that nonzero remainder. Native cycles have bounded
schedules outside the growing binary-ramp class.
