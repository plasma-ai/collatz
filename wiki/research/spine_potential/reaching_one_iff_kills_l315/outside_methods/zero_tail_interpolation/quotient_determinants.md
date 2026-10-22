---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/quotient_determinants
desc: |
  Bordered determinants of the positive integral quotient express
  the actual companion value, including cancellation at the target.
  Their exact odd quotient gives a replacement norm question;
  no H1 bound on that quotient is established.
tags: []
sources: []
created: 2026-10-21T00:50:07Z
updated: 2026-10-21T00:50:07Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/quotient_determinants

***

This author-recorded construction by Plasma AI keeps the natural seed
inside the determinant. It replaces a bound on the separate evaluated
coefficients by a bound on their actual value. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/companion_pairs|companion argument]]
already proves that value is nonzero. The new identity does not prove
that its real absolute value is small.

## The integral quotient supplies the mixed row

Let \(n\) be a positive natural seed, \(a=n+1\), and use its
zero series and positive integral quotient
\[
F=\sum_{k\geq0}c_kX^k,
\qquad G=\frac{F+a}{2-3X}=\sum_{k\geq0}g_kX^k.
\]
Thus \(2g_0=a+c_0\), and
\(2g_k-3g_{k-1}=c_k\) for \(k\geq1\). Define
\[
s_0=a,\qquad s_k=3g_{k-1}\quad(k\geq1),
\qquad
D_j=\frac{\det(s_{u+v})_{0\leq u,v<j}}{3^{j-1}}
\quad(j\geq1).
\tag{1}
\]
Every \(D_j\) is an integer: all rows other than the first have
every entry divisible by three. It need not be positive. Also
\(s_k\equiv c_k\pmod2\), including \(k=0\). Hence, at an odd
Hankel order \(r\),
\[
\mathcal H_r:=\det(c_{u+v})_{0\leq u,v<r}\text{ odd}
\quad\Longrightarrow\quad D_r\text{ odd}.
\tag{2}
\]

Use the companion polynomials and the odd clearing factor \(h\)
from the linked construction. Write their full evaluated contents as
\(g_0^*,g_1^*\), to distinguish them from the coefficients of \(G\),
and their primitive target values as \(L_0,L_1\). Then
\[
\mathcal H_r g_0^*L_0
 =(-1)^r h\,2^{2r}D_{r+1},
\tag{3}
\]
\[
\mathcal H_r g_1^*L_1
 =(-1)^r h\,2^{2r-1}(2D_{r+1}-D_r).
\tag{4}
\]
These are identities at the fixed natural seed. They retain the
literal \(+1\) through \(a\), all evaluation content, and the
positive integral normalization.

## Derivation

Before multiplication by \(h\), write the normal pair as \((P,Q)\)
with \(Q(0)=1\), and its companion as \((P+U,Q+V)\). For either
denominator \(W=\sum_{j=0}^r w_jX^j\), with numerator \(N\) the
truncation of \(WF\) below degree \(r\), telescoping the quotient
recurrence gives
\[
N(q)+aW(q)=q^r\sum_{j=0}^r s_jw_{r-j},
\qquad q=2/3.
\tag{5}
\]
Indeed the coefficient of \(w_r\) on the right is \(a q^r\).
For \(j<r\), the required partial sum is
\(a+\sum_{k<r-j}c_kq^k=3q^{r-j}g_{r-j-1}\).
This proves (5) without any infinite real-series evaluation.

Form the bordered matrix
\[
B_r=
\begin{pmatrix}
s_0&s_1&\cdots&s_r\\
c_0&c_1&\cdots&c_r\\
c_1&c_2&\cdots&c_{r+1}\\
\vdots&\vdots&&\vdots\\
c_{r-1}&c_r&\cdots&c_{2r-1}
\end{pmatrix}.
\]
The reversed normal coefficient vector
\((q_r,\ldots,q_1,1)\) annihilates its lower \(r\) rows.
Expansion in the first row and the last cofactor therefore give
\[
\det B_r=(-1)^r\mathcal H_r
                 \sum_{j=0}^r s_jq_{r-j}.
\tag{6}
\]
Alternatively, start with \((s_{u+v})_{u,v\leq r}\). For
\(i=r,r-1,\ldots,1\), replace row \(i\) by twice itself minus
three times row \(i-1\). The determinant is multiplied by
\(2^r\), and each new lower row is three times the corresponding
lower row of \(B_r\). Consequently
\[
\det B_r=(2/3)^r\det(s_{u+v})_{u,v\leq r}
         =2^rD_{r+1}.
\tag{7}
\]
Combining (5)--(7) and multiplying by \(3^rh\) proves (3).

For the companion, replace the bottom-right entry of \(B_r\)
by \(c_{2r-1}-1\). Its reversed coefficient vector now annihilates
the lower rows, because its last formal discrepancy is exactly one.
The last first-row cofactor remains \((-1)^r\mathcal H_r\).
The determinant changes by minus its bottom-right cofactor. Applying
the row calculation above at order \(r-1\) shows that cofactor is
\(2^{r-1}D_r\). Thus the modified determinant is
\[
2^{r-1}(2D_{r+1}-D_r).
\]
Equation (5) now proves (4). The calculation includes \(r=1\),
where the removed cofactor is the one-entry matrix \((s_0)\).

## The exact integer whose size remains to be bounded

