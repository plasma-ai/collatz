---
name: theory/g0_cycles/L2970_interleaving_gap_cofactor_index/_proof
desc: "Actual sorted parity order determines a rank-one gap kernel with every cofactor index retained and exact source forcing and height."
tags: []
sources: []
created: 2026-10-28T00:58:36Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2970_interleaving_gap_cofactor_index/_proof

***

**Verification record.** This is a complete author-recorded argument,
tier 0, with finite author checks. No independent review, formal proof,
claim of priority or proof of L526 is asserted. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/_index|portable exact evidence]]
reconstructs its stated controls. The general deductions use the written
proof; numerical experiments are not a universal premise.

## Gap kernel from actual parity order

Sort the p distinct actual shortcut labels as z_0<...<z_(p-1).
Let epsilon_i be their actual parity and pi(i) the sorted rank of the
actual successor. With a_i=1+(mu-1)epsilon_i, every row is

    2 z_(pi(i))-a_i z_i=c epsilon_i.                  (8.1)

The permutation pi is one p-cycle. Each of its restrictions to one
parity class is increasing, since both native branch maps increase.
This retains the interleaving, not only the chronological parity word
or a width threshold.

Put g_l=z_(l+1)-z_l, l=0,...,p-2. For each pair i<j that is
consecutive within one parity class e, subtract the two actual rows:

    sum_l C_(i,j),l g_l=0,
    C_(i,j),l=2([l<pi(j)]-[l<pi(i)])
                 -(1+(mu-1)e)([l<j]-[l<i]).           (8.2)

There are p-2 rows and p-1 columns. These are differences of two
actual rank intervals; the odd/even interleaving fixes their endpoints.
All constants and branch multipliers are retained.

**Proved rank and index.** The full label matrix 2P_pi-diag(a_i)
is invertible: its determinant has absolute value
abs(2^p-mu^k). The independent within-parity row differences have
rank p-2 after multiplication by this invertible matrix. The constant
label vector is in their kernel. The coordinate change
z_i=m+sum_(l<i)g_l is unimodular, so C has rank p-2.

Let J_l=(-1)^l det(C with column l removed), and retain the full index

    delta=gcd_l |J_l|.

Orient the primitive vector h_l=plus-or-minus J_l/delta positively.
It spans the gap kernel, and every ordinary source has
g_l=t h_l with t a positive integer. No maximal-minor content is
dropped. Put Z_i=sum_(l<i)h_l. An even row e gives

    beta=Z_e-2Z_(pi(e)),       m=t beta.

An odd row o then gives

    alpha=(2-mu)beta+2Z_(pi(o))-mu Z_o,
    c=t alpha,
    M=t(beta+sum_l h_l).                              (8.3)

These expressions are independent of the chosen even and odd anchor,
by (8.2). A Laplace expansion after the unimodular row and gap
coordinate changes gives

    delta |alpha|=|2^p-mu^k|.                         (8.4)

The absolute values matter for signed controls. For the positive
3x+c source with c>0, both alpha and D are positive. An ordinary
unit source therefore requires t=alpha=1 and m=beta. This is the
exact interleaving-dependent congruence/height carrier now retained.
Equations (8.3)--(8.4) alone do not prove alpha>1 or beta above a
same-source height bound. In particular, merely identifying alpha
with the primitive conductor would restate the earlier denominator
problem; that is not claimed to discharge the uniform interleaving obstruction.

For completeness, the determinant factor in (8.4) can be seen without
discarding content. Replace the full row set by within-parity consecutive
differences and one even and one odd anchor. This row transformation is
unimodular. In coordinates (m,g_0,...,g_{p-2}), the difference rows are
(0,C), the even anchor is (1,l_e), and the odd anchor is (2-mu,l_o).
Subtract (2-mu) times the even anchor from the odd anchor and expand
along the m column. The remaining determinant, up to sign, is
sum_l J_l*(l_o-(2-mu)l_e)_l. Since J=plus-or-minus delta*h,
l_e*h=-beta and l_o*h=alpha-(2-mu)beta, its absolute value is
delta*|alpha|. The original determinant has absolute value
|2^p-mu^k|, proving (8.4) with the complete maximal-minor gcd.

The ordinary-scale assertion also retains content. The positive kernel
ray is h with gcd(h)=1; if all actual gaps are integral and g=t*h,
Bezout's identity for the coordinates of h makes t integral. Conversely,
the displayed beta and alpha reconstruct every label t*(beta+Z_i)
and forcing t*alpha. No free index-one assertion is made about C.
