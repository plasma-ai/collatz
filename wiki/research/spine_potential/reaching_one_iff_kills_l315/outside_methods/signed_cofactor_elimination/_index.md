---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/signed_cofactor_elimination
desc: |
  Signed elimination of a depth panel retains its original core pairing.
  Its integer renewal kernel has no bounded-weight contraction, while a
  real contraction on the literal H1 ramp loses the integer norm.
  Natural terminating controls defeat a fixed-sign repair. The full
  natural-H1 cancellation estimate remains open.
tags: []
sources: []
created: 2026-10-21T04:48:36Z
updated: 2026-10-21T04:48:36Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/signed_cofactor_elimination

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/signed_cofactor_elimination/evidence/_index|evidence/]]: Exact signed Schur controls, integer and real renewal normalizations,
a compact natural terminal completion, and six coefficient-kernel
covolume tests. Infinite assertions rest on the owning arguments.

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/signed_cofactor_elimination/height_escape|height_escape]]: Independent short kernel vectors give an escaping vector at full
covolume cost. In a unimodular coordinate system whose first coordinate
is the natural-target value, primitive subspace height pays its binary
divisor. Six literal-ramp kernels fail the resulting sufficient bound.

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/signed_cofactor_elimination/renewal_norms|renewal_norms]]: The signed panel inverse has an integer renewal kernel with positive
entries divisible by three. Bounded reweighting cannot make it a
contraction. A real contraction on the H1 ramp has the wrong weight;
a natural terminating completion also rejects a fixed-sign inverse.

***

This author-recorded attack by Plasma AI seeks the positive-natural H1
exclusion in step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K sketch]].
The attempted implication is from the full H1 hypothesis on one fixed
natural orbit to a contradictory signed determinant bound. The identities
below do not prove that implication. They decide against a first-pivot
absolute estimate and two proposed suppliers of its remaining cancellation.

## Target, source hypotheses and exact operation

Assume a positive natural seed \(n\) with H1. The attained-score
construction in
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|L825]]
supplies arbitrarily late pd times. H1 allows an increasing-time selection

\[
y_i=T^{t_i}(n),\qquad d_i=v_2(y_i+1),\qquad
1\leq d_0<d_1<\cdots,\qquad y_i+1=2^{d_i}u_i.
\]

Every \(u_i\) is a positive odd integer. This is the entire future H1
condition, not a finite run-depth test. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/auxiliary_series|literal zero series]]
has coefficients \(c_{k_j}=3^j\), zero elsewhere, and positive integer
quotient \(G=(F+n+1)/(2-3X)=\sum g_kX^k\). For \(s\geq1\),

\[
2^s g_{k+s}-3^s g_k
 =\sum_{v=1}^s2^{v-1}3^{s-v}c_{k+v}.
\tag{1}
\]

Induction on \(s\), using \(2g_{k+1}-3g_k=c_{k+1}\), proves (1).
It is the finite arithmetic operation used to expand cofactors before
estimating them. No asymptotic approximation replaces the literal impulses.

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/depth_panels|depth-panel construction]]
defines a unit upper triangular integer matrix \(R\). Its row \(i\)
uses the zero coefficients \(c_i(k)\) of the actual trajectory from
\(y_i\), including \(c_i(d_i)=1\):

\[
R_{ij}=0\ (j<i),\qquad
R_{ij}=\sum_{k=d_i}^{d_j}c_i(k)2^{k-d_i}3^{d_j-k}\ (j\geq i).
\tag{2}
\]

In particular \(R_{ii}=1\). Define

\[
C_0=1,\qquad C_j=3^{d_j-d_0}-\sum_{i<j}C_iR_{ij},
\qquad W_r=\sum_{i<r}C_i u_i.
\tag{3}
\]

The held author-recorded identity and bound are

\[
2^rJ_r=1+3^{d_0}W_r,\qquad
2^r|J_r|\geq3^{d_0}-1,
\quad
J_r=3^{-\sum_i Z(t_i)}\det(g_{t_i+d_j}).
\tag{4}
\]

Here \(Z(t)\) counts zeros before time \(t\). A strict reverse inequality
for some finite selection on every hypothetical natural H1 orbit would
give the exclusion. The first source hypotheses really do fit: common
natural orbit, literal first-zero unit, increasing positive pd depths,
and integer cores. No theorem giving that reverse bound is held.

For \(r\geq2\), put \(P_{ij}=g_{t_i+d_j}\), \(h=P_{00}>0\), and form
the integer Schur cofactors

\[
B_{ij}=hP_{ij}-P_{i0}P_{0j}\quad(1\leq i,j<r).
\]

Eliminating the first column over the rationals gives

\[
\det B=h^{r-2}\det P.
\tag{5}
\]

The sufficient test is therefore

\[
2^r|\det B|<(3^{d_0}-1)h^{r-2}3^{\sum_i Z(t_i)}.
\tag{6}
\]

