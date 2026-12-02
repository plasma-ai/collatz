---
name: research/basin_section_rigidity/quotient_failure
desc: Fair pair absorption yields a one-dimensional section quotient for both signs, while exact control errors show that quotient closure is not faithful.
tags: []
sources: []
created: 2026-10-26T06:45:18Z
updated: 2026-12-02T17:47:14Z
---

# research/basin_section_rigidity/quotient_failure

***

## Imported fair-pair interface

For adjacent Haar 2-adic starts, let $X_t,Y_t$ be their shortcut endpoints
and $A_t,B_t$ their odd counts. Put $d=A_t-B_t$ and

$$I=X_t-3^dY_t\ (d\geq0),\qquad
I=3^{-d}X_t-Y_t\ (d<0).$$

On each length-$t$ input cylinder, the unused common input has odd
coefficients in both endpoints and cancels in $I$. Its next fair bit flips
both endpoint parities, producing exactly the primitive-pair transitions
of [[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]].
The initial state is $(0,-1)$; absorption at $(0,0)$ means equal odd
counts and identical affine endpoints. Multiplication by 3 and translation
by 1 preserve Haar measure, so the same interface applies to starts
$3m+1,3m+2$.

L1000 supplies almost-sure absorption, with tail
$O((\log H/H)^\alpha)$ for each $\alpha<1/2$, at author tier 0.
The interface is re-derived above; its theorem is not independently
reverified here. It holds for both signs. The multiplier-5 case is not
supplied by the same contraction estimate.

## The quotient and its exact kernel

Let $Z_0$ be the rational vector space of sequences whose support has
natural density zero. It is stable under every fixed affine section:
the number of exceptional values $mn+r$ below $mN+r$ is $o(N)$.

For any exact invariant $f$ of either multiplier-3 sign, the adjacent
disagreement set is disjoint from every certified coalescence cylinder.
At finite depth $H$, the complement of those cylinders is periodic and
has density equal to the fair survival probability. Taking upper natural
density first and then $H\to\infty$ proves

$$\{n:f(n+1)\ne f(n)\}\text{ has density zero}.$$

Fixed translates of $f$ therefore agree modulo $Z_0$. Doubling gives
$C_{2,0}f=f$, and the adjacent comparison gives $C_{2,1}f=f$ modulo
$Z_0$. The native odd identity yields the same conclusion for one ternary
section, and bounded translations give it for all three. Since $Z_0$ is
stable under sections, the exact joint span $V$ satisfies

$$\dim_{\mathbb Q} V/(V\cap Z_0)\leq1.$$

This conclusion is conditional on L1000 at its stated standing and applies
to both signs. It retains no control over an individual exceptional index.

For the $3x-1$ basin of 5, the exact section difference
$f(3n+1)-f(3n+2)$ is nonzero at $n=1$. For the basin of 17 it is nonzero
at $n=5$. Both differences lie in $V\cap Z_0$. Both exact spans are
infinite, by the simultaneous-base consumer and
[[theory/models_computation/L5052_periodic_affine_invariant_conductor/_index|L5052]],
since their indicators are nonzero and vanish at 1.

Thus lifting this quotient's closure to exact closure is false in the
common two-sign framework. A plus-specific injectivity theorem would
still imply the whole target and is not supplied. The
[[research/basin_section_rigidity/_index|exact section route]] therefore
keeps this as a failed repair, not a replacement density endpoint or a
Fredholm argument.

Density zero also gives no limit along the scales $2^h$.
[[research/basin_section_rigidity/harmonic_criterion|The page on the harmonic criterion states the summability that gives one, and what then follows for the map $3x+1$]].
