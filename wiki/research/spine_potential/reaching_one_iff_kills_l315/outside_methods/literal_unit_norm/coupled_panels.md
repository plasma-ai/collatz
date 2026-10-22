---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/coupled_panels
desc: |
  Exact integer polynomial forcing for three natural run blocks, including
  both incomplete convolutions and the second bridge. A fixed pd anchor
  forbids complete bridge convolution at cofinally increasing depths.
tags: []
sources: []
created: 2026-10-21T14:50:47Z
updated: 2026-10-21T14:50:47Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/coupled_panels

***

This author-recorded argument by Plasma AI extends the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/three_run_panels|three-run signed construction]]
past its first sampling boundary. The whole target is still to exclude
every positive natural H1 orbit by a strict bound on the same nonzero
integer. The formula below constructs that integer without either complete
convolution assumption. It does not give the bound. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/sampling_controls|natural sampling controls]]
decide two local ways of trying to obtain it.

## Three blocks without a complete-convolution margin

Take three odd runs on one positive natural shortcut orbit, of depths
\(D<E<F\), with initial states plus one \(2^D u,2^E v,2^F w\).
Let their even exits be \(e,f,g\). The actual bridges between these
runs begin and end with zero; their lengths and one-counts are
\(L_1,O_1\) and \(L_2,O_2\). They may contain other runs.
Their literal zero polynomials, restarting the zero count, are
\(H_1,H_2\). Set \(\rho=2/3\), \(U=L_1+E\), and
\(\kappa=3^{L_1-O_1}\). The literal concatenations give
\[
F_e=H_1+\kappa X^U F_f,
\qquad F_f=H_2+3^{L_2-O_2}X^{L_2+F}F_g.
\tag{1}
\]

Select the first \(p,q,r\) states of these runs, reversed within
each block. Require
\[
A=D-p+1\geq1,\quad B=E-q+1>D,\quad C=F-r+1>E.
\tag{2}
\]
The panel depths are \(A,\ldots,D,B,\ldots,E,C,\ldots,F\).
Pd is an additional condition for the selection, not a hypothesis
needed by the algebra.

Polynomials are padded by zero outside their degree range. Write
\[
P=[H_1^{-1}]_{<p},\qquad a_m=[X^m]\{PH_1\},\qquad h=B-A.
\]
Form the integer polynomial \(N\) of degree below \(q\) by
\[
N_0=-\sum_{m=p}^{h}a_m2^{m-p}3^{h-m},\qquad
N_l=-2^{h-p}a_{h+l}\quad(1\leq l<q),
\]
and put
\[
V=[N/H_2]_{<q}.
\tag{3}
\]
These are the full first two inverse blocks from the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/mixed_runs|two-run forcing identity]].
Replacing \(F_f\) by \(H_2\) here is exact since
\(q-1<L_2+F\). In particular \(V\) need not be a scalar
multiple of \([H_2^{-1}]_{<q}\).

For the third block define
\[
f_m=[X^m]\{P(H_1+\kappa X^U H_2)\},\qquad
g_m=[X^m]\{VH_2\},\qquad
h_0=C-A,\quad h_1=C-B,\quad n=p+q.
\]
Define \(\Theta\), of degree below \(r\), by the integer sums
\[
\begin{split}
\Theta_0={}&-
 \sum_{m=E-A+1}^{h_0} f_m2^{m-n}3^{h_0-m}\\
 &-\sum_{m=q}^{h_1}g_m2^{m-q}3^{h_1-m},\\
\Theta_l={}&-2^{h_0-n}f_{h_0+l}
             -2^{h_1-q}g_{h_1+l}\quad(1\leq l<r).
\end{split}
\tag{4}
\]
Every exponent in (4) is nonnegative. Indeed (2) gives
\(E-A+1\geq p+q\), \(h_0\geq p+q\), and \(h_1\geq q\).
Let
\[
W=[\Theta/F_g]_{<r}.
\tag{5}
\]
Only the first \(r\) actual coefficients of \(F_g\) are used.
All divisions in (3) and (5) are formal division by a series with
constant coefficient one; all resulting coefficients are integers.

The original panel determinant satisfies the exact finite identity
\[
\boxed{\quad
2^{p+q+r}J
=1+3^D uP(\rho)
 +2^p3^{A+q-1}vV(\rho)
 +2^{p+q}3^{A+r-1}wW(\rho).
\quad}
\tag{6}
\]
No infinite real evaluation or changed carrier occurs in (6).

To prove the formula, use the integer inverse coordinates \(B_i=C_i/2^i\)
of the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/signed_blocks|signed block recurrence]].
For a block starting at depth \(a\), at index \(i\), with inverse
polynomial \(V_0\) and even-exit series \(F_0\), its contribution
to the residual column at depth \(d\) is
\[
2^i3^{d-a}[V_0F_0]_{\leq d-a}(\rho).
\tag{7}
\]
This follows by expanding each first-zero sum before combining it
with its coefficient \(2^{i+j}[X^j]V_0\).
Subtract \(3^{C-E}\) times the previous column, at depth \(E\),
from the column at \(C\). For the two old blocks the surviving
coefficient intervals are respectively
\((E-A,C-A]\) and \((E-B,C-B]\). Dividing by \(2^{p+q}\)
gives exactly \(\Theta_0\). At each following depth one new
coefficient from each product enters, giving \(\Theta_l\).
The new rows have the Toeplitz kernel of \(F_g\), so solving
them gives (5). Thus the complete inverse vector consists of the
coefficients of \(P,V,W\), in that order.

