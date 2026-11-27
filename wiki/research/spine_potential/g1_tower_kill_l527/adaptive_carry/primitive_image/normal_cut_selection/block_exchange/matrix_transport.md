---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/matrix_transport
desc: The unique adjacent lift gives a rank-one coefficient update; complete block norms admit an exact Gram-matrix certificate.
tags: []
sources: []
created: 2026-10-27T03:12:32Z
updated: 2026-10-27T03:12:32Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/matrix_transport

***

Let $N=2n$ and $N+2$ both be normal. Write
$\delta_k(P,B)=[Pf-B]_k$. The smaller row $r_0=(P_0,B_0)$ at order
$N+1$ has degree $n$, and $e=\delta_{N+1}(r_0)\ne0$, or the next cut
would not be normal. For any old row $r$ its same-image lift is

$$r^+=\frac q2r+\frac{\delta_N(r)}{4e}(3q-2)r_0.$$

The half-shift has discrepancy $\delta_N(r)/2$ at order $N+1$.
The correction cancels it and has zero image at $q=2/3$.
Uniqueness is supplied by
[[theory/g1_tower/L3200_normal_cut_quotient_norm/_index|the new normal-cut isomorphism]].
Consequently

$$h_{n+1}(z)\le h_n(z)+
\frac{|\delta_N(r_z)|}{4|e|}D_{n+1}((3q-2)P_0).$$

This is the explicit normal-cut specialization of
[[theory/g1_tower/L3189_charged_quotient_transport/_index|the paid zero-image correction]].
The same affine form retains its old value, so this operation alone
does not gain precision. Source refinement must also change the image.

Let $A_n$ be the full rational weighted-coefficient lift matrix,
so $h_n(z)=\|A_nz\|_1$. The half-shift is an isometric coordinate
insertion $J$. With $\ell(z)=\delta_N(r_z)$ and $v$ the weighted
coefficient vector of $(3q-2)P_0/(4e)$,

$$A_{n+1}=JA_n+v\ell.$$

Thus $A_{n+1}^tA_{n+1}$ equals

$$A_n^tA_n+(A_n^tJ^tv)\ell+
\ell^t(v^tJA_n)+\|v\|_2^2\ell^t\ell.$$

The source matrices and integral charts must then be applied:
$T_n=A_nB_nU_n/Q_n$ and $S_n=T_n^tT_n$.
[[theory/g1_tower/L3202_source_norm_block_transport/_index|L3202 proves that]]

$$ (m+1)S_m\preceq2^{-2k}S_n
\quad\Longrightarrow\quad C_{n,m}\le2^{-k}.$$

All matrices retain the full rational inverse and its content. The
only norm relaxation is the explicit dimension factor from
$\|x\|_1\le\sqrt{m+1}\|x\|_2$.
The diagonal entries and determinant of a rational $2$ by $2$ difference
matrix check this condition exactly.

The discrepancy ratios, cross terms and source-chart changes have not
been bounded from H1. Absolute-value estimates at every adjacent cut
can destroy the block saving. Arbitrary H1 also permits nonnormal
intervals; direct comparison at normal endpoints remains defined,
but adjacent-normal formulas do not cover those intervals by themselves.
