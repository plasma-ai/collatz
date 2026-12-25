---
name: theory/models_computation/tao_power_rate/L15047_affine_correlations_of_syracuse_densities/_proof
desc: |
  Interpolate one product from a pair of distinct first gaps.
  Compare the harmonic integral on reachable shifts with nearby
  shifts that reach equal arguments in two steps.
tags: []
sources: []
created: 2026-12-24T21:53:40Z
updated: 2026-12-24T21:53:40Z
---

# theory/models_computation/tao_power_rate/L15047_affine_correlations_of_syracuse_densities/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15047_affine_correlations_of_syracuse_densities/_index|L15047]] and write
$R$ for the limiting density. All norms below are for Haar
probability. The inputs are the three estimates on the card.

## A maximal product

At $y=(1+3x)/2$, the first-gap densities for $1$ and $1+2r$
at level $j+1$ have product $(9/4)4^{-r}U_j(x)$. The two
gaps are distinct and the image has Haar mass $1/3$. Thus
L15034 gives $\|U_j\|_{1+\epsilon}\ll4^r$ for some fixed
$\epsilon>0$. By (E3) of L13756, for every $A>0$ and $i\ge2$,
$\|R_i-R_{i-1}\|_1\ll_A i^{-A}$. Expanding the product
difference and using Cauchy-Schwarz, Haar invariance of $\phi_r$
and $\int R_i=1$ gives
$$
 \int |U_i-U_{i-1}|^{1/2}
 \le 2\|R_i-R_{i-1}\|_1^{1/2}.
$$
Put $q=1+\epsilon/2$. Interpolate the integrals of powers
$1/2$ and $1+\epsilon$ by Hölder at $q$. Since the first
estimate allows arbitrary powers, this gives
$\|U_i-U_{i-1}\|_q\ll_A 4^r i^{-A}$ for every $A$, also for
$i=1$ by increasing the constant. Summing with exponent $A+2$
proves the difference bound and gives $\|\sup_j U_j\|_q\ll4^r$.

For $t\ge4$, if the supremum exceeds $t$, one of the two maximal
densities exceeds $\sqrt t$. L13779 bounds its probability by
$O(t^{-1})$. Integrate this bound up to $4^{rq/(q-1)}$ and
the moment bound $O(4^{rq}t^{-q})$ above it. This proves the
first assertion. Also $4^{3^j}\equiv1\bmod3^{j+1}$ by cubing,
so $\int U_j=\int R_j^2$ for $r=3^j$.

## The two arguments

Set
$$
 C_j(m,b)=\int R_j(x)R_j(2^m x+b)\,dx,\qquad
 H(m,b)=\int R(x)R(2^m x+b)\,dx.
$$
Expand each factor by its first gap. Substituting $x=(1+3z)/2^g$
gives the other inverse argument $2^{m+h-g}z+b'$ and a factor
$1/3$ from the domain. Thus $C_0=1$ and $C_{j+1}=KC_j$.
This operator need not preserve constants. The law of the
infinite sum gives the same first-gap identity for $R$ almost
everywhere. Each affine substitution preserves null sets
under inverse image, so Tonelli gives $KH=H$ at every parameter
in the extended nonnegative reals.

Fatou bounds $H$ at the root by $\liminf_j \int U_j<\infty$.
Positive weights propagate finiteness to all descendants.
The first-gap formula also gives $R(y)\ge R(2y)/2$ by dropping
gap one. Hence the zero set on units is invariant up to null
sets under doubling. Doubling cycles through the units modulo
every $3^k$, since 4 has order $3^{k-1}$ there by the binomial
expansion. Conditional averages of the indicator on unit residues
are therefore constant, and converge to the indicator. The
density has mass one on units, so it is positive almost everywhere
there. Choose $\delta>0$ with $u=\Pr(R\ge\delta)>1/2$.
Both arguments preserve Haar probability, giving
$H\ge(2u-1)\delta^2$. Division by this constant gives $V$.

## Why local boundedness fails

The reachable shifts are dense for each fixed slope exponent.
Start from the nonzero root shift. While $3\mid b$, choose
$g,h$ with $m'=0$. This decreases the valuation by one.
From a unit $b$ prescribe an odd $m'$. The numerator needed for
$2^h b$ to give any prescribed $b'$ is $1-2^{m'}+3b'$, a unit.
Arbitrarily large $h$ realize every required residue modulo
$3^{k+1}$, so $g=m+h-m'$ can be positive and $b'$ is dense.
From that fiber fix any next slope and any positive gap pair
giving it. The admissible residue class of shifts maps
homeomorphically onto $\mathbb Z_3$. This gives density on
every fiber.

For fixed $m$, the shifts $b=2^{-h}-2^{m-g}$ are dense:
every ternary integer is the difference of two units, and
both powers range densely through the units. Such a shift
gives $b'=0$ for that pair. A second pair giving exponent zero
then reaches $(0,0)$. For example
$C_{j+2}(0,-3/8)\ge(3/64) C_j(0,0)$ by taking $(1,3)$
and then summing all pairs $(h+2,h)$. For any such two-step
path the positive product of its weights times $\int R_j^2$
diverges by L13779. At a fixed depth $j+2$ the function
$C_{j+2}$ in the shift is constant modulo $3^{j+2}$.
In any given open ball choose a two-step shift, then a depth
giving an arbitrarily large value there, then a reachable point
in the ball agreeing at that depth. Every $V\ge1$ with
$KV\le V$ dominates $K^{j+2}1$ there. This proves the
claim without extending $V$ outside the descendant set.
