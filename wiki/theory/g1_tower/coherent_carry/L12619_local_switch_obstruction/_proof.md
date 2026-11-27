---
name: theory/g1_tower/coherent_carry/L12619_local_switch_obstruction/_proof
desc: Depth-weighted complete-word defect switches on late pd triples have quadratic cost and primitive determinant one.
tags: []
sources: []
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:24:49Z
---

# theory/g1_tower/coherent_carry/L12619_local_switch_obstruction/_proof

***

Let $x,y,z$ be the first three heads. Their depths are
$d,d+1,d+2$ and their complete intervening words have one zero
each. Since $y+1=2^{d+1}u'$ with $u'$ odd,
$$
F_d(y)=2^d\bigl(2(3^d-2^{d+1})u'+1\bigr).
$$
Thus $v_2F_d(y)=d$. Applying the same calculation at $z$ gives
$v_2F_{d+1}(z)=d+1$.
The exact transport
$2^{d+2}F_{d+1}(z)=3^{d+1}F_{d+1}(y)$ gives
$v_2F_{d+1}(y)=2d+3$. Therefore
$$
P_{d+1}(y)-P_d(y)
=\frac{d+1}{2}(2d+3)-\frac{d^2}{2}
=\frac{d^2+5d+3}{2}.
$$
The preceding block has $d+1$ clocks. For $d\ge3$ all
displayed defects are positive. Their coefficient ratios
also give $0<F_{d+1}(y)/F_d(y)<5$, so charging that logarithm
with a fixed coefficient would not remove the obstruction.

Writing $F_i=\alpha_i z+A_i$, direct expansion gives
$\alpha_d A_{d+1}-\alpha_{d+1}A_d=-6^d$.
Its primitive part outside 2 and 3 is one, whose logarithm
is zero. The ratio of the switch to $d+1$ tends to infinity,
contradicting every proposed constant $C$.

[[theory/g1_tower/coherent_carry/L12617_late_pd_completion/_index|L12617]]
ensures these are actual convergent integer cells, with their
true pd heads later than the original bitlength. Their source
height varies with $d$. This proof gives no contradiction to
a cumulative original-source allowance and no uniform assertion
about the entry multiplier for this entire family.
