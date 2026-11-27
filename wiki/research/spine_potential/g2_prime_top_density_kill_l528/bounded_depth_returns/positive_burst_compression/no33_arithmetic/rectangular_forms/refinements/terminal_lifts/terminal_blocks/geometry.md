---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/terminal_blocks/geometry
title: "Finite-place costs and saturated coordinate blocks"
desc: "The exact covolume and projection index keep every prime; a homogeneous short-vector bound does not price a prescribed parity class."
tags: []
sources: []
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# Finite-place costs and saturated coordinate blocks

***

Let $A$ be a full-row-rank rational $n$-by-$N$ matrix, $\Delta_I$ its
maximal minors and $\Lambda=\ker A\cap\mathbb Z^N$. Clearing its rows to
an integer matrix $B$, let $g$ be the gcd of all maximal minors of $B$.
The primitive exterior vector of the saturated kernel is the complementary
minor vector of $B$ divided by $g$. Cauchy--Binet therefore proves

$$\det\Lambda=\left(\sum_I\Delta_I^2\right)^{1/2}
 \prod_{p<\infty}\max_I|\Delta_I|_p.$$

The infinite factor is Euclidean; replacing it by a maximum changes the
norm by a factor between one and $\sqrt{\binom Nn}$. An upper bound on
this factor is not a two-sided logarithmic asymptotic.

For a nonsingular column pivot $I$, complement $J$, and graph
$r_I=Hr_J$, $H=-A_I^{-1}A_J$, the same exterior vector gives

$$[\mathbb Z^{N-n}:\pi_J\Lambda]=|\det B_I|/g,\qquad
 \det\Lambda=[\mathbb Z^{N-n}:\pi_J\Lambda]
 \sqrt{\det(I+H^TH)}.$$

A $p$-maximal pivot makes $H$ integral at $p$, but integer membership
still requires every prime. At $n=2$ on the zero word,

$$A=\begin{pmatrix}1&1&q&q^3&q^6\\q&1&1&q&q^3\end{pmatrix}.$$

The 3-maximal pivot $I=\{0,4\}$ has determinant $q^3(1-q^4)$.
Prescribing free coordinate $r_1=1$ gives
$r_4=-3^{12}/(2^9\cdot2465)$ and $r_0=-1953/2465$,
where $2465=5\cdot17\cdot29$. The least positive integral lift is
$(-999936,1262080,0,0,-531441)$. Its free coordinate retains the full
$2^9\cdot5\cdot17\cdot29$; two-place integrality does not suffice.

Nor does concentration of row height at one prime bound the last minimum.
The matrix $[1,q^D,q^D]$ has kernel basis
$(0,1,-1),(8^D,-9^D,0)$. Every vector independent of the first has
norm at least $9^D/2$, despite bounded real row height and no contribution
from primes above three. This generic example is not a binary Toeplitz
counterexample.

The elementary-ray construction also fails on the actual binary matrices.
At $n=32$, choose the pivot columns $0,\ldots,7,41,\ldots,64$ for either
the Thue--Morse word or the period-ten word $1010010100$ repeated, both
indexed from zero. Its graph is 3-integral, certifying a 3-maximal pivot.
Set one free coordinate to one and all other free coordinates to zero,
then clear every denominator and take the primitive vector. Every one of
these 33 rays exceeds $R_{32}$. Their minimum coordinate bit lengths are
39737 and 32929 respectively, whereas the budget has 19634 bits. This
failure concerns those separately lifted rays, not the full saturated
free-coordinate lattice. Joint saturation permits denominator cancellation.

An all-hyperplane estimate could still bound a last successive minimum via
Minkowski's second theorem. Such an estimate must include the hypothetical
original-source hyperplane. Excluding integer values would not conversely
prove it for every other hyperplane, so no equivalence between that supplier
and the restricted exclusion has been established.

## A uniform homogeneous bound

Choose any nonsingular $n$-column pivot of the binary matrix and any
$b=\lceil n/2\rceil$ additional columns. Its saturated kernel has rank $b$.
The degree envelope from
[[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|L4476 bounds the degrees of all maximal minors]] by

$$D_n\le(n+1)(35n^2+16n)/48.$$

At two and at primes above three the minor maximum is at most one; at
three it is at most $9^{D_n}$. Since real entries lie in $[0,1]$,

$$\det\Lambda_J\le9^{D_n}\sqrt{\binom{n+b}n}\,n!.$$

A cube of side $2R/\sqrt b$ in orthonormal coordinates on the real span
lies inside the ambient sup-norm ball of radius $R$. Minkowski's convex-body
bound gives a nonzero vector of norm at most
$\sqrt b(\det\Lambda_J)^{1/b}$. Taking a strict enlargement and then using
discreteness handles an equality endpoint. For $n\ge2$, its logarithm is at most

$$\frac{8D_n}{n}+\frac52\log_2n+\frac32
 \le\frac{35}{6}n^2+11n+\frac{25}{6}<16n^2.$$

Thus the homogeneous equations have a paid vector on a genuine smaller
support. The sharper leading coefficient is $(35/24)\log_2 9$, about 4.623.
Neither its parity nor its first-tail cancellation is controlled. The
terminal support even has a favorable two-adic minor factor, but this does
not move a homogeneous first-minimum bound into a specified coset.

## Integral saturation with a small free dimension

An exact rational nullspace graph $H$ has $b$ free coordinates and includes
an identity on them. Start their lattice at $\mathbb Z^b$, with row basis
$B=I$. For each dependent coordinate, clear every denominator of its row
of $HB^t$, obtaining the congruence $a\cdot z=0\pmod d$.
The projection of $\ker_{\mathbb Z}[a,-d]$ onto its first $b$ coordinates
is exactly this congruence lattice. If $P$ is its row basis, replace
$B$ by $PB$. At completion $HB^t$ is integral and is a basis of the full
saturated kernel, because every coordinate integrality condition has been
imposed on the preceding exact lattice. All primes are retained.

This algorithm differs from spanning independently cleared graph rays:
congruences can cancel jointly. Its evidence compares the complete integral
row lattice with augmented HNF on 24 small examples, then verifies original
moments for the larger packet repairs. It supplies an exact construction
tool, not a cofinal height estimate.
