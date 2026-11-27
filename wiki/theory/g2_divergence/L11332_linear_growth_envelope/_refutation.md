---
name: theory/g2_divergence/L11332_linear_growth_envelope/_refutation
desc: "A complete original-source reduction to 52358 nonzero primitive local rows at the full-depth cut 12."
tags: []
sources: []
created: 2026-10-29T07:47:36Z
updated: 2026-10-29T07:47:36Z
---

# theory/g2_divergence/L11332_linear_growth_envelope/_refutation

For $n=31$ the first literal bank pair occurs at $t=8$, $X_8=91$.
Its primitive originals are $(81,49),(1,1)$, local rows $(1,-1),(8,1)$,
and qualities $256/65,16$, giving $F_8=65/512$. The actual later cut
$u=12$ has $X_{12}=155$. Both cuts have $d(X)=v_2(X+1)=2$ and full
depth 6. The first value below the unchanged original is at time 56.
The proposed linear credit is

$$F_8\frac{X_{12}}{X_8}=\frac{775}{3584}.$$

By [[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328's source-integrality product bound]],
each row of any qualifying pair has price at most

$$\left\lfloor31^2\frac{775}{3584}\right\rfloor=207.$$

Enumerate $1\leq a\leq207$, $-207\leq b\leq207$, $\gcd(a,b)=1$.
Remove the one source-zero row. There remain 52358 rows. Pull each back
through the actual affine prefix, divide its complete content and calculate
its exact original quality. The two least individual $P/Q$ values have
local rows $(5,-7),(1,-11)$, primitive originals
$(32805,31621),(2187,-2261)$, and qualities
$524288/32213,2048/139$. Their product is

$$\frac{344775739}{1073741824}>\frac{775}{3584}.$$

The pullback is projectively invertible, so distinct primitive local rows
are distinct original rays. Thus these two minima give the minimum among
independent pairs in the necessary box. Rows outside the box cannot meet
the product bound. This covers any literal representation, including all
future endpoints, because it covers all possible local rows.

The finite enumeration uses integer gcds and exact fractions, not a heuristic
price cutoff. For $0\leq\theta\leq1$, credit
$F_8(X_{12}/X_8)^\theta$ is no larger, so those policies also fail.
The orbit actually descends below 31; no divergent counterexample or failure
of a delayed renewal-or-descent alternative is asserted.
