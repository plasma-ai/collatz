---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/full_odd_selection
desc: "Nonconvex complete contacts and full odd content repair finite selection; actual-source cofinal height remains open."
tags: []
sources: []
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T04:38:08Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/full_odd_selection

***

## The whole-target link that is available

[[theory/g1_tower/L3965_nonconvex_full_content_image/_index|L3965]] supplies
an exact two-free image on any complete run-gap word, including shallow
bursts, whenever the two endpoint valuation increments differ. Its proof
uses the complete interval, not a filtered deep subsequence. H1 supplies
cofinally many such endpoint pairs by fixing the first endpoint and taking
the second just after a sufficiently deep run. Thus rank and actual-source
precision can be selected without convexity in this specialization.

The remaining whole-target step is quantitative: select original integer
forms with unbounded precision minus their complete coefficient-paid
height, retaining nonvanishing. The result does not provide that bound.
It uses only unbounded depths for occurrence; the full tending horn must
still enter the height proof. Neither the scalar source image nor its
coefficient norm is identified with a different carry-dual image.

## The complete odd selection

Let $J$ be the cleared original image matrix with Smith factors $d_1\mid d_2$.
For the source graph, $d_1$ is odd. Write $q=\operatorname{oddpart}(d_2)$.
If $RJV=\operatorname{diag}(d_1,d_2)$, the coefficient-parameter lattice

$$
\Lambda=V\operatorname{diag}(q/d_1,1)\mathbb Z^2
$$

satisfies $q^{-1}J\Lambda=C_H(\rho)$. Its paid norm is exactly the
rational lift after the complete original prefix. Clearing the complete
coefficient vector and dividing its full image content gives the same
cost. Any even primitive division shortens the actual cutoff and is
measured in the evidence.

Primitivity away from six is not ordinary primitivity. For example,
$J=\left(\begin{smallmatrix}1&0\\-1&2\end{smallmatrix}\right)$ already
equals its saturation away from six. Both $(1,-1)$ and $(2,-2)$ are
primitive away from six, but only the former, up to sign, comes from
an ordinary primitive parameter on that ray. The general correction is:
for ambient primitive $z$, put $j=\gcd(\operatorname{adj}(J)z)$ and
$r=|\det J|/j$. Then $j\mid\det J$ and the unique ordinary primitive
preimage direction is $\operatorname{adj}(J)z/j$, whose image is
$rz$ up to sign. Removing only its prime-to-six content gives the
ray-minimal generator of the saturated lattice, not every vector
primitive away from six. This correction supplies no height obstruction.

This explains a finite failure of the direction search that optimized
only the prime-to-six content. In the TM systems with boundaries
$(23,26)$ and $(22,27)$, the common image clearings are $3^{430}$ and
$3^{395}$, while the full largest Smith factors have three-adic
exponents $434$ and $399$. Directions selected with these factors repair
the negative sampled gains. They do not make their coefficient lifts free.

| Boundaries | Actual source cutoff | Certified first gain | Certified independent gain |
|---|---:|---:|---:|
| $3,14$ | 189 | 49.1950 | 46.6807 |
| $23,26$ | 612 | 145.1210 | 145.1113 |
| $22,27$ | 652 | 155.3663 | 153.8995 |

These are minima at the stated cutoff before any ambient primitive
division. For example the second primitive vector at $(23,26)$ has
actual valuation $608$, because a common $2^4$ was divided; its paid
gain is still $145.1113$. The full independent lifts are reconstructed
by both the integral Smith construction and the rational inverse.

The span-protected divisor remains a valid prime-to-six selector:
if $(S_s,S_{s-1},S_{s-2})$ and $(S_t,S_{t-1},S_{t-2})$ agree
modulo $N$, then
$(3^N-2^N)/\gcd(2^{t-s}-1,3^N-2^N)$ divides the maximum
prime-to-six directional content. It does not describe the three-adic
denominator selection, and neither selector alone bounds cofinal height.
The earlier negative late-span samples are not upper bounds for their
full images.

