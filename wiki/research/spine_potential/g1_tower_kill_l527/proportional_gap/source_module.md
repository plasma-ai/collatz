---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/source_module
desc: Source-preserving reductions across centers remain live after explicit first tests.
tags: []
sources: []
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T12:29:05Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/source_module

***

## The missing quantitative theorem

The original rectangular odd-coset route and the centered determinant
route both need a source-sensitive norm improvement. The latter now
has
[[theory/g1_tower/L3656_proportional_gap_centered_nonvanishing/_index|integer nonvanishing]]
without an exact cancellation formula, but a negative sufficient
rate from the proved content divisors. The actual surplus remains
unknown. The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/coset_geometry|Taylor-envelope analysis]]
does not eliminate source information in the actual module.

## Exact reduction over the multiplier

Treat maximal minors of the $n$ by $2n$ grid as vectors of
coefficients of $M$ over $\mathbb Q[a]$. A global factor $a^{45}$
in every entry clears the rational negative-index extension.
Divide each vector by its polynomial coefficient gcd.
Ordinary weak Popov reduction may then cancel degrees without
using any digits of the compatible bank.

That alone does not preserve dyadic precision. In the uncentered
order-two reduction the small specialized linear polynomials
$5586944M-5629$ and $1024M-1$ have valuations zero and
norm bit lengths 23 and 11 at the odd compatible bank.
Their low formal degrees give no positive margin.
The evidence retains the exact polynomial reduction algorithm;
the displayed obstruction is also checked directly from these
two explicit polynomials.

A repair first aligns the raw specialized valuations at their
maximum $K$ by powers of two. Permit a cancellation
$R_i\leftarrow R_i-ca^dR_j$ only when the rational multiplier
$c$ is dyadically integral, and track
$\ell_i\leftarrow\ell_i-(c\bmod2)\ell_j$.
At an odd multiplier, $a^d$ is one modulo two.
These operations preserve the evaluation ideal and its parity
coordinate. Primitive normalization afterwards is essential:
preserving raw value does not preserve primitive value.

At uncentered orders two and three this algorithm performs no
cancellation. At order two its aligned leading
(formal degree, dyadic coefficient order) pairs are
$(165,-137),(420,-486),(775,-965),(565,-705),(920,-1184),
(1165,-1533)$. Each degree improvement would divide by two.

Now combine all maximal minors from centers $0,-3n,-6n$:

| n | Generators | Aligned K | Safe cancellations | Best primitive margin before and after |
| --- | ---: | ---: | ---: | ---: |
| 2 | 18 | 112 | 10 | -9 |
| 3 | 60 | 289 | 185 | -37 |

There are specific improvements within the set. At order two the
row with $s=0,J=(0,3)$ loses ten formal degrees and improves
margin from $-152$ to $-146$. At order three the row with
$s=-18,J=(2,4,5)$ loses 33 formal degrees, drops from degree
three to two in $M$, and improves from $-249$ to $-232$.
Every resulting evaluation character is checked: at order three
one row is even and 59 are odd. All norms include complete
primitive division. No positive cofinal rate follows from this
finite improvement, but the first test does not refute the mechanism.

## Repairs with unfavorable first tests

All nonconstant derivatives of the centered determinant share
L3656's integer nonvanishing property. At orders $8,12,16,20$,
centers $0,-3n$, compute every derivative and divide its full
content. In every case order zero has the largest
$(V-H)/\deg P$. This leaves the cofinal derivative question
open without suggesting a larger finite table.

For partial homogeneous borders take $N=r+k$, choose
$E\subset\{0,\ldots,r-1\}$ of size $k<r$, normalize the
actual rows to
$\nu^{ij}(M+c_{s+i+10j})$, and adjoin rows
$(\nu^{ej})_j$, $e\in E$. Subtracting $M$ times these fixed
rows proves degree at most $N-2k$.
At center $s=-3N$, orders $N=8,12$, and
$k\in\{0,1,\lfloor N/8\rfloor,\lfloor N/4\rfloor,\lfloor N/3\rfloor\}$,
first, last and middle intervals $E$ all worsen the margin per
degree. At $N=12$ the best intervals are the first ones, with
margins $-2536,-7273,-13857,-15926$ for $k=0,1,3,4$
and degrees $12,10,6,4$. Exact interpolation is checked at
two unused arguments. These are finite failures, not universal
asymptotic obstructions.

Changing both spacings also has an explicit first test outside the
step-ten geometry. For $\det(y_{s+2i+5j})$ at $s=-2n$,
$n=4,8,12$, the primitive margins are $-135,-499,-1376$.
Those finite negatives supply no cofinal packet or height theorem.
The centered step-ten grid is the simpler place to use the exact
homogeneous Vandermonde and the following source relation.

## Next structural test

The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/mixed_derivatives|mixed-derivative construction]]
retains varying determinant orders as well as centers and one-gap
columns. L3660 supplies its uncentered partial values and odd
character; L3661 supplies exact adjacent-order cofactors and
content. Its finite integer-lattice reductions are positive even
where bounded symbolic reductions leave a negative margin.
The uncentered value interface is held; the centered packet
comparison and the cofinal ordinary norm remain open.

The exact row displacement is

$$
Y_{i+1,j}=h_{s+i+1}\nu^jY_{ij}
             +\eta-\eta2^{-g_{s+i}}8^{-j}.
$$

Its source part has rank at most two. This does not by itself
replace twenty folded source terms by two in a value theorem:
L3657's finer two-factor elimination illustrates that counting
fewer factors can leave the cubic cost unchanged.

The next link is to derive structured reductions between centered
minor generators from this displacement, with a complete bound on
dyadic loss, coefficient height and the odd evaluation character.
A useful reduction must improve the cubic scale of the sufficient
margin or establish the actual cofinal odd-coset minimum. A purely
formal degree gain or another finite LLL table does not prove that.
The root disk for individual determinants does not pass automatically
to their linear combinations. A cofinal combination construction must
also prove its evaluation character is nonzero, or supply another
nonvanishing certificate. The finite aligned reductions check this
character explicitly; an all-order centered character theorem remains
part of the open supplier problem.
The center-augmented calculation gives an explicit first foothold
for this same-frame continuation; no external input is required
to attempt it.


## Source normal forms and integer escape

[[theory/g1_tower/L3664_proportional_gap_source_normal_form/_index|The two-point field auxiliary has explicit zero-source relations and a unique degree-two normal form]].
These control the finite source map over the degree-twenty field, without
asserting a smaller count of original rational theta contributions.
[[theory/g1_tower/L3663_proportional_gap_rational_image/_index|Rational normalization gives a rank-two affine integer image and a complete lower-value certificate]].
A source-dependent bound on the ordinary size of an escaping image remains
open, with the tested next construction stated on
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/rational_normalization|the rational-image page]].

For centered combinations,
[[theory/g1_tower/L3662_residue_escape_height/_index|odd-prime residue escape can certify integer nonvanishing using only lower values]].
An exact centered dyadic character is therefore one option, not a
necessary input for every combination construction. Generic rank and
volume still do not bound the size of an escaping member.
