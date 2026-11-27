---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/limits
title: "Exact failures and the remaining arithmetic selection link"
desc: "Tropical valuation, determinant height and excess-only persistence each have a precise limitation; the minimum-conditioned finite-cancellation question remains open."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:00:00Z
---

# Exact failures and the remaining arithmetic selection link

***

These failures constrain the [original-source sketch](_index.md). They do
not refute binary-ramp exclusion, the cofinal supplier, or L528.

## Tropical extrema do not supply primitive height

For the local equation matrix, the exponents are

$$e_{ik}=\frac{k(k+1)}2-ki+C_{M+i-k}-C_{M+i}.$$

A unique minimum assignment gives the exact two-adic determinant valuation;
a unique maximum gives the exact three-adic valuation. This is the unique
least-valuation summand argument. It says nothing about common factors at
other primes. The adjacent mixed difference of this exponent matrix is

$$-1+\epsilon_{M+i-k-1}-\epsilon_{M+i-k}.$$

Constant words have strict Monge inequalities and unique extrema. A defect
can create ties; uniqueness is not the mechanism of the constant-word
Gaussian height saving.

At $M=64$, use fourteen equations and fifteen columns. Take the gcd of
**all** maximal minors and remove only its powers of two and three. The
following are exact binary lengths, so a length $h$ means
$2^{h-1}\le |x|<2^h$.

| Word | Gcd factor coprime to six | Largest primitive cofactor |
| --- | ---: | ---: |
| Pure ramp | 1305 | 164 |
| Center defect | 13 | 1578 |
| Thue--Morse | 5 | 1561 |
| Period two | 683 | 869 |

For the ramp, the tested minors omitting columns $0,7,14$ have unique
extrema at both primes, yet their common nonunit factor is very large.
For the center minor omitting column $14$, the minimum has multiplicity
$610$ and signed count zero. The tropical lower bound for its two-adic
valuation is $42$, whereas its exact valuation is $47$.

Thus exact extreme valuations do not determine primitive cofactor height.
A missing nonunit gcd theorem would still have to be connected to the
smaller minima of the full higher-rank kernel. The first bridge is not
supplied by tropical uniqueness, and the second is not automatic.

## The repaired endpoint still has a height problem

The old unconditional endpoint-normality premise is false at $n=1$:
the local words $010,110$ give a singular terminal square and rank-one
evaluation. A zero-block row-rank argument alone is one zero short at the
odd-order bottom. L9940 repairs this using a terminal determinant polynomial
and, when needed, an adjacent choice of $M$ for the same source.

The repaired rank statement does not imply DET. For an integral basis matrix
$B$ of the bottom lattice, the unit-source DET test is exactly

$$100\det(BB^t)3^{2e_b}<3\,2^{2V}.$$

It is false for the center defect and Thue--Morse at each of $n=13,17$,
using the selected truncation and the complete original prefix in each
case. These four failures are exact integer comparisons. They show that
this sufficient bound cannot be used at those orders. They do not prove a
cubic growth law, eventual failure, or the impossibility of better minima.

The paid test for the higher-rank exterior repair is

$$r^r\det(BB^t)\,25\,3^{2e_i}<2^{2V}G^2.$$

Specify its candidate family as follows. For each $a=0,\ldots,r-1$, take
the first $a$ and last $r-1-a$ coordinate columns. Also take every set
obtained by replacing one of its columns by an adjacent unused column.
Compute all cofactor columns, order them by decreasing positive content,
and greedily retain independent columns until they span $\mathbb Q^r$.
Let $G$ be the smallest retained content. This is the maximal bottleneck
content among spanning subfamilies of the specified candidates, because
greedy independence has the matroid exchange property.

For both center defects and Thue--Morse, this exact sufficient comparison
passes at $(n,i)=(9,2)$ and fails at $(17,5)$. The complete coordinate
family is not claimed to fail, nor are other weighted bodies excluded.

The index content also has an exact geometric interpretation. For a
rank-$r-1$ coordinate projection $p_I$ of $K=\Lambda_{\mathbb R}$,
the image lattice has covolume $g_I$, the gcd of its maximal minors.
The lattice coarea identity gives

$$g_I=\frac{\operatorname{covol}(\Lambda)\,J(p_I|_K)}
{\operatorname{covol}(\Lambda\cap\ker p_I)}.$$

Here $J$ is the product of the nonzero singular values. Thus a large
rank-one complementary support circuit can reduce the useful content.
Neither the index nor that circuit cost can be waived in a height estimate.

## Persistence, direction change and the corrected cut budget

For a primitive unrestricted quotient direction $u$, put
$h=v_3(A(u))$. At congruence level $k$, its least allowed multiplier is
$3^{\max(0,k-h)}$. The excess-only description of persistence is therefore
false. The actual ramp at $n=8$ has one minimizing primitive line at every
$k=1865,\ldots,1877$, but its numerator valuation is only $1871$.
The last six minima are the multiples $3u,\ldots,3^6u$.
This counterexample does not refute the longer direction-change assertion
L9938 or MIN-TG.

There is a useful general direction-change comparison. If $j<m$ and
shortest vectors in the nested lattices $\Gamma_j\subseteq\Gamma_m$
are nonparallel, their determinant and the monotonicity of the first
minimum give

$$\lambda_1(\Gamma_j)^2\ge
\operatorname{area}(\Gamma_m)\ge
\frac{8f}{N}3^{16n^2+33n+3-E_m},\qquad
f=(1-t)\sqrt{1-t^2},\quad N=2n+1.$$

Therefore a sufficient paid separation condition is

$$E_m<16n^2+33n+3-
\log_3\!\left(\frac{N^2B_n^2}{8f}\right).$$

Substituting $B_n\le N3^{7n^2/3}$ gives a factor $N^4$, not $N^3$,
inside the resulting logarithmic price. Its leading admissible cut is
$m/n<\sqrt{34/3}$; a rounded larger constant is not a theorem. This
criterion still requires actual arithmetic direction change.

## The exact remaining obstruction

L9941 replaces a shape hypothesis by the arithmetic property of a shortest
direction. A bad shortest vector at cut $3n$ must be primitive in the
unrestricted quotient and already belongs to the level-$\beta$ lattice.
Both evaluations are nonzero, and

$$v_3(A)\ge v_3(B)\ge\beta,\qquad
v_3(A)-(\beta-E_{3n})\ge E_{3n}.$$

The ordinary estimate $|A(u)|\le5\,3^E\|u\|$ does not forbid this:
$E$ has quadratic coefficient $68$, whereas $\beta$ has coefficient $36$,
before the norm is paid. Reusing that bound repeats the generic price
obstruction. L9939's unrestricted carry counterexamples are too expensive
and do not have the required minimum condition, so they do not refute the
new assertion.

The remaining input is **unknown**: control finite cancellation in a
primitive minimizing direction using the joint arithmetic of the exact
evaluation row and the projected Gram form. The sixteen first tests pass;
they do not bound cancellation at all orders. No credible inference from
an arbitrary real direction to a cheap integral lift is made.

The inherited generic real-slab and coefficient-decoder limitations remain
recorded in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/selection_limits|the real-gap selection limits]]
and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/limits|the valuation and decoder limits]].
Arbitrary-no33 and actual-H2 coverage are independent unknown inputs.