To see the divisor, write $Q=3^N-2^N$. Modulo $Q$,
$C_i-C_{i+1}=(2^{t-s}-1)a_{s-i-1}$ for $i=0,1$, and these moments
are units. Hence $\gcd(\delta,Q)\mid\gcd(2^{t-s}-1,Q)$.
The matching endpoint rows give $Q\mid D_0$; subtracting the
prime-power valuations in $D_0/\delta$ proves the assertion.
This is sufficient, not necessary, protection of a divisor.

## A real two-axis calculation, with its missing arithmetic input

For gap-one moments $a_k=2^k(2/3)^{S_k}$, suppose the depths used in
the interval are at least two and $d_{t-1}>d_{s-1}$. Set

$$
y=a_{s-2},\quad x=a_{s-1},\quad Y=a_{t-2},\quad X=a_{t-1},
$$

$$
k=\frac{C_2}{y-Y},\quad
\lambda=\frac{x-X}{y-Y},\quad
\tau=\frac{xY-Xy}{y-Y},\quad
\xi=h_{s-3}+yk.
$$

All quantities in this paragraph are rational numbers at the real place.
For the unique complete coefficient lift of $(U,V)$ put
$z=(V+\xi U)/\tau$. Direct substitution gives

$$
(b_0,b_1,b_2)=
(z,\;kU-(1+\lambda)z,\;(1-k)U+\lambda z).       \tag{1}
$$

Every moment ratio inside the interval is at most $8/9$.
Writing $y-Y$ as the telescoping sum of consecutive moment differences
gives $1\le k\le9$. Also $Y/y\le x/y\le8/9$ and
$0<\lambda\le8$. Therefore

$$
\frac{|U|+|z|}{2}\le\sum_i|b_i|
 \le18(|U|+|z|).                               \tag{2}
$$

Let $\alpha=x/y$ and $\beta=X/Y$. The integer depth separation gives
$\alpha/3\le\alpha-\beta\le\alpha$, whence

$$
Y\alpha/3\le\tau
 =\frac{Y(\alpha-\beta)}{1-Y/y}\le9Y\alpha.     \tag{3}
$$

With fixed first boundary and original prefix, the coefficient weights
are fixed positive constants. Equations (1)-(3) describe the complete
paid norm, up to fixed multiplicative constants; no coefficient clearing
has been dropped. In the original no-prefix chart the thin axis is
$B=\eta A$, with $\eta=1+(2/3)^D\xi>1$, corresponding to a
negative source root.

Put $E=S_{t-2}+d_{s-1}$. Then $H=D+E+t-1$ and

$$
Y\alpha=2^{H-D}/3^E.
$$

The real area of the paid unit ball is comparable with $\tau$, so
its area-centered gain is
$H-\tfrac12 E\log_2 3+O(1)$. The coefficient of $E$ is positive.
This explains the finite scale of the observed minima, but the area
does not bound the independent minimum without source arithmetic.

Precisely, the planar minimum product gives

$$
2\le\lambda_1\lambda_2\operatorname{Area}(h\le1)/2^H\le4.
$$

In this fixed-boundary family, a sufficient remaining estimate is
$\tau\lambda_1\to\infty$ at the actual source. It is unproved.
For a positive integer source the exact pin $(1,-M)$ instead has cost
comparable with $(M+\eta)/\tau$, so this geometric description alone
does not force the required growth. This is not a no-go theorem for a
word-dependent arithmetic estimate. For arbitrary gaps even the uniform
real bounds (2)-(3) must be replaced by the actual complete coefficient
data; the source-image theorem itself still applies.

The elementary pin-area bound explains this limitation without excluding
a joint word-dependent argument. For any norm $h\ge\lVert\cdot\rVert_1$
and real $X$,

$$
h(1,-X)\operatorname{Area}(h\le1)\le4\max(1,|X|).
$$

