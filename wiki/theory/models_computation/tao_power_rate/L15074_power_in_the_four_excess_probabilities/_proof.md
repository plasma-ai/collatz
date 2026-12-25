---
name: theory/models_computation/tao_power_rate/L15074_power_in_the_four_excess_probabilities/_proof
desc: |
  Cut at the first maximum of the penalized log
  inverse multiplier. Two offset intervals at each
  cut give disjoint groups with separated phases.
tags: []
sources: []
created: 2026-12-25T01:26:07Z
updated: 2026-12-25T01:26:07Z
---

# theory/models_computation/tao_power_rate/L15074_power_in_the_four_excess_probabilities/_proof

***

For [[theory/models_computation/tao_power_rate/L15074_power_in_the_four_excess_probabilities/_index|L15074]]
## The cost of two shifts

By L15065 and L15066 the fair part has mass $1-R$
with probabilities $1/2,2/3,1/4,22/63$ respectively.
The late part has mass $R$. The standard component gives
$1/2,1/2,0,0$. On nonstandard cycles the odd fraction
$p\ge\log_{22/7}2>3/5$ since their odd sites are at
least seven. An odd step ends at two modulo three, and
consecutive odd steps start at three modulo four and
end at eight modulo nine. Their frequency is at least
$2p-1$. Thus every one of the four late frequencies on
such cycles exceeds its baseline $1/2,1/2,1/6,1/6$ by
an absolute positive amount.

Take a subsequence for the phase limits on each escaping
component. Write $\lambda=1/\theta$. The limiting
densities $0\le q\le1$ have masses at least
$h=\lambda,\lambda,2\lambda-1,2\lambda-1$ respectively.
Indeed use the same implications with the prefix bound
$J_l\ge\lambda l-O_C(1)$ and partial summation as in L15065.
For $B(u)=(\ln3)3^{\{u\}}/2$ put
$$
 E(s)=\int_0^1 q(u-s)B(u)\,du-\int_0^h B(u)\,du .
$$
The second integral is the corresponding baseline.
As in L13815 subtract $B(h)$ from the kernel to bound
$E(s)$ below by the integral of
$(q(u-s)-\mathbf1_{u<h})(B(u)-B(h))\ge0$.
For $0<d\le1/10$ compare $E(s+d)$ at $u$ with $E(s)$ at
$1+u-d$ for $0<u<d$. The costs are at least an absolute
constant times $1-q(u-s-d)$ and $q(u-s-d)$, respectively.
Hence $E(s+d)+E(s)\gg d$.

## Disjoint starts

Let $D_\infty(x)$ be the product of the odd correction
factors $3y/(3y+1)$ on the path. At a site $z$ prime
to three in the component, take strict arrivals as in
`strict_bands_rows` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
At time $t$ of arrival let $U=z-3^{J_t}2^{-t}x$.
Use $U\in(0,\epsilon/2)$ and $U\in(\epsilon,1/16)$.
Each group has density $\gg1/z$ by `strict_bands_measure`
and `strict_size_law`. Indeed the limiting row measure
has mass $\gg u$ on $(0,u)$ for $u\le1/4$, and mass
$O(u(1+\log_2(1/u)))$ on $[0,u]$. Choose $\epsilon$
a small absolute constant. The limiting density adds
the factor $1/(\ln(2)\gamma(z-U))$.

The shift $s=\log_3 D_\infty(x)$ is
$\log_3 D_\infty(z)+\log_3(1-U/z)$ modulo one.
Different groups give separations between $c/z$ and
$1/10$. On one whole group $E(s)\gg1/z$. Translation
continuity makes $E$ continuous, so the empirical
phase average on the component, divided by the cutoff,
is $\gg1/z^2$ by `odd_component_law`. Taking $z=T(\min C)$
gives the last term in the bound, since $\min C$ is odd.

Use $a,D_i$ of L15073. On every escaping path $D_i$
tends to minus infinity by the bounded reciprocal sum.
Let $\mathcal Z$ be the escaping sites prime to three
with $D_i(z)\le0$ forever. Each strict arrival at such a
$z$ attains its first global maximum of $D_i$ there,
since the inverse multiplier on each suffix of length
$l$ is at least the ratio of initial to final site,
strictly above $2^{l/16}$. Therefore the groups for
different such sites are disjoint. Add their contributions
in the empirical averages for finitely many sites before
passing to limits, then increase the finite set. This
gives a lower bound proportional to $\sum_{\mathcal Z}1/z^2$.

By L15073 each octave $[Z,2Z)$ has $O(Z^{1-g})$ possible
sites at the first maximum. Multiples of three receive
only starts $2^jz$ and account for $O(X^{1-g})$ in total.
The record estimate therefore gives
$$
 \delta_e\ll\sum_{\mathcal Z}1/z
         \ll Y\sum_{\mathcal Z}1/z^2+Y^{-g}.
$$
Take $Y$ a sufficiently large constant times
$\delta_e^{-1/g}$ if $\delta_e>0$. Average this bound
with the one from the least site. Finally use the phase
formula of L15065 with factor $R$.

## Combined test

L13815 §4 uses only the late profiles. Two successive
residues one modulo three are impossible after the first
odd step. Two successive twos force eight modulo nine.
The same argument gives a lower bound $1/2$ for the
combined integral on escape for each shift. On extra
cycles the combined frequency is at least $5p/2-1>1/2$.
Using the late mass $R$ instead of $1/2$ proves the claim.
