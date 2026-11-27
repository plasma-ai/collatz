---
name: theory/g1_tower/L3197_weighted_kernel_circuits/_proof
desc: Support-minimal kernel vectors describe the entire weighted-l1 section and its projected quotient polygon.
tags: []
sources: []
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T20:10:00Z
---

# theory/g1_tower/L3197_weighted_kernel_circuits/_proof

***

An extreme point of the section must lie on the weighted-l1 sphere;
an interior point can move in either direction of a nonzero kernel vector.
Suppose the kernel supported on the support of a boundary point $p$
has dimension at least two. It contains a nonzero vector $v$ with
$\sum_i w_i\operatorname{sign}(p_i)v_i=0$.
For small $\delta>0$, the points $p\pm\delta v$ retain the signs of
$p$ and remain on the sphere. Thus $p$ is not extreme.

A supported kernel has dimension one exactly when its nonzero vector
has minimal support. A smaller supported dependence would give a second
independent vector; two independent vectors on one support can cancel
a coordinate and give a smaller supported dependence.

For such a circuit, choose the supporting functional with coefficient
$w_i\operatorname{sign}(p_i)$ on its support and zero off that support.
Equality on the weighted-l1 ball forces all coordinates outside the
support to vanish and all remaining signs to agree. Intersecting with the kernel and
the normalization hyperplane leaves a single point, which is therefore
extreme. There are only finitely many supports. The ball is their
normalized convex hull, and linear projection preserves a convex hull.

For the carry kernel, $A$ consists of all coefficient constraints
$[Pf]_j=0$ for $n<j<N$, the weights are $2^i3^{n-i}$, and $F$ is
the complete original-prefix affine image. Contiguous square Hankel
cofactors select only some supports. Noncontiguous circuits, and their
projected combinations, remain available. This is an exact description
of the optimization domain, not a lower or upper height estimate for
the desired congruence direction. It does not distinguish the sign or
multiplier controls by itself.
