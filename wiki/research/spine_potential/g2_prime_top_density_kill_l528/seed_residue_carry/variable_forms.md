---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/variable_forms
title: Variable-block forms and the module of source-zero forms
desc: An all-tape cancellation identity and saturated integer kernel identify exact-zero forms through the actual-carry quotient; finite Abel cones offer a positive-source selector.
tags: []
sources: []
created: 2026-10-27T08:58:52Z
updated: 2026-10-27T11:58:05Z
---

# Variable-block forms and the module of source-zero forms

***

This is the live general construction in the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|seed-residue proof sketch]].
The identities and integer-module description below are proved at author
standing. The infinite height and nonvanishing supply is open.

## Every tape has a variable-block identity

Let consecutive nonempty blocks have affine data

$$2^{\ell_j}x_{j+1}=a^{d_j}x_j+B_j,$$

where a is odd, and set `t_j=sum_(i<j) ell_i`, `O_j=sum_(i<j) d_i`.
Choose integers `1<=ell_0<=ell_j` and `o_0>=0`; here ell_0 denotes a
fixed lower bound, not the first block's length. Define

$$
c_j=B_j2^{t_j-\ell_0j}a^{o_0j-O_{j+1}},\quad
\alpha=2^{\ell_0}/a^{o_0},\quad F(z)=\sum_{j\ge0}c_jz^j.
\tag{1}
$$

The coefficients are rational two-adic integers with odd denominators.
The block identity telescopes to

$$n+\sum_{j<r}c_j\alpha^j=2^{t_r}a^{-O_r}x_r.$$

For the tape's two-adic source, x_r is two-adically integral. Thus
`n+F(alpha)=0` in the two-adic topology, without a real-convergence
assumption. Single-bit blocks with ell_0=o_0=1 cover every tape.

Let Q be a nonzero integer polynomial and P a rational polynomial with

$$\deg Q\le p<r,\quad\deg P\le p,\quad QF-P=O(z^r). \tag{2}$$

The coefficients of P have odd denominators. Evaluating at alpha and
clearing an odd common denominator gives integers A,B with

$$A n+B\in2^{\ell_0r}\mathbb Z_2.$$

If the pair is not zero, divide by its full positive gcd g. The primitive
precision is `M=ell_0 r-v_2(g)` and the primitive height is `|A/g|+|B/g|`.
This exact content removal is part of the construction. Neither the
identity nor content removal is a height estimate or a nonvanishing theorem.

For the formal hard instance with blocks `1^(2+epsilon_j)0`, choose
ell_0=3, o_0=2 and put `s_j=sum_(i<j) epsilon_i`. Then

$$c_j=\frac{B_{\epsilon_j}}{3^{2+\epsilon_j}}(2/3)^{s_j},\quad
B_0=5,\ B_1=19,\ \alpha=8/9.$$

## The full integer kernel, not a convenient sublattice

Clear denominators separately in each coefficient equation of (2) to
obtain an integer M by N matrix R. A primitive rescaling of each rational
nullspace basis vector need not span `ker(R) intersect Z^N`. Shortening
only that sublattice can give misleadingly large heights.

Compute a unimodular transform U of R transpose with zero rows and
linearly independent remaining rows. The rows of U corresponding to
zero rows form the saturated integer kernel. Indeed an integer row v
has `v R^T=0`; write v=wU with w integral. Independence of the nonzero
rows forces the corresponding coordinates of w to vanish. This proves
both spanning and integrality. An HNF transform can supply U, but a
direct LLL transform of the transpose is adequate when its identity,
unimodularity and number of zero rows are checked exactly. A second
unimodular LLL transform shortens the kernel basis. No shortest-vector
optimality is asserted.

## The exceptional module uses the actual carries

Put `a_0=a^(o_0)`, `q_0=2^(ell_0)` and divide as formal power series:

$$G_n(z)=\frac{F(z)+n}{a_0z-q_0}=\sum_{k\ge0}g_kz^k.$$

Direct coefficient comparison, or the telescoping identity in (1), gives

$$
g_k=-a^{o_0k-O_{k+1}}
2^{t_{k+1}-\ell_0(k+1)}x_{k+1}. \tag{3}
$$

For an ordinary integer orbit these are two-adic integers. The x values
are the endpoints of the original source's history. Formal division does
not mean substitution at the singular two-adic value alpha.

For a pair (2), its evaluated form vanishes at n if and only if

$$P+nQ=(a_0z-q_0)H,\qquad\deg H\le p-1,$$

or, equivalently,

