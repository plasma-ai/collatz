---
name: theory/g1_tower/L12228_third_reset_price/_proof
desc: "Complete finite contact-image reduction and exact norm certificates, including the positive-conductor affine congruence."
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:10:00Z
---

# theory/g1_tower/L12228_third_reset_price/_proof

The source in [[theory/g1_tower/L12228_third_reset_price/_index|L12228]]
is $x_0=2^{20}(2m-1)$ with $m=5445$ and
$3m+1=16\ell$, $\ell=1021$.
Literal shortcut iteration gives the initial word
$E^{20}OEO^3EO^3E^3$.
Thus the even-letter coefficients before odd index eight are
$(a-1,a,0,0,2a,0,0,28a)$. No synthetic source or changed integer is used.

## Complete finite reduction

For each declared $(N,b)$, put one column at each monomial $z^iY^j$ with
$0\le j\le4$ and $0\le i\le b_j$. Its row $\ell$ is
$[z^{\ell-i}]F^j$, for every $0\le\ell<N$.
Eliminate $Q_0$ by its unit pivots in rows $0,\ldots,b_0$. The remaining
integer kernel is computed by HNF of the transposed matrix with its
unimodular transformation. Its zero rows give the full saturated kernel;
the nonzero image rows are independent, so there are no omitted integral
null directions. An explicitly checked unimodular LLL change only reduces
intermediate sizes.

Reconstruct all $Q_0$ coefficients. The specialization column for
$z^iY^j$ is $(-1)^j2^i3^{D-i}$ in original coefficient $j$.
HNF of these complete images gives the integral image and an integral
contact lift for each row. For deficient rank, first compute the full
integral lattice in the rational span by taking two integer kernels.
In span coordinates, if $e$ is the binary valuation of the index, adding
$2^e\mathbb Z^r$ produces the exact odd saturation. This formula follows
from the primary decomposition of the finite quotient. No even denominator
is discarded.

The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/evidence/_index|exact finite checker]]
performs this reduction from the source and band inputs, verifies all
unimodular transformations and nullities, and recomputes the following
table. $W$ is computed from the gcd of the values of every saturated basis
row at the same $C$.

| $N$ | $(b_0,b_1,b_2,b_3,b_4)$ | Rank | $W$ | Exact $\mu_C$ | Attaining polynomial, up to sign |
| --- | --- | --- | --- | --- | --- |
| 5 | $(2,1,1,1,1)$ | 5 | 26 | $2^{26}\ell$ | $10485754+6X$ |
| 8 | $(2,1,1,1,1)$ | 3 | 50 | $2^{50}\ell^2$ | $(5242877+3X)^2$ |
| 8 | $(3,2,2,2,2)$ | 5 | 50 | $2^{50}\ell^2$ | $(5242877+3X)^2$ |
| 8 | $(3,3,3,3,3)$ | 5 | 49 | $2^{49}$ | $2^{49}$ |

Each stated minimizer has an integral contact lift after an explicitly
computed odd clearing. The first bound is below $C^2$, the next two are
below $C^3$, and the last is below $C^2$. Therefore every possible
improvement has degree at most one, two, two, one respectively. Intersect
the **full** saturated image with that low-degree subspace by an integer
kernel, then take row HNF in reversed coefficient order.
This gives a complete triangular enumeration of the weighted norm ball.
At the displayed bounds each ball contains exactly three lattice points:
zero and the two signed minimizers. The checker derives these points from
the triangular congruences, rather than reading a list of answers.

For example the rank-three image's low-degree intersection is generated,
in $(X^2,X,1)$ order, by

$$
(9,\ 31457262,\ 27487759237129).
$$

For the next widened image its low-degree HNF is

$$
\begin{pmatrix}
1&183255433214&2105298721477746491393\\
0&549755813888&806468591922733645824\\
0&0&2361183241434822606848
\end{pmatrix}.
$$

The exact bound $2^{50}\ell^2=1173684224788931805184$ suffices;
no search bound or floating-point norm is used.

## The positive primitive-conductor layer

The full width-three image is not the scalar image
$J(C)=0\bmod 2^{49}$: its complete HNF differs from that lattice.
Its affine intersection, in $(X,1)$ order, is exactly

$$
\begin{pmatrix}
262144&384554191552512\\
0&562949953421312
\end{pmatrix}.                                       \tag{1}
$$

Equivalently, writing $b=680525825$, every affine polynomial in the image is

$$
J(X)=2^{18}t(X-b)+2^{49}u,\qquad t,u\in\mathbb Z.       \tag{2}
$$

Take $B=2^{18}(C+b)=3171541290844160<C^2$. Every image polynomial of
norm at most $B$ is affine. Equation (2) and the slope norm imply
$|t|\le1$, because $C+b<2C$.
For $t=0$ there are eleven possibilities $-5\le u\le5$; each has every
coefficient divisible by $2^{49}$, and so has no positive primitive
conductor at the specified uniform $W=49$.
For $t=1$ or $-1$, the remaining constant allowance is $2^{18}b$.
Since $2b<2^{31}$, only $u=0$ satisfies it in (2).
These two signs are eligible, have norm $B$, and are nonroots.
This proves the exact minimum on the restricted layer.

The full content is $g=2^{18}$, so the primitive polynomial, value and norm
are

$$
H(X)=b-X,\qquad
V=49-18=31,\qquad
H(C)=-5\cdot2^{31},\qquad
\|H\|_C=C+b=12098469890.
$$

Its complete margin is $31-\log_2(12098469890)<0$.
Using just the nominal formal order $N=8$ would give $8-18$ in place of
31 and an even worse margin.

## Constants and normalized sums

For any odd-saturated image with evaluation ideal $2^w\mathbb Z$,
every escaping polynomial has norm at least $2^w$.
If the constant $2^w$ is in the image, it attains the exact minimum,
whether or not the image is scalar. Here the constant $2^{49}$ has full
content $2^{49}$, primitive polynomial one, and remaining conductor zero.

Pad the four displayed images by $2^{50-W}$ and add them. Their values
are all divisible by $2^{50}$, and the padded last image contains the
constant $2^{50}$. The exact joined minimum is therefore $2^{50}$.
There is no repeated saving obtained from mixing the bank-removing class
with this constant. The original-source price problem remains open beyond
these finite, completely specified windows.
