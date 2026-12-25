---
name: theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_proof
desc: |
  Cut off the boundary term. Each fixed source eventually
  occupies its cycle or a translated segment of its ray. After
  grouping by component only omitted sources cost mass.
tags: []
sources: []
created: 2026-12-24T16:36:45Z
updated: 2026-12-24T16:36:45Z
---

# theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_proof

***

For [[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|L15020]]
use the expansion at frequency zero from the
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|proof of L14170]].
For all odd sites, including one,
$$
 M_{j+1}-M_j=\beta_{j+1}+\sum_{i=0}^j L^{j-i}\psi_i,\qquad
 \beta_{j+1}(y)=0\quad(y\le3^j).
$$
The source norms satisfy $\|\psi_i\|_1\ll_A(1+i)^{-A}$ for
every $A$, and their sum on any component $C$ is $\kappa d_C$.
These are `mass_source` and `mass_component` in
`paper/parts/p04_backward_tree/inverse_mass.tex`.
The densities sum to one by absolute convergence and the total
flux $\kappa$.

## At individual sites

The boundary vanishes after restriction. Each source $\psi_i(x)$
multiplies
$$
           \frac1w\sum_{n\le j<n+w,\ j\ge i}P_Y\delta_{S^{j-i}x}.
$$
Its norm is at most one. For each fixed $i,x$, eventually every
date occurs and every target is retained, since
$Sx+1\le(3/2)(x+1)$. By then the orbit has reached its cycle
or joined the chosen ray. A partial lap costs at most twice the
odd period divided by $w$ in first norm. A fixed shift $q$ on the
ray costs at most $2|q|/w$. Replace each vector by $\pi_C$ using
absolute summability and sum the coefficients in each component.

The operators $QL^b$ contract the first norm and $QL^b Q=QL^b$.
They annihilate the comparison atom at one. All other cycle
measures are unchanged, while two disjoint index intervals on a
ray remain disjoint. The overlap follows from the same comparison
since the negative parts have vanishing mass. Alternatively use
[[../library/subbarao_2026_two_windows_of_inverse_mass/equation_3_3|clipping at one window]].
If $\tau\to0$ and $w\tau\to\infty$, the sums of $(B-\tau)^+$
and $\min(B^+,\tau)$ tend respectively to $\kappa\delta_c$ and
$\kappa\delta_e$. Both operations are contractions, the ray atoms
are at most $\kappa/w$ and the cycle atoms are summable.

## After grouping

For $Y=3^n$ and $1\le w\le n$ put $I=\lfloor n/5\rfloor$
and $X=\lfloor(4/3)^n\rfloor-1$, $n\ge12$. Each source contributes
a fraction between zero and one to its own component. This fraction
is one for $i\le I,x\le X$ since $(3/2)^{2n}(X+1)\le3^n$.
For $y>X\ge3^I$ and $i\le I$, the periodic recursion gives
$\psi_i(y)=((L-W)\beta_i)(y)$, where $W$ weights the step from
$x$ by $3x/(3x+1)$. This includes $i=0$ since
$W\beta_0=\beta_0+\beta_1$ there. The cutoff comparison
$X\ge3^I$ follows from $(4/3)^n/3^{n/5}>2$ at $12$ and
monotonicity thereafter. Every parent exceeds $X/2$. Thus
$$
 \sum_{y>X}|\psi_i(y)|\le
 \sum_{x>X/2}\frac{2^i}{x(3x+1)}
 \le\frac{2^i}{3\lfloor X/2\rfloor}
$$
using $|\beta_i(x)|\le2^i/x$. The error is bounded by
$$
 \epsilon_n=\frac{2^{I+1}-1}{3\lfloor X/2\rfloor}
                +\sum_{i>I}\|\psi_i\|_1\ll_A n^{-A}
$$
since $2^{1/5}<4/3$. The estimate is uniform over invariant
unions, as it bounds the sum of absolute errors.

For the [[../library/subbarao_2026_two_windows_of_inverse_mass/corollary_5_1|positive mass bound]],
sum over the invariant union missing one. The sum of $B^+$
is at least $\kappa(1-\rho)-\epsilon_n$ and is nonincreasing
in $b$ by the triangle inequality for positive parts.
For $w\to\infty$ it converges to $\kappa(1-\rho)$ uniformly,
so a vanishing lower limit forces every start to reach one.
