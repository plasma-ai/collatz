---
name: theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks
desc: |
  Two consecutive blocks of a reversible walk both discover
  some of the same high vertices. At a power saving in block
  length their overlap tests a polynomial bound on peaks.
tags: []
sources: []
id: L14115
statement: |
  On [1,2J] retain each shortcut arrow x to T(x) with both
  ends inside, as an undirected edge of conductance 1/(8x).
  Use mass 1/x and hold for the remaining probability.
  With H the harmonic sum through 2J, start at stationarity
  1/(Hx). Let O_J(m) be the expected fraction of [J,2J)
  visited in both [0,m) and [m,2m). Put Q=O_J(m)(JH/m)^2.
  For fair independent factors 1/2,3/2 let B_j be their
  products from B_0=1, M=sup B_j, r=8 sum B_j and
  b=integral from 1 to 2 of E[1_(vM<2)/(vr)^2] dv.
  Every x reaches one with peak O(x^C) for some common C
  iff Q tends to b for m=floor(H J^(1-theta)) for some
  fixed 0<theta<1, iff limsup Q<2b for some such theta.
  For each such exponent there is kappa>0 so each box
  component meeting [1,J^kappa] contributes at least
  b-o(1) uniformly to Q. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814]
created: 2026-12-19T11:31:56Z
updated: 2026-12-19T11:36:25Z
---

# theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof|_proof]]: Count the high targets of each piece relative to its own
mass. Route stationary weights to low vertices to bound
the energy error in the converse.

***

**Even a temporary separation of two small vertices costs
two full contributions to the normalized overlap.** This
detects how high a path has to go to connect them.

## The walk

Use the positive shortcut $T(2x)=x$, $T(2x+1)=3x+2$.
For an integer $J\ge2$ retain the arrows with both ends
in $[1,2J]$. Give each retained arrow with tail $x$
undirected conductance $1/(8x)$, counting parallel edges
separately. From $x$ traverse each incident edge with
probability its conductance divided by $1/x$, otherwise
hold. Write $H=\sum_{x=1}^{2J}1/x$. Start the walk in
the stationary law $\pi_x=1/(Hx)$ on the whole box.

Let $O_J(m)$ be the expected fraction of the $J$ integers
in $[J,2J)$ visited in **both** blocks of positions $[0,m)$
and $[m,2m)$. Equivalently if $D_J(m)$ is the expected
fraction visited in the first block then
$O_J(m)=2D_J(m)-D_J(2m)$. Put
$$
                 t=m/(JH),\qquad Q_J(m)=O_J(m)/t^2 .
$$

Take independent factors equal to $1/2$ and $3/2$ with
equal probabilities. Let $B_j$ be the product of the first
$j$, with $B_0=1$. Set
$$
 M=\sup_{j\ge0}B_j,\qquad r=8\sum_{j\ge0} B_j,\qquad
 b=\int_1^2\mathbb E\left[\frac{[vM<2]}{(vr)^2}\right]\,dv .
$$
The mean log factor is negative, so $r$ is finite almost
surely. Also $b>0$. After sufficiently many initial halvings
the chance of ever reaching $4/3$ is less than one, by
stopping the nonnegative product martingale.

## Statement

These conditions are equivalent.

1. For some common $C$ every positive integer $x$ reaches
   one with maximum through that visit $O(x^C)$.
2. For some fixed $0<\theta<1$, with
   $m=\lfloor HJ^{1-\theta}\rfloor$, we have $Q_J(m)\to b$.
3. For some such $\theta$ we have $\limsup_J Q_J(m)<2b$.

In fact for every fixed $0<\theta<1$ there is $\kappa>0$
such that each connected piece of the box meeting
$[1,J^\kappa]$ contributes at least $b-o(1)$ to $Q_J(m)$,
uniformly in that piece. Its contribution counts only
targets in the piece, still dividing by $Jt^2$. Under
condition 1 the limit in condition 2 holds for every
sufficiently small fixed $\theta>0$.

This leaves the required upper bound open. An estimate
obtained by first keeping $t$ fixed while $J$ grows and
only then sending $t$ to zero need not control these
simultaneous limits.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the probability law on fertile heads.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
counts arrivals with prescribed low bits and supplies the
reciprocal estimates for both types of head.

## How to verify

Check the reversal at the seam of the two blocks. Compare
the stationary mass of each low piece to its own head
weights, including the multiples of three. In the upper
bound check which errors are divided by $t^2$.

## Roadmap

- [x] Identify the fixed power condition for polynomial peaks.
- [ ] Bound the overlap on the original graph without assuming
  a height bound on the paths to one.
