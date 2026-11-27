---
name: theory/g1_tower/L3229_paid_image_contraction/_proof
desc: "Full rational clearing, primitive source pairs and exact polyhedral norm comparison."
tags: []
sources: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:20:00Z
---

# theory/g1_tower/L3229_paid_image_contraction/_proof

***

Since evaluation is an isomorphism, every original pair $z$ has a
unique rational coefficient lift $b(z)$. If $L$ clears its coefficient
denominators then $E(Lb(z))=Lz$. For primitive integer $z$ the full
image gcd is exactly $L$. Homogeneity of the norm gives the stated
primitive charge. $L$ need not be odd: all actual source precision
must be measured after dividing this full content.

For the cofinal assertion, $|\det Z_n|=2^{H_n}$. The vectors
$Z_n(1,0)$ and $Z_n(1,1)$ have odd first coordinate and are independent.
They are primitive in $\mathbb Z^2$: an odd prime dividing both
coordinates would, by invertibility of $Z_n$ modulo that prime, divide
both coordinates of $(1,0)$ or $(1,1)$; two cannot divide the odd first
coordinate.

Suppose now $\rho=M\in\mathbb Z$. At most one of the two independent
forms vanishes at $M$. For the nonzero form at each $n$, with
$C_M=\max(1,|M|)$, the original integer ceiling gives

$$
2^{H_n}\le |AM+B|\le C_M(|A|+|B|)\le C_M h_n(A,B).
$$

Thus at least one of the two normalized charges is at least $1/C_M$
for every $n$. They cannot both tend to zero. This is where one actual
integer is used. Compatible finite residues or separately chosen
positive realizers do not give this ceiling at a fixed $M$.

If $C_{n,m}=\sup_{w\ne0}g_m(w)/g_n(w)$, then
$g_m(w)\le C_{n,m}g_n(w)$. Iterating along a cofinal chain proves the
sufficient product condition.

Finally let $g(w)=\sum_i|r_i\cdot w|$ be the input norm and
$\widetilde g$ the output norm. On every cone between the nonzero
rows' kernel rays, $g$ is linear. The section $g=1$ is a compact
line segment whose endpoints lie on those rays. Since
$\widetilde g$ is convex, its maximum on that segment occurs at an
endpoint. Taking all the cones proves that
$\sup\widetilde g/g$ is the maximum of finitely many exact rational
ratios on the input kernel rays. This justifies finite dilation
certificates but supplies no uniform bound as the systems grow.