Put \(M=2r-1\). The normalized companion value is
\[
E_r:=\frac{L_1}{2^M}
 =\frac{(-1)^r h(2D_{r+1}-D_r)}{g_1^*\mathcal H_r}.
\tag{8}
\]
It is a nonzero odd integer, either by the exact first-error argument
or by (2), (4) and the oddness of every factor in the denominator.
Its exact ternary content is
\[
v_3(E_r)=v_3(h)+v_3(2D_{r+1}-D_r)
                 -v_3(g_1^*)-v_3(\mathcal H_r)\geq0.
\tag{9}
\]
Thus removing \(3^{v_3(E_r)}\) leaves an integer coprime to six.
No power of two or three in the determinant normalization is an
unpaid saving.

A sufficient replacement for the coefficient-height majorant is
\[
|h(2D_{r+1}-D_r)|<g_1^*|\mathcal H_r|
\tag{10}
\]
at one eligible order on every hypothetical positive natural H1
orbit. It would contradict \(|E_r|\geq1\). This estimate may use
the actual positive quotient and its whole-future valuation condition;
it is not a consequence of positive matrix entries. Unlike the earlier
majorant, it permits cancellation between the two evaluated
coefficients. The price is that the bound must control the exact
signed determinant difference in (10).

## Checks and the remaining gap

The retained natural controls give the following exact values.

| \(n\) | \(r\) | \(\mathcal H_r\) | \(D_r\) | \(D_{r+1}\) | \(E_r\) |
| --- | --- | --- | --- | --- | --- |
| 2 | 1 | 1 | 3 | -3 | 9 |
| 1 | 2 | -1 | 1 | 0 | 1 |
| 72 | 3 | -729 | -729 | 0 | 9 |
| 48 | 4 | 531441 | -59049 | 0 | 3 |
| 19 | 6 | 98415 | 10935 | 0 | -5 |

The checker reconstructs the positive integral coefficients, computes
these determinants independently, and checks (3), (4), (8) and (9).
These are finite actual trajectories, not H1 examples. In particular,
the positive quotient does not make its Hankel minors positive, and
a positive natural seed can give either sign of \(E_r\). A root of
the normal approximant corresponds exactly to \(D_{r+1}=0\).

## Near-geometric quotients do not bound the normalized value

One possible estimate uses the fact that, on a divergent natural orbit,
the positive quotient becomes close to a geometric sequence. In fact,
for \(k\geq1\),
\[
\frac{g_k}{g_{k-1}}-\frac32
 =\frac{c_k}{2g_{k-1}}
 =\begin{cases}
 0,&x_k\text{ odd},\\
 \displaystyle\frac{3}{2(x_k+1)},&x_k\text{ even}.
 \end{cases}
\tag{11}
\]
Thus divergence makes these relative errors tend to zero. This does
not by itself bound (8): the Hankel denominator is formed from the
same small differences that make the quotient matrix nearly rank one.

There is an exact natural control for that loss. Fix an eligible order
\(r\) and a positive seed \(n_0\). All seeds
\[
n_b=n_0+2^{2r}b\qquad(b\geq0)
\tag{12}
\]
have the same first \(2r\) parity bits. Their coefficients \(c_k\)
through \(k=2r-1\), both auxiliary rows, and all their clearing and
evaluation contents are therefore identical. The quotient coefficients
in that window satisfy
\[
g_k(n_b)-g_k(n_0)=b\,2^{2r-k-1}3^k
\qquad(0\leq k<2r).
\tag{13}
\]
Each fixed relative error in (11) tends to zero as \(b\) increases.
Nevertheless, if \((a_1,b_1)\) is the primitive companion row,
\[
E_r(n_b)=E_r(n_0)+2b_1b.
\tag{14}
\]
The integer \(b_1\) is odd and nonzero, so the absolute value is
unbounded. Formula (13) follows directly from the quotient recurrence;
(14) follows from the primitive target value. Neither argument changes
the interpolation matrix while taking the limit.

For \(n_0=72,r=3\), the companion is \((1967,-23)\). The first
six zero coefficients are \((1,3,9,0,27,0)\), and
\[
E_3(72+64b)=9-46b,\qquad
\max_{1\leq k<6}
 \left|\frac{g_k}{g_{k-1}}-\frac32\right|
 =\frac{1}{10+8b}.
\tag{15}
\]
For \(b=0,1,10,1000\), the exact pairs consisting of this maximum
and \(E_3\) are
\((1/10,9),(1/18,-37),(1/90,-451),(1/8010,-45991)\).
These are actual natural prefixes, with full positive integral
normalization. No H1 assertion is made about any of them.

**Post-mortem.** A bound on the relative geometric error alone loses the
scale needed by the normalized signed determinant. Taking more accurate
rank-one limits on a fixed prefix makes that particular proposed bound
worse. This does not refute a bound using the whole H1 tail at orders
tending to infinity on one fixed orbit. The changed construction in
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/depth_panels|the depth-panel argument]]
places the increasing depths directly in its columns and retains exact
integer row normalization, avoiding an assumed alignment with odd
Hankel orders. Its own real bound is a separate open obligation.

**Post-mortem and next discrimination.** Bounding the two auxiliary
coefficients separately can lose cancellation which (8) retains.
The mixed row is a changed bound mechanism, but the displayed tests
do not suggest a positivity inequality of the required size: they
exhibit signed and vanishing minors of a strictly positive sequence.
No estimate for (10) has been proved from H1. A next attempt must
bound this normalized determinant difference using the whole future
minimum pd depth and exact coefficient integrality, or supply a
different controlled auxiliary. Replacing its signed minors by
positive terms, or simply restating that \(E_r\) should be small,
would supply no such bound. The natural-seed exclusion remains open.
