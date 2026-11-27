---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection
desc: Exact primitive quotient geometry, finite optimal lifts and the remaining arithmetic H1 width problem.
tags: []
sources: []
created: 2026-10-26T15:02:16Z
updated: 2026-10-26T20:28:47Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/evidence/_index|evidence/]]: Exact primal-dual quotient certificates, complete root-coset enumeration, recurrence and Hankel tests, module content accounting, and formal H1 controls.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/persistence_hankel|persistence_hankel]]: Exact recurrence-overlap costs and Hankel identities locate the remaining H1 persistence and cofactor-height inputs.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/root_geometry|root_geometry]]: Near-null and double-zero identities, the refuted primitive-coset implication, and the scope of planar geometry.

***

The complete kernel is

$$
K_{n,N}=\{P\in\mathbb Z[q]:\deg P\le n,\ [Pf]_k=0\ (n<k<N)\},
\quad B=[Pf]_{\le n},\quad\theta=2/3,
$$

with $c_j=2^{E_j}-2^{E_{j-1}}$, $f=\sum c_jq^j$ and the original
integer $Y=M+1$. Set

$$
\pi_n(P)=(3^nP(\theta),3^nB(\theta)),\quad
D_n(P)=\sum_i|p_i|2^i3^{n-i}.
$$

All content is divided **after** this complete-prefix image. A local
coefficient gcd or an image slope alone is insufficient.

## Exact reduction and its scope

[[theory/g1_tower/L3184_primitive_quotient_width/_index|L3184]] proves that,
when this rational image has rank two, the supremum of

$$
\frac{2^{v_2(\pi_n(P)_1Y+\pi_n(P)_2)}
 \operatorname{odd}(\gcd(\pi_n(P)))}{D_n(P)}
$$

over nonvanishing integral rows equals the real evaluation width $b_Y$.
It also proves that the content-normalized cost of a primitive direction
is its rational quotient norm, attained by clearing a rational optimum.
Thus a costly single primitive coset does not bound all multiples.

At cofinally many rank-two levels, the unrestricted weighted supplier
can be read directly as an evaluation-width supplier. On one actual
positive integer H1 orbit,
[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195]] gives
$b_Y\le Y C_{M,\epsilon}(n+2)^\epsilon$ for every $\epsilon>0$.
Thus cofinal width of any fixed positive polynomial order would suffice
for the unrestricted supplier. A finite-prefix supplier must separately
pay its data horizon, as in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/_index|the complete current sketch]].
The required lower bound is open; the reduction is not a strictly weaker
keystone and does not prove L527.

[[theory/g1_tower/L3185_slow_formal_h1/_index|L3185]] supplies a formal
H1 word with positive divergent real trajectories and growing prefix
multiplier for which $b_Y=O_Y(\sqrt{n/\log n})$. Therefore those relaxed
premises cannot supply the estimate. They do not include realization by
one positive integer, and
[[theory/g1_tower/L3196_slow_h1_no_integer_realizer/_index|L3196 proves that this particular formal word has no such realization]].

## Finite optimization, with full certificates

Fourteen rational quotient minima and two evaluation widths are retained
in [executable evidence](evidence/_index.md). Each minimum has an integral
lift and an exact rational dual functional of coordinate magnitude at
most one. Dual membership is checked against the **full coefficient
constraint matrix**, independently of the two-row optimization method.
No optimizer output or floating-point log is accepted as a certificate.

For the prescribed shallow-burst word at $n=44,N=84$, the old primitive
$Y$-pair is $(335035089649,49139220480)$, with exact precision 96. A new
independent direction is

$$
(33351066815787343,-231585644268027904).
$$

It has its own exact precision 111, ordinary original-seed height surplus
between 53 and 54, and optimal content-normalized weighted surplus between
33 and 34. Its slope magnitude exceeds one, so its primitive form has no
integer root. Both directions have that nonvanishing property. This is a
successful finite repair of the canonical exchange's poor height, not a
counterexample to content-aware selection. The other retained new
precisions are 97 and 116. The direction search inspected a finite parity
residue; these are not extra bits granted without inspecting the prefix.

At actual seed $M=63728127$, $n=70,N=133$, three nonroot directions have
primitive precisions 194, 218 and 256, all with optimal weighted margin
between 22 and 23. The exact width has $\log_2 b_Y$ between 24 and 25,
below $\log_2(Y(t_n+1))$, which is between 32 and 33. Dyadic targets at
exponents 32, 64 and 96 retain exact power-of-two primitive evaluations.
L3184 supplies the quantitative approach to the width optimum.
At seed seven, $n=4,N=8$, the width is exactly $4128768/565421$.
Dividing full content reduces the first dyadic target's precision from
12 to 3. The original root is never discarded.

## Other links and exact failure scopes

[Root geometry](root_geometry.md) gives the near-null bound, the exact
double-zero submodule, the false primitive-coset implication and the
limited scope of a planar area calculation.
[Persistence and Hankel tests](persistence_hankel.md) retain the failed
gluing windows and the single-run determinant identity.
[Module transitions](../module_exchange.md) account for new odd content
and for the exact nonzero bit supplied by an old forced root.

The outstanding link is an arithmetic bound on the quotient width, or a
coherent degree/height saving across root replacements, using the same
integer H1 orbit. Rank, bounded image index, a finite optimum and a formal
H1 schedule do not provide it. No general ban on an H1-specific height
argument is claimed.

[[theory/g1_tower/L3187_cofinal_rank_two_returns/_index|L3187 settles cofinal rank-two occurrence]].
The [prefix-capped selection account](../prefix_selection/_index.md)
keeps finite optimization distinct from the unrestricted supremum and
retains complete whole-polygon certificates. Its actual-seed case excludes
the vanishing frontier direction explicitly; its cofinal height estimate
is still open.

## Controls and integrality

Keep $\Delta(s)=9(s-7)/4096$; under the bank substitution
$y=(s+1)/8$, it is $9(y-1)/512$, so the admissible root $s=7$ survives.
For $ax+\eta$ use $y=(a-2)x+\eta$, $\theta=2/a$ and weights
$2^ia^{n-i}$; at $a=5$ also retain $y\equiv1\pmod3$. The algebraic
quotient and transition identities transport. Actual control cycles
supply zero directions and bounded pd depths, not the missing H1
nonzero supplier. Positive monotonicity of the carry product fails for
the minus sign. Every integer ceiling evaluates at one original integer;
independent finite realizers are not an orbit.
