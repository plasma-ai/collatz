---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/volume_duality
desc: |
  Exact odd-saturated volume and bank-duality identities isolate the
  missing cofinal volume and root-cost bounds in the full source.
tags: []
sources: []
created: 2026-10-28T02:32:00Z
updated: 2026-10-28T02:40:37Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/volume_duality

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/volume_duality/evidence/_index|evidence/]]: Reconstruct exact source kernels, odd indices, quotient volumes and
bank-duality controls without cached success or asymptotic inference.

***

These are author-derived identities for
[[theory/g1_tower/L3306_full_source_metric_criterion/_index|L3306's complete source metric]],
not a cofinal estimate. They leave that theorem and
[[theory/g1_tower/L3305_full_source_odd_fiber_lift/_index|the odd-fiber approximation theorem]]
at their stated scopes. The [finite evidence](evidence/_index.md)
checks the identities on the literal source and retains cyclic roots.

## The odd index belongs in the volume

Let Gamma be the complete integral degree-D contact-L source, G its
full original-prefix graph basis, and I its two-column evaluation
image matrix. Assume I has rank two. Put J=Z^r I,
M=(Z_2^r I) intersect Z^2, O=[M:J], and let H be an integral
basis matrix of M. The odd integer O is the part of [Z^2:J]
removed in passing to M. Write

$$
 S=(I^{\mathsf T}(GG^{\mathsf T})^{-1}I)^{-1},
 \qquad Q_M=HSH^{\mathsf T}.
$$

For a full integer basis G_K of the evaluation kernel graph,

$$
 \det Q_M=\frac{\det(GG^{\mathsf T})}
                   {O^2\det(G_KG_K^{\mathsf T})}.       \tag{1}
$$

The empty kernel determinant is one. The kernel is saturated in
Gamma because the image J is torsion-free. Complete its integer
basis to a unimodular basis of Gamma. The Gram Schur complement
is the quotient metric in a basis of J, so its determinant is
det(GG^T)/det(G_KG_K^T). Passing to the superlattice M divides
squared covolume by O^2, proving (1). Omitting that factor is
incorrect even on the literal Thue source: D16,L32 has O=3.

The kernel is exactly

$$
 \ker(\operatorname{eval}_{2/3}|\Gamma(D,L))
          =(3Z-2)\Gamma(D-1,L).                         \tag{2}
$$

Indeed B(2/3)=0 and the full prefix evaluation then forces
A(2/3)=0. The primitive polynomial 3Z-2 divides both integrally
by Gauss's lemma. Its nonzero constant term preserves formal order
over Q, so L remains unchanged. This proves both inclusions in
(2); no additional dyadic saturation factor occurs. With the
original weights, multiplication by 3Z-2 acts on each graph block
as six times
(-x_0,x_0-x_1,...,x_(n-2)-x_(n-1),x_(n-1)). It does not compare
the sizes of the two different contact spaces. A useful asymptotic
bound on (1) remains open.

## Exact split and bank duality

Let a,c,b be a Gauss-reduced Gram matrix of M:
0<a<=b and 2|c|<=a. Put Delta=ab-c^2 and let N_graph be the
number of original graph coordinates. For common precision V0,

$$
 \begin{split}
 M_{\rm vol}&=V_0-\tfrac12\log_2N_{\rm graph}
                      -\tfrac14\log_2\Delta,\\
 \beta&=\tfrac12\log_2\Delta-\log_2 a,\qquad
 \epsilon=\log_2(ab/\Delta),\\
 V_0-\tfrac12\log_2(N_{\rm graph}b)
       &=M_{\rm vol}-\beta/2-\epsilon/2,
       \quad0\le\epsilon\le\log_2(4/3).               \tag{3}
 \end{split}
$$

This follows by substitution and 3ab/4<=Delta<=ab. Growing
Mvol together with beta=o(Mvol) is sufficient, but that balance
condition is stronger than the exact criterion. Neither asymptotic
bound is proved here. It gives no certified keystone merely because
the volume alone excludes no bank.

Fix an ordinary integer Y>=1, w=(Y,1) and r_Y=(1,-Y). Define
delta^2=w S^(-1) w^T and write w(M)=2^v Z and |det H|=2^B.
The root line meets M in 2^(B-v) Z r_Y. To see this, its generator
and a lift of the primitive functional value 2^v form a basis of M;
their determinant has absolute value 2^(B-v)2^v=2^B.
The binary adjugate identity gives

$$
 r_YSr_Y^{\mathsf T}=\det(S)\delta^2,\qquad
 C_{\rm root}^2=\frac{\Delta\delta^2}{2^{2v}},          \tag{4}
$$

where Croot is the cost of that root generator in the real quotient
metric. In particular delta=2^(-V0) Croot is not the duality
normalization. It omits Delta and the actual functional content v.

If Y is a compatible bank, universal original graph domination and
odd approximation give delta<=Y sqrt(N_graph), and v>=V0. Thus

$$
 C_{\rm root}\le Y\Delta^{1/4}2^{-M_{\rm vol}},
 \qquad \beta\ge2M_{\rm vol}-2\log_2Y.                \tag{5}
$$

A growing volume margin forces a cheap root at a compatible bank.
It supplies no lower root-cost bound. Expressing the same functional
using positive later-bank coordinates cannot reverse (5): its
restriction to the source is still w, with the displayed bounded
dual norm. The nonliteral control L3311 retains positive integral
growing residual banks and an exact root. Any exclusion using the
literal local rule must use information absent from that control.

## Contact and actual drift do not close the gap

If two degree-D pairs have contact L>2D, the polynomial
A1 B2-A2 B1 has degree at most 2D and order at least L, hence
vanishes. All pairs are polynomial multiples of one reduced rational
pair, so their evaluation image has rank at most one. With unequal
degree bounds the rank-two ceiling is L<=D_A+D_B. Extra contact
can pay a nonroot first form; it cannot supply the second minimum
of that same source.

At actual odd-run starts of a divergent positive orbit, put
Y_j=x_j+1. With odd-run length d_j and following even block g_j,

$$
 Y_{j+1}=a_jY_j+b_j,\quad
 a_j=(3/2)^{d_j}2^{-g_j},\quad b_j=1-2^{-g_j}.
$$

Since Y_(j+1) tends to infinity and 0<b_j<1, a_jY_j tends to
infinity. The error eta_j=log_2(1+b_j/(a_jY_j)) tends to zero.
Summing the logarithmic recurrence yields

$$
 \alpha\sum_{i<j}d_i-\sum_{i<j}g_i
       =\log_2(Y_j/Y_0)-o(j),\qquad
 \alpha=\log_2(3/2).                                  \tag{6}
$$

Consequently limsup (sum g_i)/(sum d_i)<=alpha, since each d_i>=1
and log_2(Y_j/Y0) is eventually positive. An O(1) remainder in
(6) needs an additional summability bound; divergence alone has
not supplied it. Neither (6) nor finite metric observations imply
a clock deficit alpha p_j-G_j=3j+O(1), bounded support curvature,
or a paid cofinal cut. L3316 and L3317 impose additional hypotheses.
The arbitrary-H1 supplier and L527 remain open.
