---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/interfaces
desc: "Exact source/norm comparison, persistent integer roots, and the distinction between primitive-character and frontier minima."
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/interfaces

***

For nested source residues $\rho_m=\rho_n+kQ_n$ and
$\Delta H=H_m-H_n$, the joint source matrix is

$$R=B_n^{-1}B_m=
\begin{pmatrix}1&0\\-k&2^{\Delta H}\end{pmatrix},\qquad
S=U_n^{-1}RU_m.$$

It is integral with determinant of absolute value $2^{\Delta H}$.
Let $\phi_{\max}=\max h_m/h_n$ and $\phi_{\min}=\min h_m/h_n$.
The same-image identity $B_mU_mw=B_nU_nSw$ gives

$$2^{-\Delta H}\phi_{\min}\|S\|_{g_n}
\le C_{n,m}\le2^{-\Delta H}\phi_{\max}\|S\|_{g_n}.$$

For the lower bound evaluate at a maximizing direction of $S$; do not
multiply unrelated minimum directions.

There is an elementary planar comparison
$|\det S|/2\le\|S\|_g s_{\min}(S)\le2|\det S|$ for every norm.
To see it, let $K$ be the unit ball with area $A$, and let
$g_a(x)=\sup_{y\in K}|\det(x,y)|$ be the antinorm. For $g(x)=1$,
the convex hull of the two diameters through $x$ and a point of maximal
transverse height has area $2g_a(x)$. Parallel chord lengths are even
and concave in transverse displacement, bounded by their central length;
integration gives $A\le4g_a(x)$. Thus
$(A/4)g\le g_a\le(A/2)g$. Determinant duality gives
$\|\operatorname{adj}S\|_{g_a}=\|S\|_g$; equivalence of the norms
puts $\|\operatorname{adj}S\|_g$ between half and twice $\|S\|_g$.
Now use $s_{\min}=|\det S|/\|\operatorname{adj}S\|_g$.

## Root and least-positive-realizer bounds

If $Q_n>M$ and one integer $M$ realizes both prefixes, their canonical
residues equal $M$, so $k=0$ and the source root $(1,-M)$ persists.
Whether it is the first reduced chart vector is a separate question.
At most one member of an independent pair lies on that root line. Hence

$$G_{\rm pair}(m)\le G_{\rm nonroot}(m;M)\le\Gamma_m(M),\qquad
C_{n,m}\ge G_{\rm pair}(n)/\Gamma_m(M).$$

The same argument at the least positive representative $\rho_n^+$ gives
$G_{\rm pair}(n)\le\rho_n^++1+f_{\le n}(2/3)$, using the elementary
convolution ceiling. A zero residue has representative $Q_n$, not zero.
A cofinal lower estimate for gain could therefore force growth of every
least positive realizer; this ceiling is not an obstruction to such an
estimate. For an odd-denominator rational $p/q$ the nonzero integer is
$ap+bq$, and the corresponding bound is $G_{\rm pair}\le q\Gamma(p/q)$,
provided the appropriate rational carry ceiling has separately been proved.

## The matching-cut comparison

At one normal cut, form a saturated coefficient basis $P_1,P_2$ and
$B_i=[P_if]_{\le n}$. The image in the coordinate $Y=M+1$ has columns
$J_Y=(3^nP_i(2/3),3^nB_i(2/3))$; the original-$M$ image is
$J_x=(u_i,u_i+v_i)$. This shear preserves the determinant and gcd but
does not identify different admissibility constraints or different norms.
The weighted coefficient Gram matrix and the two inverse-image matrices
are reconstructed exactly in the evidence.

The primitive-character construction first minimizes the Euclidean weighted
coefficient norm in the image localized at odd primes, with its mod-three
condition, then divides the full image gcd. The source-frontier construction
minimizes the full coefficient l1 norm at its actual source residue. They
are separate finite optimizations. Recomputing least lifts gives

| Source and degree | Direction selection | $H$ | $\nu$ | $\delta$ | $\log_2(G_H/G_0)$ |
|---|---|---:|---:|---:|---:|
| Seed 27, $n=24$ | primitive character | 85 | 64 | 1 | 17 |
| Seed 27, $n=24$ | nonroot frontier | 85 | 85 | 0 | 37 |
| Thue–Morse, $n=200$ | primitive character | 422 | 419 | 1 | 20 |
| Thue–Morse, $n=200$ | nonroot frontier | 422 | 424 | 4 | 26 |

The seed-27 first unguarded frontier minimum is its actual root. The
Thue–Morse nonroot frontier minimizer in the last row fails the
primitive-three guard. The paid pair selected by L3206 satisfies both
guards, with $\delta=4$ and $\nu=422$ in this cut. None of these
facts licenses dropping the displayed precision conversion.

All comparisons are author-recorded. The construction gives a paid map
between explicitly stated quantities, not an identification of minima.
