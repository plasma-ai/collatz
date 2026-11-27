---
name: theory/g1_tower/L3209_coupled_complete_block_correction/_proof
desc: "Author-recorded proof of the full normal-cut correction is weighted total variation, and coupling it to source refinement gives a sufficient block bound."
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:30:00Z
---

# theory/g1_tower/L3209_coupled_complete_block_correction/_proof

***

At degree cap $j$, the original image of $(P,B)$ is
$3^j(P(2/3),P(2/3)+B(2/3))$. Multiplication by $(q/2)^{m-n}$
preserves this image and is an isometry for the weighted coefficient
norm. Subtract the embedded old pair from the new pair. Both differences
vanish at $q=2/3$, and therefore are $(3q-2)C,(3q-2)D$ with degrees
at most $m-1$. The old kernel error gains $m-n$ orders when embedded,
and the new error has order $2m$. Since $3q-2$ is a unit at zero,
$Cf-D=O(q^{n+m})$ follows.

The weighted coefficient of $(3q-2)C$ in position $i$ is
$2(u_{i-1}-u_i)$. Thus

$$D_m((3q-2)C)=2\sum_{i=0}^m|u_i-u_{i-1}|.$$

If $R_i$ denotes the weighted coefficient of the difference of the two
lifts, then $u_i=-\tfrac12\sum_{j\le i}R_j$. This computes the exact
variation without separate polynomial divisions. The estimate
$4\sum|u_i|$ is valid but can lose interior cancellation.

Let $E=\sup_z D_m((3q-2)C(z))/h_n(z)$ and
$\phi=\sup_z h_m(z)/h_n(z)$. The embedding isometry and the triangle
and reverse triangle inequalities for operators give $|\phi-E|\le1$.
In particular a large same-image dilation necessarily has a large
same-image correction cost.

Take certified horizons $H_m\ge H_n\ge1$ with compatible source residues
and guarded charts as defined in L3206. Then $Z_m=Z_n S$.
Compose the coefficient identity
with $Z_m$, divide by $Q_m$, and measure both operators on the same
old unit sphere $g_n(w)=1$. The embedded old term has norm $A$ and
the correction has norm $B$. The new term has norm $C_{\rm block}$.
The triangle inequalities give

$$|A-B|\le C_{\rm block}\le A+B\le(1+E)A.$$

The last inequality uses $B\le EA$. It is essential that the correction
be composed with $Z_m$ before taking its norm; independently maximizing
the two stages can substantially overestimate the price.

Choose guarded charts as in L3206. The integer source matrix $S$ has
determinant $2^{H_m-H_n}$ and preserves odd-first primitive vectors and
the mod-three guard in the forward direction. For $w=(3,1)$, every
$z_j=Z_jw$ is a primitive odd-slope guarded frontier pair. Products of
$A+B$ bound $g_j(w)$ from its initial value. If one integer $M$ realizes
all prefixes, $z_j\cdot(M,1)$ is a nonzero multiple of $Q_j$, so

$$1\le\Gamma_j(M)g_j(w),\qquad
\Gamma_j(M)=\sup_{z\ne0}\frac{|z\cdot(M,1)|}{h_j(z)}.$$

A bounded $\Gamma_j$ excludes product decay. More generally
$\Gamma_j=j^{o(1)}$ excludes a product $O(j^{-\delta})$ for any
$\delta>0$. L3195 supplies the latter ceiling under actual H1; a
stronger constant ceiling is a separate premise. This is a conditional
closing criterion, not a proof of its cofinal product hypothesis.
