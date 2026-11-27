---
name: theory/g0_cycles/L10340_linear_run_energy_sum/_proof
desc: "Only constant fixed weights cancel the ascent lengths in cyclic three-run inequalities; adding exact junctions cannot cancel their explicit source-logarithm budget."
tags: []
sources: []
created: 2026-10-29T20:32:00Z
updated: 2026-10-29T20:32:00Z
---

# theory/g0_cycles/L10340_linear_run_energy_sum/_proof

***

## Fixed linear combinations

The coefficient of $a_j$ is
$\lambda(w_{j-1}+w_{j-2}-2w_j)$. At a largest $w_j$, its vanishing
forces both predecessor weights to equal that maximum. Propagating
around the finite cycle makes every weight equal. Constant weights
conversely cancel all $a_j$. The inequality becomes
$-2w\sum_jx_j\le0$, already implied by $x_j\ge0$.
If an unavailable triple must have zero weight, all weights must
therefore be zero for this cancellation.

For the second assertion, every linear combination of differences
$x_{i+1}-x_i$ has coefficient sum zero. A nonzero nonnegative
combination of the displayed $R_i$ has coefficient sum
$-2\sum_iw_i<0$. Adding nonnegative multiples of $-x_i$ only
decreases that total. Its coefficient vector cannot be zero.

## The precise arithmetic application

For a cyclic list of positive ascent lengths separated by single
descents, set $x_i=\log v_i$ and $\lambda=\log(3/2)$.
The three-ascent real inequalities have the form $R_i\le0$.
The exact literal-unit run junctions are

$$
x_{i+1}-x_i=(a_i+1)\log3-(a_{i+1}+e_i)\log2+\eta_i,
\qquad
\eta_i=\log\!\left(1+\frac{2^{e_i-1}-1}{3^{a_i+1}v_i}\right)>0.
$$

In the specified formal calculation the $\eta_i$ remain nonlinear
correction terms. Re-expanding them introduces other source functions
and is outside the statement. Weights depending on source values,
nonlinear cut functions and extra integer congruences are likewise
not classified. One can retain a source coefficient at a chosen
record and use its size bound; the theorem only prevents free
cancellation of every such explicit coefficient.

## Controls and roadmap

This is a coefficient theorem, independent of multiplier or sign.
It asserts no orbit exclusion, so its validity on control maps does
not prove too much. Using the literal junction as an inequality would
require its actual sign and constants; those change with the map.

[[theory/g0_cycles/L10337_window_repeat_energy_supplier/_index|The rational energy witness]]
shows that the tested real inequalities, even with low actual sources,
do not provide the missing arbitrary-run propagation. An ordinary
integer repair may use more structure and remains open. The algebra
above is its own full proof and has no computational or unproved
cycle premise.
