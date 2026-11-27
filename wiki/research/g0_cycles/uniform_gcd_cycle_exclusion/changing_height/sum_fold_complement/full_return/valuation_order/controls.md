---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/controls
desc: "Changed-forcing equations, actual cycle controls, and the ordinary-sum integrality boundary."
tags: []
sources: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/controls

***

For odd multiplier $p$ and forcing $f\in\{-1,1\}$ the natural
oriented equations become

$$2^\alpha S'=pS+f(B+1),\qquad
2^\alpha W'=\varepsilon(pW-f(B-1)).$$

Thus the positive-forcing crossing interval is $0<pv<d$, and the
negative-state magnitude map is $Y\mapsto\operatorname{oddpart}(pY+d)$.
For $p=5,H=3,d=7$, seed $1$ has successive magnitudes

$$1,3,11,31,81,103,261,$$

and $5\cdot261+7=2^5\cdot41$. The high output is larger than its
seed and eligible. This is an actual seed-reachable failure of the
changed-multiplier valuation mechanism. Also the $3<4$ comparison
in the uniform reference proof fails with multiplier five.
For $f=-1$, the seed sign and ordinary-sum forcing change; the same
positive-seed and positive-conductor argument is not transported intact.

The literal controls and their primitive totals are:

| Map | Cycle start | Primitive $(K,A)$ |
| --- | --- | --- |
| $3x-1$ | $5$ | $(2,3)$ |
| $3x-1$ | $17$ | $(7,11)$ |
| $5x+1$ | $1$ | $(2,5)$ |
| $5x+1$ | $13$ | $(3,7)$ |
| $5x+1$ | $17$ | $(3,7)$ |
| $3x+1$ | $-1$ | $(1,1)$ |
| $3x+1$ | $-5$ | $(2,3)$ |
| $3x+1$ | $-17$ | $(7,11)$ |

All these totals are coprime. Consequently an even-even-only source
argument passes these literal controls **vacuously**. The separate
multiplier-five seed witness tests the local mechanism; it does not
repair the missing bridge to coprime primitive sources. Negative plus
cycles also fail the source positivity hypothesis.

The local ordinary transition $(213,35)\mapsto(5,53)$ at $H=3$
has $W=-67\mapsto13$, valuation $4$, and a large output.
It remains valid because $67\notin S(7)$.
Likewise the eligible exponent-$38$ local lift in L2015 at denominator
$616318177$ is not seed-reachable, by L2331's complete bound $17$.

An abstract seed walk supplies only the difference coordinate. The
ordinary-source theorem requires the full sum conductor, both $S$ and
the un-oriented difference $U$, every inverse phase, and the original
primitive rank. Rational positivity and a closed difference walk do
not provide them. If U or SD fails, the surviving ordinary-sum problem
is to exclude **all** ordinary lifts through its surviving large events,
not merely to find one inadmissible lift or one contracting finite graph.
