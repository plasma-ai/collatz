---
name: theory/g1_tower/L3378_prefix_contact_cancellation/_proof
desc: "Complete kernel, Hankel determinants, odd cancellation and primitive precision for an early-deposit source packet."
tags: []
sources: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:20:00Z
---

# theory/g1_tower/L3378_prefix_contact_cancellation/_proof

***

This is the author-recorded proof of
[[theory/g1_tower/L3378_prefix_contact_cancellation/_index|L3378]].
All statements concern the full source contact kernel, not the
nonlinear three-phase moments or the normalized affine-tail pencil.

## Source and complete kernel

Fix the parameters of the statement. An odd-index source records
every even gap by

\[
 f_m=\eta 2^{J_{m-1}}(2^{e_m}-1),\qquad
 J_m=\sum_{i=0}^m e_i,\quad J_{-1}=0.
\]

The word beginning
\(1\,0^e\,1^{n-1}\,0\,1\,0^g\), followed by sufficiently
many ones, has exactly the displayed source through degree \(2n-1\).
Here one denotes an odd step of the shortcut map. In the chart
\(R=(a-2)x+\eta\), that step sends \(R\) to \(aR/2\);
zero sends it to \((R+\eta)/2\).

For \(P=\sum_{j=0}^n p_jq^j\), the contact equations are precisely

\[
 Ap_n+Bp_1-Bzp_0=0,\qquad p_j=zp_{j-1}\quad(2\le j<n).
\]

Because \(\gcd(A,B)=1\), integral solutions satisfy
\(p_1=zp_0+At\) and \(p_n=-Bt\), for an integer \(t\).
Thus every integral solution is uniquely \(p_0T_0+tT_1\), where

\[
 T_0=\sum_{j=0}^{n-1}z^jq^j,\qquad
 T_1=A\sum_{j=1}^{n-1}z^{j-1}q^j-Bq^n.
\]

This proves completeness, rather than just constructing two members.
Let \(C_i=[T_if]_{\le n}\). Since \(n-1\ge e+1\), the number
\((A/B)z^{n-1}\) is an even integer, so \(K\) is an odd,
nonzero integer. The contact determinant is

\[
 T_0C_1-T_1C_0=\kappa q^{2n},\qquad
 \kappa=\eta B^2K.
\]

Indeed contact makes every coefficient below \(2n\) vanish,
and the top coefficient is \(-(-B)\eta(Az^{n-1}+B)\).
Evaluation at \(q_0=2/a\), with the image factor \(a^n\)
on each row, gives image determinant \(4^n\kappa\).
The image is injective over the rational kernel. If \(\Gamma\)
is its integer image, define its complete odd saturation by

\[
 \Lambda=(\Gamma\otimes\mathbb Z_{(2)})\cap\mathbb Z^2,
 \qquad \mathbb Z_{(2)}=\{b/c:c\text{ odd}\}.
\]

Removing the odd elementary divisors gives
\([\Lambda:\Gamma]=|K|\) and
\([\mathbb Z^2:\Lambda]=2^{2n+2e}\).

For completeness put \(h_j=\det(f_{r+s+1})_{0\le r,s<j}\).
Then

\[
 h_j=0\ (2\le j\le n-2),\quad
 |h_{n-1}|=AB^{n-2},\quad
 h_n=(-1)^{n(n-1)/2}\eta^nB^nK.
\]

For the first assertion expand along the first row: after removing
its sole nonzero entry, the next row is zero. At order \(n-1\),
reversing columns leaves just the corner-and-subdiagonal permutation.
At order \(n\), reversed columns give diagonal \(B\),
subdiagonal \(-Bz\), and upper-right corner \(A\), apart from
the factor \(\eta\). Its determinant is
\(B^n+AB^{n-1}z^{n-1}\). These computations also verify normality
at the two adjacent orders \(n-1,n\).

## Explicit lift and cost

Set \(P=(2AT_0-aT_1)/K\), and \(C=[Pf]_{\le n}\).
Its coefficients have odd denominators. Direct evaluation of the
two finite geometric sums gives

\[
 a^n(P(q_0),C(q_0))=2^nB(a,2\eta A).                 \tag{1}
\]

For example \(P(q_0)=aBq_0^n\). Also
\(C_0=\eta(AqT_0+Bq^n)\) and
\(C_1=\eta A^2\sum_{j=2}^n z^{j-2}q^j\), which prove
the second coordinate in (1). Thus this is an integer image of the
complete odd-saturated lattice, with its full coefficient lift retained.

With \(R=2|z|=4(2^g-1)\), the weighted one-norm is exactly

\[
 D=\sum_{j=0}^n|p_j|2^ja^{n-j}
 =\frac{2Aa^n+
 2Aa(a+R)\dfrac{R^{n-1}-a^{n-1}}{R-a}+aB2^n}{|K|}. \tag{2}
\]

There is no singular case \(R=a\), since \(R\) is even and
\(a\) is odd. Formula (2) follows by taking the absolute values
of \(2A\), \(Az^{j-1}(2z-a)\) for \(1\le j<n\), and
\(aB\), before dividing by \(|K|\).

Now specialize to \(a=3\). As \(|z|^{n-1}\ge2B\),

\[
 |K|\ge\frac{A|z|^{n-1}}{2B}.
\]

After dividing (2) by \(B2^n\), its three terms are respectively
bounded by

\[
 2a(a/R)^{n-1}\le6,\qquad
 \frac{2a(a+R)}{R-a}\le42,\qquad
 \frac{2aB}{A|z|^{n-1}}\le3.
\]

Hence \(D\le51B2^n\). The specific input is \(R\ge4>3\).
All identities transport to \(a=5\), but that uniform argument
fails for \(g=1\), where \(R=4<5\). Changing \(\eta\)
does not change the cost or the indices.

## Full primitive normalization and its limitation

The integral numerator pair \((KP,KC)\) has image
\(K2^nB(a,2\eta A)\). Its complete endpoint gcd is

\[
 |K|2^{n+e}d,\qquad d=\gcd(a,A).
\]

The final primitive direction, up to sign, is
\((a/d,2\eta A/d)\). This is an endpoint computation;
coefficient content is not substituted for endpoint content.

The source value \(\beta=-f(2/a)\) in \(\mathbb Z_2\)
has

\[
 a\beta+2\eta A
 =-\eta 2^{n+e}a^{-n}\bigl(a+4(2^g-1)\bigr)
       +\text{terms of higher dyadic valuation}.
\]

The parenthesis is odd, so the primitive direction has exact value
valuation \(n+e\); division by the odd \(d\) does not alter it.
The uniform contact precision \(2n+e\), when the endpoint's
\(n+e\) common even bits are removed, only certifies \(n\).
These selected-value and uniform precisions must not be identified.

For a compatible integer bank \(Y\), the chart just after the
initial one and \(e\) zeros is
\((aY+2\eta A)/2^{e+1}\). The following \(n-1\) ones
already require \(2^{n+e}\mid aY+2\eta A\). Thus the short
primitive form is an old prefix constraint. The theorem proves the
all-order odd cancellation, not a new cofinal size or precision gain.
It uses finite word data; it does not supply one positive integer
realizing an infinite H1 word.
