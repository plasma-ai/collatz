---
name: theory/g1_tower/L3962_area_positive_root_barrier/_proof
desc: "An area-only bound cannot both beat the dyadic scale and exclude all positive roots."
tags: []
sources: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:40:00Z
---

# theory/g1_tower/L3962_area_positive_root_barrier/_proof

***

The minimum defining $k$ exists: $h$ is continuous and
$h(1,-x)\ge1+x\to\infty$. A primitive integer pair with a positive
integer root $M$ has $|A|=1$ and $B=-AM$, hence cost at least $k$.

Let $K=\{h\le1\}$. Since $h\ge\ell_1$, it lies in $|A+B|\le1$.
Use coordinates $u=A+B$, $v=A$, whose Jacobian has absolute value one.
The central section $u=0$ has length $2/h(1,-1)$. Every parallel
section has at most that length: if its endpoints are $(u,v_1)$ and
$(u,v_2)$, central symmetry and convexity put
$(0,(v_1-v_2)/2)$ and its negative in the central section.
Integrating over $-1\le u\le1$ yields

$$
a\le\frac4{h(1,-1)},\qquad k\le h(1,-1),\qquad ak\le4.
$$

It follows that $R^2=4Q/a\ge Qk$. If $R<k$, then $R^2>QR$, so
$R>Q$. This contradicts $R<Q$. This last implication uses only the
displayed estimate, not any unproved statement about shortest vectors.
An actual arithmetic short vector can be much better than the area
bound or have a root excluded by other information; those routes are
outside this obstruction.
