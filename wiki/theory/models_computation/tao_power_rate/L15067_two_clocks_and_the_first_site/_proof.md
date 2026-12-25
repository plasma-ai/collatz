---
name: theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_proof
desc: |
  Stop the walk above the target. Keep the site in the
  rectangle estimates and control translations of the
  clock pair to pass to individual atoms.
tags: []
sources: []
created: 2026-12-25T00:57:48Z
updated: 2026-12-25T00:57:48Z
---

# theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_proof

***

For [[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]]
## Independent starting fraction and date

Use any test bounded by one of the joint outcome, with
a separate symbol for no entry. At width $W$ with
$s=\log_2(W/R)$ large, split by parity. Use a uniform
start through $W/2$ or $3W/2$, adding $(1,0)$ or $(1,1)$
respectively, with equal probabilities. The error is
$O_D(s^{-D})$ for any $D$. Indeed immediate stops and
rounding cost $O(2^{-s})$. In the odd image replace the
class two modulo three by uniform inputs. After $m=\lfloor s/4\rfloor$ more steps the state and count suffice to
evaluate the test unless the image starts below $2^mR$,
at cost $O(2^{m-s})$. Use `eng_residue_lemma` (iii). This
works with arbitrary additions to both clocks.

First use the full interval. With independent fair bits let
$S_i=i-\theta J_i$ using their count $J_i$. Stop at the
first $i$ with $S_i\ge v-r$ for $r\to\infty$, $r\le v^{1/4}$.
By `walk_averaging` the sum of errors is $O_D(r^{1-D})$
for $D>1$ since the expected number of visits per unit strip
is bounded. The new start is uniform through $X2^{-S_i}$.
Its log gap is in $[r-1,r]$. Its site law differs in first
norm by $o(1)$ from the limiting interval law $\pi_R$ by
L14159, uniformly over the prefix.

For fixed $R$ choose $r$ increasing so slowly that the
largest finite entry time through $R2^r$ is at most
$v^{1/4}$. For growing $R$ take
$r=\min(v^{1/4},\sqrt{\log_2R})$, $N=\lceil2r/\gamma\rceil$.
The next $N$ letters are fair up to $O(2^N/(R2^{r-1}))=o(1)$.
With probability tending to one the drop exceeds $r+1$,
so the endpoint is at most $R/2+(3/2)^N<R$ eventually.
Thus no entry costs $o(1)$ in this case. The remaining
time on entry in either case is $o(\sqrt v)$ in probability.

By reversing increments, the running maximum of $S_n$
through $n$ differs from $S_n$ by a tight amount. The
binomial central limit theorem at $n=\lfloor v/\gamma+w\sqrt v\rfloor$ gives $\Pr(i\le n)\to\Phi(w/c)$.
For $u=(t-v/\gamma)/\sqrt v$, any bounded interval $I$
and $0<b\le1$, apply the estimate through $bX$. The
bounded change of center and asymptotically equal scales
give
$$
 \sum_y\left|\Pr(u\in I,x/X\le b,Y=y)-
     b\,\pi_R(y)\int_I\varphi_c\right|\to0 .
$$

## The second coordinate

For the growing interval entry is above $R/2$ except for
immediate stops. The sum of reciprocal distinct departure
sites above $R$ is $o(1)$ uniformly by
`lemma_reciprocal_bound_distinct_sites`. Thus $-\log_2D=o(1)$.
Round the shifts $\log_2(R/y)$ to a finite grid. Use the
last display for $\log_2(x/X)$ and let the mesh decrease,
using boundedness of $q$ and L14159.

For fixed $F$ first enter $[1,M]$, $M\ge R$ fixed. This site
determines whether $F$ is reached, the site of entry, the
bounded extra clocks on hits and the remaining correction.
The log correction above $M$ is uniformly $O(M^{-\beta})$
for an absolute $\beta>0$ by the same reciprocal estimate.
The finite entry law converges, so the conditional limits
of $B$ exist by approximation. Apply the last display with
$M$ in place of $R$ and then let $M$ tend to infinity,
using continuity of the integral of $q$ on a translated
interval. Condition on the hit of positive limiting mass.
Thus in either case the masses of each fixed rectangle
in $u,z$ differ in summed absolute value over $y$ by $o(1)$
from the integrals of $p_y f_y$.

## From rectangles to points

A shift of the clock pair by $(d,e)\in\mathbb Z^2$ with $|d|\le\sqrt v$
and $|d-\theta e|\le1$ changes the whole array in first norm
by $O((1+|d|+|e|)/\sqrt v+|d-\theta e|)+o(1)$. Iterate
the parity split to $k+d$ and $k$ for $k=\lfloor v/10\rfloor$.
Pair counts $h+e$ and $h$. The binomial weights differ
by $O((|d|+|e|)/\sqrt v)$ in first norm by convolving
from the shorter length and bounding a unit shift by twice
the largest atom. The matched widths differ by a factor
$2^{\theta e-d}$. Conditioning costs a bounded factor.

For $D_v(n,h)=(n/\sqrt v,n-\theta h)$ the grid
$D_v\mathbb Z^2$ has fundamental cells of diameter $o(1)$.
Its shortest dual length tends to infinity since a bounded
dual length would give bounded integers $r,s$ with
$r+s/\theta\to0$, impossible for nonzero pairs. For a
shortest dual vector of length $\ell$, complete it to a
basis and reduce the parallel component to at most $\ell/2$.
The perpendicular component is then at least $\sqrt3\ell/2$.
The inverse transpose gives the claimed cells.

Spread each atom on its centered cell. Translations by
at most $\epsilon<1/2$ now cost $O(\epsilon)+o(1)$ in
summed $L^1$ by averaging the grid shifts of length at most
$\epsilon+o(1)$ according to cell overlaps. Convolve with
a uniform square of diameter $\epsilon$. At fixed $\epsilon$
the rectangle estimate implies convergence to the convolved
densities in summed $L^1$ by bounded convergence on compact
sets and tightness. Spreading before convolution costs
$o(1)$ by translation continuity of the square density.
Remove the convolution by translation continuity and the
uniform shift bound above. Finally the integrated oscillation
of $\varphi_c\otimes q$ on balls of radius the cell diameter
tends to zero by dominated convergence, using the bound
$C\exp(-c'u^2)2^z\mathbf1_{z\le1}$. This holds equally for
translates and mixtures. The cell area $\theta/\sqrt v$
gives the formula.