Equation (1) permits the finite substitution in \(f_m\): the first
omitted contribution from \(F_g\) starts at
\(U+L_2+F>F-A\), beyond every sampled old coefficient. The
middle rows similarly use only \(H_2\). Finally the odd cores in
the three reversed blocks are \(3^{p-1-i}u\),
\(3^{q-1-j}v\), and \(3^{r-1-l}w\). Substitution in
\(2^{p+q+r}J=1+3^A\sum C_i u_i\) proves (6).

In particular, the newly sampled term is precisely
\(\kappa X^U P H_2\), with every truncation in (4) retained.
Dropping it, or replacing \(V\) by a scalar reciprocal without
the first margin, changes the same signed value.

## Normalization and the actual H1 selection

Each term of (6) is already integral. For example the smallest
ternary power in its last summand is \(3^A\), after expanding
\(W(\rho)\). Thus no ternary clearing is available as a new
saving. The original determinant is a ternary unit and satisfies
\[
2^{p+q+r}J\equiv1\pmod{3^A},\qquad
|J|\geq\ell_{p+q+r}.
\tag{8}
\]
Its full binary content is the valuation of the numerator of (6)
minus \(p+q+r\). Any additional row or column content must be
computed on the original matrix. If a positive integer \(c\)
divides \(J\), then \(3\nmid c\), and the lower bound for
\(J/c\) is the balanced residue of
\(c^{-1}2^{-p-q-r}\) modulo \(3^A\). The controls below pay
those full contents; no general primitive-height bound is asserted.

Natural H1 does force configurations satisfying (2). The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_blocks|consecutive-pd selection]]
supplies infinitely many runs with more than \(D/25\) initial
pd points, and their depths tend to infinity. Choose three of them,
with ranks \(\lceil D/25\rceil,\lceil E/25\rceil,
\lceil F/25\rceil\), successively far enough apart that their
depth intervals are disjoint. Fixing the first two, the later
\(F\) are unbounded. Eventually even the first third-block
column has \(C-A\geq U\); the old rows really sample the second
bridge. Their actual bridges and (3)--(6) give a cofinal construction
on that same hypothetical orbit. No complete convolution is assumed.

The remaining norm obligation is a strict reverse of (8) on an
H1-forced selection. For a fixed first pair, (6) also gives
\[
2^rJ=J_{p+q}+3^AwM_r,\qquad
M_r=\sum_{l<r}[X^l]W\,2^l3^{r-1-l}\in3\mathbb Z.
\tag{9}
\]
The factor three follows from the noninitial integer inverse
coordinates. For \(r>v_2(J_{p+q})\), \(M_r\ne0\), so
\[
|J|\geq\frac{3^{A+1}w-|J_{p+q}|}{2^r}.
\tag{10}
\]
This is a necessary core cost, not a bound in the desired direction.
Moving the first blocks changes \(J_{p+q}\); (10) is not a
no-go for adaptive selections.

## A fixed pd anchor forces incomplete sampling

A tempting repair would move the last block farther out until all
bridge products are sampled. The pd condition rules out that repair
for a fixed anchor.

Consider any two blocks as on the mixed-run page. Their first and
last depths in the old block are \(A,D\); the later run has depth
\(E\), rank \(q\), and bridge length \(L\). Assume the last
selected old point, of depth \(A\), is pd. Its time gap to the
later run start is \(A+L\), whence
\[
3E\leq5A+2L.
\tag{11}
\]
The bridge ends with a literal zero, so its polynomial has degree
exactly \(L-1\). If the old reciprocal polynomial is \(P\),
then \(\deg(PH)=\deg P+L-1\); its leading term cannot cancel.
Complete convolution would require
\(\deg P+L-1\leq E-q+1-A\). Combining this with (11) gives
\[
\boxed{\qquad E+2q+2\deg P\leq3A+4.\qquad}
\tag{12}
\]
Thus it is impossible at cofinally increasing \(E\) when the
old block is fixed. With \(q=\lceil E/25\rceil\), the necessary
bound is already \(27E\leq25(3A+4-2\deg P)\).

There is a stronger formal boundary statement. In the mixed-run
notation let \(N_*\) be the full, untruncated forcing polynomial
and \(Q_q=[F_f^{-1}]_{<q}\). If
\(E>3A+4-2\deg P\), then
\[
\deg N_*=\deg(PH)-(E-q+1-A)>q.
\tag{13}
\]
Indeed (11) gives the lower bound
\(q+(E-3A-4+2\deg P)/2\) for that degree. Consequently
\([N_*Q_q]_{\geq q}\) is a nonzero polynomial. This does not
show that its evaluation at \(\rho\) is nonzero: that separate
signed cancellation remains possible and must be proved if used.

**Post-mortem.** Waiting for larger depth makes the full bridge
too long for this complete-convolution mechanism. It does not make
the correction negligible. In particular the first two fixed blocks
in the cofinal three-run construction cannot acquire a complete
second convolution by this choice. Formula (4) is the repair: it
retains the forced incomplete sampling. Its signed value, including
possible evaluated cancellation, remains the hard estimate.

The construction and the restriction (12) are author-recorded.
The linked controls reject a local gain from first coupling and
from crossing a sign by changing rank. Neither is a natural H1
counterexample. No whole-H1 upper-bound link has moved. A further
attempt must use a constraint from the entire H1 tail on the
actual truncated forcing, or a different supplier for the same
integer; the exact construction is available for that attempt.
