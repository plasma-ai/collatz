---
name: theory/models_computation/L9557_separable_deficit_cost/_proof
desc: "Separately maximizing positive component deficits has a linear cost in the interval size at every fixed lag."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# theory/models_computation/L9557_separable_deficit_cost/_proof

***

Fix $n\ge\max(1,b)$ and apply the uniform family of
[[theory/models_computation/L9556_retained_unary_grafts/_index|L9556]].
For each of at least $cY$ distinct larger components let $M$ be the
largest old height. At $m=M+1$ the old restricted image is empty.
L9556 gives $H_C(2Y)-m\ge n+3$.

The longest-path inequality from
[[theory/models_computation/L9548_escaping_image_depth/_index|L9548's
height identity]] gives at least $H_C-(m+b)\ge n+3-b\ge3$
vertices in the new component image at time $m+b$. Thus that component
contributes at least three to $K_b(Y)$; sum over the $cY$ distinct
components and decrease the positive constant if needed.

For comparison, if $A_m$ counts old image vertices that cease escaping
below $2Y$, the exact signed identity is

$$N_{m+b}(2Y)-N_m(Y)=\sum_C D_C(m)-A_m.$$

It follows by partitioning retained old vertices among their actual new
components and putting every lost old component in $A_m$. Moving the
positive part or the separate time maxima inside this sum discards credits.
The linear lower bound concerns $\sum_C\max_m(D_C(m))_+$ only. It
does not refute the signed cumulative budget in
[[theory/models_computation/L9558_dyadic_deficit_budget/_index|L9558]],
nor establish a linear lower bound on $\max_m\sum_C(D_C(m))_+$.
