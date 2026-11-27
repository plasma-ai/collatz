---
name: research/spine_potential/fixed_source_phase_discrepancy/carry_lift
desc: "The exact carry shadow gives scale persistence but neither scalar branch uniqueness nor an autonomous parity map on the solenoid."
tags: []
sources: []
created: 2026-10-27T08:41:12Z
updated: 2026-10-27T08:41:12Z
---

# research/spine_potential/fixed_source_phase_discrepancy/carry_lift

***

This analysis retains auxiliary arithmetic of the
[[research/spine_potential/fixed_source_phase_discrepancy/_index|fixed-source phase construction]].
The infinite conclusions below use the author-recorded
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 bridge and its L6000 carry premise]].
They provide no independent verification of those inputs.
The infinite shadow itself is also recorded in
[[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_proof|L876's proof]];
the purpose here is to test its proposed rounding and scalar-decoupling uses.

## Shadow and dual even carry

Write $x_u=\lambda_u(m+c_u)$ with $c_u=B_u/3^{o_u}$.
For a hypothetical $\sigma(m)=\infty$, the stated premises give
$\lambda_u\to\infty$ and $c_\infty<\infty$. Then

$$
\gamma=m+c_\infty,\qquad
\psi_u=\lambda_u(c_\infty-c_u),\qquad
x_u+\psi_u=\gamma\lambda_u.
$$

The shadow follows $(3\psi-1)/2$ at an actual odd input and $\psi/2$
at an actual even input. If the future odd offsets are $j_0<j_1<\cdots$,

$$
\psi_u=\sum_{r\ge0}\frac{2^{j_r}}{3^{r+1}}\ge1.
$$

There are infinitely many odd inputs, since repeated halving cannot remain
an ordinary positive integer forever. Equality would require every future
input odd. That would force $x_u+1$ divisible by every power of two,
also impossible. Thus $\psi_u>1$.

For $z_u=\psi_u-1$, the exact dynamics are
$z_{u+1}=3z_u/2$ on odd inputs and $(z_u-1)/2$ on even inputs.
Summing the normalized increments gives

$$
c_H=1-\lambda_H^{-1}
       +\sum_{\substack{v<H\\x_v\ {\rm even}}}\lambda_v^{-1},
\qquad
z_u=\sum_{\substack{v\ge u\\x_v\ {\rm even}}}
          \frac{\lambda_u}{\lambda_v}>0.
$$

The shifted integer $y_u=x_u+1$ evolves by $3y/2$ at even $y$ and
$(y+1)/2$ at odd $y$. The ratio $z_u/y_u$ is unchanged in the first
case and strictly decreases in the second. Its decrease may have a finite
sum and limit zero, so this alone is no contradiction.

## Exact finite obstructions

The rounding $x_u=\lfloor\gamma\lambda_u\rfloor$ is incompatible with
$\psi_u>1$. The modified rounding
$x_u=\lfloor\gamma\lambda_u-1\rfloor$ would require $\psi_u<2$.
A coefficient ladder does not prove that bound.
Append a minimal all-odd real tail to a finite prefix by setting
$\psi_H=1$ and $\gamma_H^*=m+c_H+1/\lambda_H$. All earlier
$\psi_u$ are then lower bounds for any infinite shadow extending that
prefix. At $(m,H)=(27,58),(31,55),(10087,104)$, the exact values of
$\psi_0$ exceed two; their decimal renderings are approximately
$3.08508,2.84572,5.25818$. Time zero is a coefficient ladder over
each finite window. These refute the finite-prefix rounding inference,
not a statement whose hypotheses already require infinite survival.

One real shadow also fails to determine the branch word. At
$\psi_0=5/3$, either of the prefixes

$$
110:\quad 5/3,\ 2,\ 5/2,\ 5/4,
\qquad
1110:\quad 5/3,\ 2,\ 5/2,\ 13/4,\ 13/8
$$

is possible. Thereafter choose the odd branch if $\psi<2$, otherwise
the even branch. The eventual shadow stays in $[1,5/2]$.
After an even step it is in $[1,5/4]$, so at least four odd steps
precede the next even step; that block multiplies the coefficient by at
least $81/32$. The initial block after $13/8$ has multiplier $9/8$.
Both full words therefore have positive prefixes and coefficients tending
to infinity. The bounded terminal remainder in
$c_u+\psi_u/\lambda_u=5/3$ proves that both real carries equal $5/3$.

Their source residues are different: their first disagreement occurs
at the fourth input. The positive short realizers 3 and 7 fail to
continue the respective words at time 3, state 4, and time 5, state 20.
The real construction is not a positive integer orbit. The open input is
exclusion of a fixed positive integer in its expanding joint fiber.

On $(\mathbb R\times\mathbb Q_2)/\mathbb Z[1/2]$, the class of
$(\psi_u,-x_u)$ is $\lambda_u(\gamma,0)$. This class identity does not
define the parity branch on the quotient. The representatives
$(4/3,-9)$ and $(7/3,-8)$ have the same class $(31/3,0)$,
but parity-selected images have classes $(31/2,0)$ and $(31/6,0)$.
Their difference has nonzero real coordinate and zero second coordinate,
so is not a diagonal element. A representative must be retained.
Likewise a limiting two-branch balance
$\nu=(3/2)_*\nu_{\rm odd}+(1/2)_*\nu_{\rm even}$
does not give separate invariance under both maps.

## Cofinal scales and decoupling

Let $\Sigma=\{m\ge1:\sigma(m)=\infty\}$. On a hypothetical survivor,
successive future minima $u_i$ of $\lambda_u$ exist because
$\lambda_u\to\infty$ and all values are distinct.
Each $x_{u_i}$ is itself in $\Sigma$, and the step at $u_i$ must be odd.
Hence

$$
1<\frac{\lambda_{u_{i+1}}}{\lambda_{u_i}}\le\frac32,\qquad
\frac{x_{u_{i+1}}}{x_{u_i}}
=\frac{\lambda_{u_{i+1}}}{\lambda_{u_i}}\,
  \frac{m+c_{u_{i+1}}}{m+c_{u_i}}\le\frac32+o(1).
$$

The endpoints are increasing unbounded ordinary integers. For any
$c>3/2$, their first crossing of a sufficiently large $X$ lies in
$(X,cX]$. Thus nonempty $\Sigma$ meets every such interval, and cofinally
many empty dyadic bands would force $\Sigma=\varnothing$.
This is a consumer, with no supplier of the empty bands.
Absolute windows $1<\lambda_u<2$ occur only finitely often and cannot
provide them. Reanchoring at future minima supplies coefficients in
$(1,3/2]$, but no convergence to one along selected rational approximants.

The elementary fixed-multiplier decoupling also does not transport.
If $Y=g+r$, $0\le r<1/2$, requiring
$\{(3/2)Y\}<1/2$ forces $r<1/3$ for even $g$ and $r\ge1/3$
for odd $g$. The integer part becomes $\lceil3g/2\rceil$, while
$2r$ follows multiplication by $3/2$ modulo one. The Collatz shadow has
an even slope $1/2$, unchanged by affine conjugacy, and overlapping real
branch domains as the two words above show. No fixed-multiplier spread
theorem is consumed as a premise for this variable-branch system.