Positivity makes the first pivot legal. It does not make it a deep binary
pivot: \(v_2(h)=d(T^{t_0+d_0+1}(n))\), and H1 does not identify this
time as pd. Later pivots need not be nonzero.

## Exact elimination leaves the original signed pairing

Pay every row and column factor before taking norms. Set

\[
Q_{ij}=R_{ij}+3^{d_j}u_i,\qquad s=3^{d_0},\qquad
h_0=Q_{00}=1+su_0.
\]

The normalized local quotient matrix is

\[
\left(3^{-Z(t_i)}P_{ij}\right)_{ij}
 =\operatorname{diag}(2^{d_i})Q
   \operatorname{diag}(2^{-d_j-1}).
\tag{7}
\]

Consequently \(\det Q=2^rJ_r\). Let \(R_*\) denote the submatrix with
indices \(1,\ldots,r-1\), and put \(b_j=3^{d_j-d_0}-R_{0j}\leq0\).
The Schur cofactor matrix of \(Q\) is exactly

\[
N_{ij}=h_0Q_{ij}-Q_{i0}Q_{0j}
      =h_0R_{ij}+s u_i b_j.
\tag{8}
\]

Thus \(N=h_0R_*+s u_*b^{\mathsf T}\). Recursion (3) says
\((C_1,\ldots,C_{r-1})=b^{\mathsf T}R_*^{-1}\). Multilinearity of
the determinant of a matrix plus one rank-one term now gives

\[
\det N=h_0^{r-2}
       \left(h_0+s\sum_{j=1}^{r-1}C_ju_j\right)
       =h_0^{r-2}(1+sW_r).
\tag{9}
\]

After the exact factors in (5) and (7) are restored, (6) is precisely
\(|1+sW_r|<s-1\). It has not become a weaker norm problem. In particular,
the bound obtained by taking absolute values in the rank-one expansion is

\[
|\det N|\leq h_0^{r-2}
 \left(h_0+s\sum_{j=1}^{r-1}|C_j|u_j\right).
\tag{10}
\]

The right side is at least \(h_0^{r-2}(s+1)\), greater than the desired
\(h_0^{r-2}(s-1)\). This failure applies at every order, including under
the full common-natural-orbit H1 assumption. Further improvement must
retain cancellation inside the pairing; a smaller bound for a positive
pivot or a separately estimated tail does not repair (10).

Three whole-future-certified, terminating natural controls check the
normalization and both determinant signs:

| Seed; selected times | \(h_0\) | \(W_r\) | \(J_r\) |
| --- | ---: | ---: | ---: |
| \(25;0,2\) | 40 | 13 | 10 |
| \(27;9,11,14,18\) | 184 | -203 | -38 |
| \(523;0,27\) | 1180 | -1 | -2 |

The last control has \(N=(-8)\); its large pivot cancels almost entirely,
but the determinant attains the lower threshold in (4). These finite
controls fail H1 and do not test the proposed whole-H1 implication.

## Further attempts and the remaining obligation

The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/signed_cofactor_elimination/renewal_norms|renewal-kernel calculation]]
tests a sign law and an absolute-convergence repair after (9). A positive
natural terminating orbit realizes a pd panel with \(C_7<0\) and
\(C_{21}>0\), so common-orbit integrality and pd status do not give the
proposed fixed sign. In the required integer normalization every nonzero
kernel entry is a positive multiple of three, and each row has infinitely
many such entries. No bounded diagonal reweighting makes it contractive.
An actual real-norm contraction on the literal positional H1 ramp survives,
but converting to \(C_j/2^j\) loses it. The boundedness required to contradict
the panel identities is not established.

The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/signed_cofactor_elimination/height_escape|height-escape comparison]]
tests a separate supplier. A product bound on independent kernel vectors
does give an escaping vector, but at the full covolume cost. Making the
target value an integral coordinate forces the corresponding subspace
height to pay its binary divisor. Neither operation supplies an H1 norm
estimate.

**Post-mortem.** The first pivot genuinely cancels the common geometric
part, but its exact remaining pairing is the old \(W_r\). The sign repair
is false at its stated natural-pd scope. The contracting norm repairs
analytic convergence in a different weight and fails the required integer
bound. The generic height supplier has no established small covolume on
the H1 class. These failures decide against those suppliers, not against
every signed elimination or adaptive panel selection.

The surviving obligation is a cancellation law using the correlations of
the actual cores with the literal residual rows on one fixed natural H1
orbit, strong enough for (6), or a justified different arithmetic
construction. No such law or easier replacement premise is supplied here.
No link to the positive-natural H1 exclusion has been closed by this
attack. The separate exact-error companion norm and fixed-source smaller
join remain open in the combined sketch. All results here are
author-recorded; L714 and every keyhole conjunct remain open.
