---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/periodic_limits
title: "The period-nine threshold and its polynomial repair"
desc: "The sparse Gaussian sufficient estimate fails beyond period nine; its failure leaves a paid polynomial family available on tested period-ten inputs."
tags: []
sources: []
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T01:40:00Z
---

# The period-nine threshold and its polynomial repair

***

Use the explicit family and full prices of
[[theory/models_computation/burst_compression/L4475_periodic_binary_ramp_windows/_index|the periodic-window theorem]]. At a proportional anchor
$M=\alpha n$, its sufficient leading margin is

$$-(\lambda-3/2)\alpha^2+3\alpha+3/2-(\lambda+3/2)r,
\qquad\lambda=\log_2 3.$$

Even optimizing this estimate over real $\alpha$ gives only

$$\frac9{4(\lambda-3/2)}+\frac32-(\lambda+3/2)r.$$

This is negative for every $r\ge10$: $3^{12}>2^{19}$ gives
$\lambda>19/12$, so at $r=10$ it is smaller than
$27+3/2-(37/12)10<0$. This refutes the proposed extension by this
**uniform sufficient estimate**. It is not a universal impossibility theorem
for all period-ten forms or for a sharper estimate on a special period word.

The exact periodic word $1010010100$, with the deterministic nonperiodic
prefix specified by the checker, has fully primitive gains $34,-38,-191$
bits at $n=4,8,12$. These values include every evaluated gcd. Thus content
division does not repair the sparse Gaussian family at the last two orders.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/_index|polynomial coefficient-kernel repair]] on the fixed
period-ten infinite word has positive complete margins at $n=4,6,8$.
Those are different arithmetic families, and the diagnostic prefixes are
specified separately; no finite example supplies an infinite ordinary source.

For multiplier five put $q=8/25$, $z=128/3125$. The Gaussian local equations,
cone and exact coefficient valuations hold with $5$ in place of $3$.
The leading margin replaces $\lambda$ by $\log_2 5$. At $\alpha=18$
it is negative for all $r\ge1$. Even its optimized value is negative for
$r\ge2$; the optimized period-one value can be positive, so that stronger
negative assertion must not be made. The exact period-three word $001$,
$n=4$ control has raw margin below $-3765$ bits and primitive gain $-3671$.
It yields no quinary exclusion.

The sign reflection changes the proposed integer to $1-b_0$ and is compatible
with the restricted theorem. The native $3x-1$ and $5x+1$ cycles are retained
in the evidence; their bounded periodic run schedules are outside the growing
binary-ramp hypothesis. The ordinary-integer contradiction is the final size
versus divisibility step, not any claim of formal word impossibility.

The default exact checker verifies every binary period word of lengths one
through ten at $n=2$ ($2046$ cases), one deterministic word at each of periods
$2,3,6,9,10$ and orders $4,8,12$ ($15$ cases), and the quinary control.
For each it reconstructs all local zero equations, exact coefficient valuations,
the full denominator, the real cone, the margin expansion, every evaluated
gcd, and a finite remainder with a certified infinite-tail bound. These
$2062$ finite checks support the formulas; the cofinal assertion is proved
by the argument of L4475.
