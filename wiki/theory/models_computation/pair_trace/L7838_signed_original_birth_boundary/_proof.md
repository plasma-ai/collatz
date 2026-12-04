---
name: theory/models_computation/pair_trace/L7838_signed_original_birth_boundary/_proof
desc: "Complete argument and precise limits for L7838."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7838_signed_original_birth_boundary/_proof

***

## Physical birth column

Keep all original source labels. For one original \(y\), let
\(e_y^\circ\) be the value of its physical unit column. Its terminal
term is \(a_sh_s(y)^2p_s\) if its first active own record
\(s\) is inside \(N\); it is \(y^{-2}\) if \(y>N\), or
if its first own record is outside \(N\); and it is zero for a source
confined below \(N\) with no further active own record. Subtract
all physical nonrecord debits before the interior terminal record; in
the outside case keep all future first hits of active endpoints.
Every debit retains the entire actual earlier prefix and cap \(64z\).

The continuation argument in L7829 applies before the first active
point even when \(y\) is not itself active. In the interior-terminal
case, that point's earlier-history continuation dominates its entry
debit. In the outgoing case, the first active point \(v\) and the
resource bound \(p_v+J_v\le v^{-2}\) bound all debits by
\(h_v(y)^2/v^2\le y^{-2}\). The same backwards argument gives zero
on confined components. Positive carry bounds the interior terminal
term by \(y^{-2}\). Consequently

\[
0\le e_y^\circ\le y^{-2},\qquad
 d_y^\circ=e_y^\circ-\mathbf1_{y\in F_N}p_y\in[0,y^{-2}].       \tag{1}
\]

For active \(y\), this is exactly \(e_y-p_y\), so it vanishes
when \(U_y>0\). Subtracting the own price is justified by the
physical birth's self-source coefficient \(-1\), not by deleting
that original birth.

## The missing birth-only terms

An inherited stock cannot pay a first hit outside its physical cap.
The model separately includes exact pure-dyadic **birth** tails there.
With \(x_z=(2z-1)/3\), both tails start at \(k=7\):
\(2^7z>64z\), and \(2^6x_z\le64z<2^7x_z\) for active
\(z\ge5\). The extra debit at original source \(y\) is

\[
\Delta_y=\sum_{\substack{z\in F_N,\ k\ge7\\y=2^kz}}4^{-k}p_z
 +\sum_{\substack{z\in F_N,\ k\ge7\\y=2^kx_z}}
       \frac94(1-a_z)4^{-k}p_z.                                \tag{2}
\]

These prefixes consist of halvings followed, for the second tail, by
one odd step. They have no earlier own record, hence their coefficients
are birth constants. Expanding every source constant of the exact dual
and its original tail therefore gives

\[
 B_y^{(N)}=d_y^\circ-\Delta_y,\qquad
 D_N=\sum_{y\ge1}B_y^{(N)}.                                    \tag{3}
\]

This is reindexing by actual original labels. It is not a reset of an
inherited stock's label at its current record. Summing the geometric
series in (2) also gives

\[
\sum_y\Delta_y=\frac1{12288}\sum_{z\in F_N}
       p_z\left[1+\frac94(1-a_z)\right].                       \tag{4}
\]

## Absolute tail

Use \(p_z\le z^{-2}\) from L7836 and the elementary bound
\(\sum_{n>A}n^{-2}\le2/A\) for every real \(A>0\).
For \(A\ge1\), integrate from \(\lfloor A\rfloor\) and use
\(\lfloor A\rfloor\ge A/2\); for \(A<1\), the whole series
is less than two. Thus the first tail in (2), restricted to \(y>R\),
is at most

\[
\sum_{k\ge7}4^{-k}\frac{2^{k+1}}R=\frac1{32R}.
\]

For the second tail, \(2^kx_z>R\) implies
\(z>3R/2^{k+1}\). Dropping \(1-a_z\le1\) gives at most
\(\sum_{k\ge7}(3/R)2^{-k}=3/(64R)\). Hence

\[
\sum_{y>R}\Delta_y\le\frac5{64R},\qquad
\sum_{y>R}|B_y^{(N)}|
 \le\sum_{y>R}y^{-2}+\sum_{y>R}\Delta_y
 \le\frac{69}{64R}.                                           \tag{5}
\]

These bounds justify the infinite rearrangements in (3)-(4) and imply
\(\left|D_N-\sum_{y\le R}B_y^{(N)}\right|\le69/(64R)\).
They use the same fixed measure \(\mu_0(y)=y^{-2}\), no time
cutoff, no polynomial height bound and no renewed tail allowance.

The formula applies on unions of components whose active endpoints are
noncyclic, restricting the original-source sums accordingly. Unknown
cyclic components retain full source columns; their unaged escape tends
to zero by summable domination. No claim that all active integers are
noncyclic is made in the global reduction.

## Verification and remaining link

Author-recorded with the L7829 dependency still unreviewed. At \(N=512\)
the checker reconstructs 16271 source terms up to 32768, groups the
entire remaining tails geometrically, verifies (3)-(4), checks (1)
for every reconstructed source and checks (5)'s debit tail at six cuts.
At this one boundary all birth coefficients happen to be nonnegative;
L7839 supplies a complementary counterexample to that sign in general.
The original sources 27 and 82 remain distinct: \(B_{27}>0\),
\(B_{82}=0\); \(B_{31}=0\) and \(B_{1053}>0\).

The unresolved input is cancellation of the finite original-source
boundary as \(N\to\infty\), or a sufficient fixed-source limit such
as \(d_y^\circ\to0\) for every fixed \(y\). Equation (5)
removes the large-source tail; it supplies no such local limit.
