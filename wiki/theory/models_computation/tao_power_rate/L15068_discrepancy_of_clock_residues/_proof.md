---
name: theory/models_computation/tao_power_rate/L15068_discrepancy_of_clock_residues/_proof
desc: |
  Spread over the original grid and group by cosets. The
  phase law for a finite set is singular. The law of the
  limiting overshoot has no real Fourier zeros.
tags: []
sources: []
created: 2026-12-25T00:57:48Z
updated: 2026-12-25T00:57:48Z
---

# theory/models_computation/tao_power_rate/L15068_discrepancy_of_clock_residues/_proof

***

For [[theory/models_computation/tao_power_rate/L15068_discrepancy_of_clock_residues/_index|L15068]]
## Projection and sufficiency

Spread the atoms over the cells of $D_v\mathbb Z^2$ as in
L15067. On the torus each coset gives one cell of area
$|E|/|G|$. Periodizing does not increase $L^1$ errors.
Compare with uniform densities of masses $p_y$ or with
their sum after discarding the site. This proves both
formulas. At a growing threshold the individual $f_y$
are translates of one density.

The shortest nonzero length in the dual of $L$ equals
$\ell$. When it tends to infinity, $L$ has cells of
diameter tending to zero by the planar basis argument in
L15067. Riemann sums on all translates approximate the
integral uniformly, by the same integrated oscillation
bound for $\varphi_c\otimes q$. Hence the errors vanish.

## The two limits after discarding the site

In $L^1$ the mixture $\sum_y p_y f_y$ approaches
$\varphi_c\otimes(q*\nu)$ for a probability measure $\nu$.
In the fixed case the masses have limits. Every site of
positive limiting mass is prime to three, since only
$2^i y$ can hit a multiple of three. Its closed set of
corrections has length zero by `arrival_support`. Passing
to $B$ on this compact subset of $[D_*,1]$ preserves
nullity, so $\nu$ is carried by a compact null set.

At a growing threshold the limiting law of $\log_2(R/Y)$
has density $\Pr(H>z)/\gamma$ on $[0,1]$, with
$H=(\inf_{n\ge1} S_n)_+$ for the fair walk $S_n$ of L15067.
Indeed by L14159 and `entrance_walk`, smooth tests converge
to the limit for the overshoot over $h+\log_2 U$ as
$h\to\infty$, with $U$ independent uniform on $(0,1)$.
Average over $0<h<B$. Dropping the shift costs $O(1/B)$
for a bounded test. Let $M_n=\max_{0\le i\le n}S_i$.
The expected absolute difference of $M_{\lfloor B/\gamma\rfloor}$
from $B$ is $o(B)$ by the strong law and bounded increments.
Integrating over $(M_{n-1},M_n]$ integrates the test over
$[0,M_n-M_{n-1}]$. By reversal this length has law
$(\min_{1\le i\le n} S_i)_+$. Bounded convergence and
averaging give the density, including $\mathbb EH=\gamma$.
Immediate stops are negligible. Translation continuity of
$q$ gives $L^1$ convergence after convolution.

The overshoot transform at real $\eta\ne0$ is
$(\mathbb E e^{2\pi i\eta H}-1)/(2\pi i\eta\gamma)$.
Both $1$ and $2-\theta$ occur with positive probability
for $H$. Take one even step, or one even followed by one
odd, then stay above that level. Positive drift gives
positive survival probability after a long enough run of
even steps. Irrationality makes the transform nonzero.

## A bounded dual vector

If $\ell$ stays bounded along a subsequence, choose nonzero
dual vectors converging to $(\xi,\eta)$, possibly zero.
At each fixed positive integer multiple $k$ of those vectors,
the modulus of the Fourier coefficient tends to
$$
 e^{-2\pi^2c^2 k^2\xi^2}
 \frac{\ln 2}{|\ln 2+2\pi i k\eta|}\,
 |\widehat\nu(k\eta)|.
$$
The corresponding uniform coefficient vanishes, so the
discrepancy bounds the modulus. For $\eta=0$ or for the
growing interval choose $k=1$. Otherwise the image of
$\nu$ by $z\mapsto\eta z\bmod1$ is singular and cannot be
uniform. Some positive integer multiple detects it. The
site retained error is at least the error without site.