Indeed, in the determinant-one coordinates $(A,u=XA+B)$, the central
section of the unit ball has length $2/h(1,-X)$. Symmetry and convexity
bound every parallel section by that length, while
$|u|\le\max(1,|X|)$. Integrating proves the inequality. For an integer
source $M$, its exact pin belongs to every source congruence lattice, so
$\lambda_1\operatorname{Area}(h\le1)\le4\max(1,|M|)$.
This is consistent with the scoped
[[theory/g1_tower/L3962_area_positive_root_barrier/_index|area and positive-root obstruction]];
it supplies no reason that H1 cannot force a conflicting lower bound for
the norm and source jointly constructed from its actual word.

## First tests through shallow bursts and even corridors

Two compatible formal words test the whole-interval construction.
Let the designated deep runs have $d_i=7+6i$ and let the distance
from their exit to the next deep anchor be $G_i=d_i+9$.
One word fills the interval with $0(110)^{2i+5}$; the other fills it
with $G_i$ even letters. In both,
$3d_{i+1}-2G_i=d_i$ and consecutive deep-anchor scores decrease by
$4d_i$. In the first word, the next deep score exceeds the first
shallow-anchor score by $d_i-4>0$. Subsequent shallow scores are lower.
The pd positions inside a deep run have remaining depth at least
$\lceil d_i/5\rceil$, and gap positions are not pd. Both words
therefore satisfy positional H1. Neither is asserted to be an integer orbit.

Fixing the first boundary at three, the full odd selection gives:

| Word | Second boundary | $H$ | Primitive actual paid gains |
|---|---:|---:|---:|
| Shallow bursts | 37 | 166 | 60.6178, 61.6573 |
| Shallow bursts | 337 | 1810 | 642.9249, 638.1134 |
| Even corridor | 12 | 878 | 435.6762, 432.2225 |
| Even corridor | 40 | 9586 | 4790.0755, 4784.7951 |

All shallow runs and complete even gaps are included. Some corridor
forms have positive rational roots, so independence, rather than a
negative-root assertion, supplies their nonvanishing alternative.
These finite results do not prove a rate on either infinite word.
The evidence also reconstructs the prefix `11`, with
$x_2=(9M+5)/4$, including its complete price.

## Exact failures and the next unresolved link

Endpoint separation cannot simply be dropped while retaining the
determinant cutoff as the actual-source cutoff. Take initial depths
$(4,5,4,3,3,5,4,2)$ and gaps $(5,2,1,3,4,2,1,4)$, followed by
depths $3,4,5,\ldots$ and gap one. At $(s,t)=(3,5)$ both endpoint
increments equal six. The original image index has valuation $37$,
but its actual-source value ideal has valuation $34$. The first
40 source bits are the residue $126697007375$. This is a full-word
counterexample to that unguarded extension, not to L3965.

Full odd content likewise does not remove exact zeros. The complete
seed-seven word gives cutoffs $20,44,104$, with first minimum the exact
zero at seven and independent actual gains approximately
$-1.5645,-1.8698,-1.8788$. The nonconstant $3x-1$ cycle through
$17$ gives the exact zero at 17 and no unbounded independent gain.
These controls use the actual sources, not independently substituted pins.
At multiplier five the same gap-one width calculation has area-centered
coefficient $1-\tfrac12\log_2 5<0$, in contrast to the positive
base-three coefficient. Its correct state is $3M+1$. The signed reset,
the state change and the actual zeros are all retained.

The live replacement sketch is now: select the two-free complete source
images without convexity; optimize the full odd saturation with every
original coefficient price; then supply an actual-H1 estimate for the
independent minimum or a nonzero root-controlled direction. The last
estimate remains unknown. Higher-degree growing directions remain
available if the two-free family is insufficient. A finite negative
sample, saturation identity or area bound does not settle their height.
No strictly weaker keystone or whole-L527 proof is claimed.
