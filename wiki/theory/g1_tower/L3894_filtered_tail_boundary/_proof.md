---
name: theory/g1_tower/L3894_filtered_tail_boundary/_proof
desc: "An exact filtered Schur identity retains a small boundary, full determinant and inverse recovery, with logarithmic filters on a fixed formal word."
tags: []
sources: []
created: 2026-10-28T04:10:04Z
updated: 2026-10-28T04:10:04Z
---

# theory/g1_tower/L3894_filtered_tail_boundary/_proof

***

This author-recorded argument uses the full-tail matrices of
[[theory/g1_tower/L3892_full_tail_schur/_index|L3892]].
It localizes the inverse dependence, while retaining the original
prefix. It does not bound the complete coefficient lift.

## Boundary, determinant and inverse

Keep \(n,B,r,g,G,E,R_0\) from L3892, and write
\[
 S=BI_r+R_0GE.
\]
Let rational polynomials \(U,D\) satisfy
\(U_0=1\), \(\deg U=d\), and \(Ug=D\bmod q^n\).
Write \(U_n,U_r,D_n\) for their lower triangular Toeplitz
matrices of the indicated sizes. Define
\[
 \mathcal B=U_nE-EU_r,\qquad S_0=BU_r+R_0D_nE.
\]
Finite Toeplitz multiplication gives \(GU_n=U_nG=D_n\).
Substitute \(EU_r=U_nE-\mathcal B\) to obtain
\[
 SU_r=S_0-R_0G\mathcal B.                              \tag{1}
\]
The first \(r\) rows of \(\mathcal B\) vanish. Its only possible
nonzero entries are in rows
\(r,\ldots,\min(n-1,r+d-1)\) and columns
\(\max(0,r-d),\ldots,r-1\).
Hence its rank, and that of \(R_0G\mathcal B\), are at most
\(k=\min(d,n-r)\). The sharper bound by \(r\) is automatic.
Also \(\det U_r=1\), so (1) preserves the complete Schur determinant.

Let \(F\) select those first \(k\) rows beyond \(r\), and put
\[
 V=R_0GF,\qquad W=F^\mathsf T\mathcal B.
\]
Then \(VW=R_0G\mathcal B\). If \(S_0\) is invertible, with
\(H=S_0^{-1}\), the determinant lemma gives
\[
 \det S=\det S_0\,\det(I_k-WHV).                        \tag{2}
\]
If \(S\) is also invertible, then \(I_k-WHV\) is invertible
by (2), and direct multiplication gives
\[
 S^{-1}=U_r\left[H+HV(I_k-WHV)^{-1}WH\right].           \tag{3}
\]
For \(k=0\) the correction is empty and the same formulas use
the empty determinant convention. The \(r=0\) case is likewise empty.

This is a right-coordinate identity on the Schur system. Multiplying
the original Hankel matrix by \(U_n\) instead would multiply its
lower symbol by \(U\); it does not perform this recovery.
All rational denominators, including even ones, remain in (1)--(3).
For example the minimal balanced filter at actual seed \(6171,n=16\)
has denominator four. Such a filter cannot be counted as a free
integral coefficient operation.

The original full gcd still satisfies
\[
 K=\operatorname{odd}(h_n)/\operatorname{odd}(g_{\min});
\]
the factors in (2) are not separately unpriced integer dividends.
Neither (2) nor small \(k\) bounds the weighted norm of the root
or the nonroot direction recovered by (3).

## All-order phase calibration

Use the alternating fixed word of
[[theory/g1_tower/L3893_formal_inverse_growth/_index|L3893]].
At \(j=2^k\), \(k\ge1\), take \(n=N_j\) and \(D_0=9+k\).
Summing the depths gives
\[
 n=(k+7)2^k+k+1<(9+k)2^k.
\]
Until degree \(n\), all future depths remain \(8+k\); the next
change would occur at relative ordinal \(D_0\,2^k>n\).
The local paired pattern alternates with first coefficient \(14\),
then scale \(16\) and coefficient \(6\), and two-pair scale \(128\).
Consequently its exact normalized tail is
\[
 t(q)=\frac{1+14q+16q^{D_0}+96q^{D_0+1}}
            {1-128q^{2D_0}}\pmod{q^n}.                \tag{4}
\]
Choose the numerator of (4) as \(U\) and its denominator as \(D\).
Then \(Ug=D\bmod q^n\), and
\[
 \deg U=D_0+1=O(\log n),\qquad
 \sum_l|U_l|(2/3)^l=\frac{31}{3}+80(2/3)^{D_0}<13,
\]
\[
 \sum_l|D_l|(2/3)^l=1+128(2/3)^{2D_0}<2.              \tag{5}
\]
Here the last prefix deposit is at \(r=N_{j-1}+1\), so
\(n-r=D_0-1\), and the inverse-dependent correction has
rank at most \(D_0-1=O(\log n)\).
These filter and cost statements hold at every stated phase cut.
They prove neither normality of every such cut nor invertibility
of every base \(S_0\).

The exact evidence tests \(j=2,4,8,16\), with
\(n=18,39,84,181\). At these four cuts the Hankel determinants
are nonzero and the bases are invertible; correction ranks are
\(9,10,11,12\). It also chooses minimal balanced rational filters
at thirteen unchanged actual-source cuts in all three charts.
The finite procedure tests every smaller degree for inconsistency
before accepting a filter. Determinant and full inverse recovery
are checked on the specified nonempty normal systems of size at
most forty. These are finite checks of the formulas, not a
cofinal actual-H1 cost estimate.

The live missing estimate must control \(S_0^{-1}\), the small
correction inverse, their joint odd arithmetic, the actual bank,
and the weighted lift, as well as the possible zero-pivot cuts.
The logarithmic boundary calibration leaves those obligations open.