$$QG_n-H=O(z^r),\qquad\deg H\le p-1. \tag{4}$$

The equivalence follows from polynomial division at the rational root
alpha; after clearing odd denominators the linear factor is primitive,
so the polynomial divisibility also has the usual integral meaning.
One exact scalar test for this lower-numerator-degree subspace is

$$\operatorname{coeff}_{z^p}(QG_n)=-\frac{a_0^p}{q_0^{p+1}}
\bigl(nQ(\alpha)+P(\alpha)\bigr). \tag{5}$$

If this coefficient vanishes, comparison in
`(a_0z-q_0)QG_n=P+nQ+O(z^r)` propagates its vanishing through degree
r-1. Conversely (4) implies the polynomial divisibility. Thus zero forms
are an explicit approximant module for the actual-carry series, rather
than an exceptional set that may be discarded as genericity.

For the main map in single-bit time,

$$-3g_k=3^{k+1-o_{k+1}}x_{k+1}\quad\hbox{is a positive integer},$$

and the successive ratio of -g is 3/2 at an even next state, and
`(3/2)(1+1/(3x_(k+1)))` at an odd next state. Actual divergence of one
positive orbit forces this ratio to tend to 3/2. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/carry_laws|distinct-state packing bound]]
also gives

$$\frac n2(3/2)^k\le-g_k\le Cn(k+1)^{1/9}(3/2)^k.$$

These are real bounds for the actual series, not a bound on the height
of an integer annihilator. The corresponding ratio under a divergent
five-map orbit would tend to 5/2, so a ratio-only argument would not
separate the maps.

## Exact finite tests and their scope

The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|retained driver]]
uses p=floor(3r/5), reconstructs the full integer kernel, checks both
unimodular transformations, and checks every displayed form's content and
source divisibility. With its fixed generators and direct LLL transform,
the best displayed primitive surpluses are approximately:

| Tape | r=32 | r=64 | r=96 | r=128 |
| --- | ---: | ---: | ---: | ---: |
| Depth 2/3, Thue--Morse choices | 27.23 | 46.21 | 92.37 | 99.48 |
| Depth 2/3, specified finite exploratory choices | 17.20 | 32.51 | 52.15 | 76.20 |
| Actual source 27, including forms zero at 27 | 27.19 | 59.19 | 90.19 | 123.19 |
| Five-map source 7, finite history | 1.31 | -3.24 | -6.19 | -12.44 |

The best forms for the formal depth words have coefficients of one sign,
so are nonzero at every positive n. This is finite evidence only, not a
cofinal bound. The exploratory word is defined by a fixed finite generator;
it is not assumed aperiodic or typical. The Thue--Morse word is a separate
aperiodic comparison.

For source 27 the large-surplus forms vanish exactly at 27. The best
displayed nonzero forms have surplus about 3.16 at r=64 and 3.50 at
r=128, both below log_2(27). At r=192 all displayed nonzero pairs vanish
at 27. The signed cycle through 5 also survives by exact vanishing.
Identities (3)--(5) are checked at r=16,32,64,128 on sources 1,3,27,
21845,2^30, the signed source 5 and the quinary source 7, and at r=192
on source 27. The positive ternary controls include their complete histories
and periodic tails; the quinary control is only a finite history.

## Open supply and the finite positive-source selector

The module comparison remains exact: useful forms must lie outside (4),
and a difference in abstract dimension gives no height bound. The
[[theory/g2_divergence/L4700_square_band_seed_irrationality/_index|square-band valuation selector]]
is a completed model, but arbitrary shallow returns have no proved analogue
of its ternary mismatch.

A second selector is
[[theory/g2_divergence/L4701_finite_abel_carry_certificate/_index|the finite Abel cone]].
It uses the stricter numerator convention deg P<p, so cancellation starts
at p rather than p+1. At that convention the exact endpoint precision
includes variable cuts and all binary denominator losses. The two
conventions must not be silently exchanged in numerical comparisons.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integral_cone|integral-cone construction]]
provides rounding bounds and a projected-image formulation. A primitive
small image with a real cone-face preimage and an odd-denominator
arithmetic preimage lifts to an integer form without a separate bound
on polynomial coefficient height. Actual H2 and divergence have not
been shown to supply such images at unbounded surplus. That is the
current whole-source gap, with the NV/good-window criterion available
when the full cone is too restrictive.

The formal quotient (3) needs no analytic continuation. Interpreting its
formal denominator as a meromorphic pole would require continuation
through alpha and a finite real value there; these are not consequences
of actual divergence proved here.
