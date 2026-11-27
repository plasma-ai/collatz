---
name: theory/g1_tower/L3892_full_tail_schur/_proof
desc: "The last-deposit bound on actual H1 sources and an exact Schur formula retaining the complete later tail."
tags: []
sources: []
created: 2026-10-28T04:10:04Z
updated: 2026-10-28T04:10:04Z
---

# theory/g1_tower/L3892_full_tail_schur/_proof

***

This is an author-recorded proof. The source-price consequence of
actual positive-three H1 is consumed from
[[theory/g1_tower/L3349_weighted_pade_h1_reduction/_index|L3349]].
The matrix identity itself needs no H1 hypothesis.

## A restriction on every actual H1 source

For the shortcut map with odd multiplier \(a\) and offset
\(\eta\), write \(Y=(a-2)x_0+\eta\).
Let \(e_m\) be the whole even gap preceding odd step \(m\),
including \(e_0\), and put
\[
 J_{-1}=0,\quad J_m=\sum_{i=0}^m e_i,\quad
 f_m=\eta2^{J_{m-1}}(2^{e_m}-1),\quad
 S_m=\sum_{i=0}^m f_i(2/a)^i.
\]
Let \(V_m\) be the integer chart state immediately after that
even gap. Iterating the exact affine recurrences gives
\[
 Y+S_m=\frac{2^{m+J_m}V_m}{a^m}.                       \tag{1}
\]
Fix an integer \(N\), and let \(R<N\) be the last ordinal with
\(f_R\ne0\), taking \(R=0\) if no such positive ordinal exists.
There are \(N-R\) consecutive odd steps from \(V_R\).
For a positive-three integer orbit,
\(2^{N-R}\mid V_R\) and \(V_R>0\); hence
\[
 Y+S_R\ge\frac{2^{N+J_R}}{3^R}.                       \tag{2}
\]
Integrality of this one state, not a formal word or a family of
residue realizers, is the input here.

An actual H1 orbit has \(S_R=O_Y(R+1)\) by L3349.
At \(N=2n\), logarithms in (2), using \(R<2n\), give
\[
 R\log_2 3\ge2n+J_R-O_Y(\log(n+2)),\qquad
 R\ge\frac{2}{\log_2 3}n-O_Y(\log(n+2)).                \tag{3}
\]
Thus \(R>n+1\) eventually. A contact window whose last deposit
is at \(n+1\), even with an arbitrary overlapping prefix, cannot
occur cofinally on an actual H1 source. This invalidates a proposed
packet-to-H1 bridge, not H1 itself.

For five the analogous coefficient is \(2/\log_2 5<1\), so
the same implication does not exclude that packet location. Signed
three needs a nonzero positive chart state to use the lower bound;
its cycles do not inherit the actual positive-three H1 price premise.

## Exact localization of the full future

Now let \(f_0,\ldots,f_{2n-1}\) be arbitrary rational coefficients,
with \(n\ge2\) and \(B=f_n\ne0\).
Let \(r<n\) be the largest positive index below \(n\) with
\(f_r\ne0\), or \(r=0\) if none. Define the entire normalized tail
and its inverse by
\[
 t_s=f_{n+s}/B\quad(0\le s<n),\qquad
 g_0=1,\quad g_m=-\sum_{s=1}^m t_sg_{m-s}\quad(1\le m<n).
\]
Thus \(t(q)g(q)=1\bmod q^n\). Put
\[
 T_{ij}=\sum_{\substack{i<k\le r\\n+i-k\ge j}}
              f_k g_{n+i-k-j}\quad(0\le i,j<r).
\]
Then, with empty determinants equal to one,
\[
 h_n=(-1)^{n(n-1)/2}B^{n-r}\det(BI_r+T).               \tag{4}
\]

To prove it, reverse the Hankel columns. The resulting matrix has
entries \(f_{n+i-j}\). Write it as \(L+ER_0\), where \(L\)
is lower triangular Toeplitz with entries \(B t_{i-j}\),
\(E\) selects the first \(r\) coordinates, and
\[
 (R_0)_{ij}=
 \begin{cases}f_{n+i-j},&1\le n+i-j<n,\\0,&\text{otherwise}\end{cases}
 \quad(0\le i<r,\ 0\le j<n).
\]
All upper-prefix entries lie in these first \(r\) rows.
The inverse of \(L\) is \(B^{-1}G\), with
\(G_{ij}=g_{i-j}\) for \(i\ge j\) and zero otherwise.
The determinant lemma gives
\(\det(L+ER_0)=B^{n-r}\det(BI_r+R_0GE)\).
The displayed sum is exactly \(T=R_0GE\), proving (4).
This calculation reads every later coefficient through \(2n-1\).
The constant \(f_0\) does not enter \(h_n\), but remains in
\(C=[Pf]_{\le n}\), the image and the bank functional.

For a legal integer source with \(f_n\ne0\), each \(t_s\), \(s>0\),
belongs to \(2\mathbb Z_{(2)}\): the entire nonempty gap at ordinal
\(n\) precedes every later deposit, whereas \(2^{e_n}-1\) is odd.
The inverse recurrence proves \(g_s\in2\mathbb Z_{(2)}\) as well.
This is a dyadic divisibility fact, not a real norm bound.

Nor does it imply odd-coprimality of the maximal contact minors.
The actual positive-three seed \(27\), at \(n=13\), has source
\[
 (0,0,1,0,0,0,0,2,4,0,8,0,0,16,0,0,0,32,192,0,0,256,0,512,0,0)
\]
through ordinal \(25\). Its maximal-minor gcd is
\[
 3573412790272=13\cdot2^{38}.
\]
The exact checker obtains this from Smith reduction of the complete
contact matrix. Thus the packet gcd result does not extend to the
actual full tail by dropping its support hypothesis.

The formula requires \(f_n\ne0\). Cofinal normal cuts with this
additional pivot condition are not proved to exist on arbitrary
actual H1 sources. A universal supplier using (4) must prove that
alignment or supply a bordered treatment of zero pivots.
