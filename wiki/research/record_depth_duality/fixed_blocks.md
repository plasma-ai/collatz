---
name: research/record_depth_duality/fixed_blocks
desc: |
  Fixed-count forward blocks distinguish endpoint depth from lifetime. Exact interval overlap and native restricted-pole resets expose two failed FAST suppliers.
tags: []
sources: []
created: 2026-10-27T16:26:47Z
updated: 2026-10-27T16:26:47Z
---

# research/record_depth_duality/fixed_blocks

***

Let $F(n,k)$ be the forward parity language formed by concatenating
length-$n$ blocks with exactly $k$ ones. Each block has the form
$z'=(a^kz+r_b)/2^n$. Fixed-count blocks are useful forward lifetime
tests, but replacing a critical mechanical family by one fixed rational
slope can remove the endpoint-depth difficulty.

## Contracting and expanding endpoint estimates

For $3x+1$ and $F(8,5)$, put $p=243$, $q=256$.
The corrections range from 211 to 1688, with the maximum at
$00011111$. Hence after $J$ successful blocks,

$$
z_J\le(p/q)^Jz_0+H(1-(p/q)^J),\qquad H=1688/13<130.
$$

After $J_0=\lceil\log_{256/243}z_0\rceil+1$ blocks, this bound
is less than $H+1<131$, so its integer value is at most 130.
The complete native check of starts 1 through 130 gives at most two
further successful blocks, with 129 attaining two. Therefore every
lifetime obeys

$$
J\le\lceil\log_{256/243}z_0\rceil+3.
$$

If the full block word is a nonempty literal sub-$y$ word, substitute
$z_0<y=z_J$ in the contraction inequality to obtain $y<H$.
There are no arbitrarily large endpoint instances in this family.
For $3x-1$ the negative corrections give a still simpler logarithmic
positive lifetime bound.

For $5x+1$, $F(7,3)$ has slope $125/128$ and ceiling $H=208$.
The unrestricted lifetime assertion fails on the native cycle
$13,33,83,208,104,52,26,13$, which has three odd steps per block.
This cycle refutes that lifetime assertion, not boundedness or a literal
record-depth statement.

Conversely, for any fixed $3x+1$ family with
$\lambda=3^k/2^n>1$, positivity of the correction gives
$y=z_J\ge\lambda^Jz_0\ge\lambda^J$. Thus

$$
nJ\le\frac{n}{\log_2\lambda}\log_2 y.
$$

This already handles endpoint depth for $F(19,12)$ and $F(5,4)$,
with constants approximately 972 and 3.732. Their lifetime in terms
of the original start can still be hard. No exactly critical fixed
slope exists, since $3^k\ne2^n$ for positive $n,k$; uniformity as
$k/n\downarrow1/\log_2 3$, or a mixed critical family, is the
remaining depth issue.

## Mechanical forward words require distinctness

The $3x-1$ cycle $5,7,10,5$ has the mechanical word
$(110)^\infty$ with slope $p=2/3>1/\log_2 3$. Thus an expanding
mechanical parity word need not have distinct values across the controls.

A correct restricted statement assumes distinctness explicitly. Let a
path of length $s$ have distinct values, maximum $R$, and a mechanical
parity word of slope $p>1/L$, where $L=\log_2 a$.
Set $\ell=\lceil(\log_a R+1)/p\rceil$. There are at most
$\ell+1$ length-$\ell$ factors, each with at least
$\lfloor p\ell\rfloor$ odd letters. Equal factors would fix their
ending values modulo $a^{\lfloor p\ell\rfloor}>R$, forcing equality.
If $s\ge\ell$, this gives $s-\ell+1\le\ell+1$; if
$s<\ell$ the same $s\le2\ell$ bound is immediate.

The harmonic identity, distinct odd inputs, and mechanical discrepancy
also give

$$
\log_2R\le\log_2x_0+(pL-1)s+L+G_a(s).
$$

Combining the bounds gives

$$
(2-pL)s\le2\log_2x_0+2G_a(s)+4L+2pL.
$$

This is a finite lifetime bound when $pL<2$, in particular for every
$p\le1$ at multiplier three. It applies to a divergent orbit, whose
values are distinct. It preserves the minus cycle and uses no assertion
that rational 2-adic itineraries are all eventually periodic.

## The full expanding real projection is an interval

For $F(5,4)$ the five corrections are $65,73,85,103,130$.
The compact real offset set satisfies

$$
\Theta=\bigcup_r(r+32\Theta)/81.
$$

Its convex hull is $I=[65/49,130/49]$. The extreme maps fix the
endpoints, and adjacent images overlap: the largest correction gap is
27, while $32|I|=2080/49>27$. Thus the union of the images of $I$
is exactly $I$. Uniqueness of the compact invariant set under these
contractions gives $\Theta=I$. Since $|I|>1$, its projection modulo
one is the whole circle. In the coordinate $u=z+1$ the digits become
$16,24,36,54,81$ and the interval is $[16/49,81/49]$.

The same-symbol real/2-adic identity remains exact:

$$
\theta_j=\sum_{i\ge0}\frac{r_{j+i}32^i}{81^{i+1}},\qquad
(z_0+\theta_0)(81/32)^j=z_j+\theta_j.
$$

Real confinement alone is vacuous modulo one for the full family.
Keeping the same symbolic itinerary in both coordinates restores the
arithmetic constraint but gives no proved exclusion of one positive
integer. Calling this full projection a measure-zero Cantor set would
be false.

More generally, if a common expanding slope $p/q$ is at most two,
the two extreme branches already cover their convex hull: their
contraction ratio is at least one half. This applies to $F(19,12)$.
A two-block subalphabet of $F(5,4)$ is thin, since $2(32/81)<1$,
and its smallest possible convex-hull width is $8/49$. However,
arbitrary full-family words need not contain long contiguous stretches
in a fixed pair. That missing coverage cannot be supplied by infinite
pigeonholing. No spread theorem is used as a premise here.

## A restricted local-pole repair still resets

[[theory/models_computation/L7958_restricted_periodic_pole_resets/_index|L7958]]
restricts both the poles and the reset words to this expanding family.
For period $j$ poles $\rho_w=-r_w/(81^j-32^j)$ and credit
$H_\beta(n)=\sup_w(v_2(n-\rho_w)-\beta j)$, every positive penalty
still permits unbounded credit increase across one allowed block, with
bounded logarithmic size change. The exact seeds have word
$11110(01111)^N00000$. A negative penalty makes the credit infinite;
a zero penalty is finite exactly when the original block survival ends.
Thus it does not supply a finite rank without assuming the missing input.

The obstruction concerns this local credit. A global excursion inequality
or another joint arithmetic functional is not refuted, but neither has
been supplied.

## Finite evidence and remaining input

The [[research/record_depth_duality/evidence/_index|finite evidence]]
checks the contracting residual interval, native control cycles, the
real interval cover, and every $F(5,4)$ starting class through seven
blocks. The least starts at those levels are
$7,27,111,111,4591,4591,4591$. The last minimizing block states are
$4591,11623,29423,74479,188527,477211,1207943,3057608$.
The plateau refutes a positive charge at every extension; seven levels
say nothing about an eventual exponential rate.

The remaining FAST input is a deterministic estimate in the original
short interval, or a different pointwise exclusion. Full-period parity
rarity and real projection do not provide it. This is developed in the
[[research/record_depth_duality/fast|complete forward gap]], independently
of the restricted backward supplier.
