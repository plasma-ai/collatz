---
name: theory/g1_tower/L3890_contact_content_split/_proof
desc: "Complete contact content, weighted area, root and value splitting, and the exact shear formula."
tags: []
sources: []
created: 2026-10-28T04:10:04Z
updated: 2026-10-28T04:10:04Z
---

# theory/g1_tower/L3890_contact_content_split/_proof

***

This is an author-recorded proof. It uses the normal contact construction
and its injective evaluation map from
[[theory/g1_tower/L3350_root_pinned_quotient/_index|L3350]].
No asymptotic size bound follows from these identities.

## Complete index and weighted area

Let \(n\ge2\), \(a\ge3\) be odd, and \(f_0,\ldots,f_{2n-1}\) be
integers. Put
\[
 M=(f_{k-l})_{\substack{n+1\le k<2n\\0\le l\le n}},
 \qquad h_n=\det(f_{1+i+j})_{0\le i,j<n}\ne0.
\]
The integer kernel \(L=\ker_{\mathbb Z}M\) is saturated and has rank
two. For \(P\in L\), set \(C=[Pf]_{\le n}\) and
\[
 \phi(P)=a^n(P(2/a),C(2/a)),\qquad
 \omega_l=2^l a^{n-l}.
\]
Give \(\phi(L)\) the norm of its unique coefficient lift, namely
\(\|P\|_\omega^2=\sum_l\omega_l^2P_l^2\).
Extend this metric to the real image plane. Let \(g_{\min}>0\)
be the gcd of all maximal minors of \(M\). If \(m_{ij}\) is the
signed minor omitting columns \(i,j\), a basis \(P_1,P_2\) of
the saturated kernel has Plücker coordinates
\[
 P_{1,i}P_{2,j}-P_{1,j}P_{2,i}=\pm m_{ij}/g_{\min}
\]
with one consistent choice of orientations. This follows either by
integer row reduction or by comparing the primitive integral vectors
spanning the one-dimensional exterior-kernel line.

The contact determinant has degree at most \(2n\) and vanishes below
that order:
\[
 P_1C_2-P_2C_1=\kappa q^{2n}.
\]
For an auxiliary coefficient \(f_{2n}\), let \(r_i=[P_i f]_{2n}\).
Then \(\kappa=P_{2,0}r_1-P_{1,0}r_2\), independent of that
auxiliary coefficient. Append the row selecting column zero and
the row \((f_{2n-l})_{0\le l\le n}\) to \(M\).
Its determinant is, up to sign, \(h_n\): remove column zero and
reverse the remaining columns. Expanding the same determinant
against the primitive exterior-kernel vector gives
\[
 |\kappa|g_{\min}=|h_n|.                                      \tag{1}
\]
Evaluation at \(2/a\) gives
\(\lvert\det\phi(P_1,P_2)\rvert=4^n|\kappa|\).
Thus the full odd-saturation index, in the integer image plane, is
\[
 K=\operatorname{odd}(\kappa)
   =\frac{\operatorname{odd}(h_n)}{\operatorname{odd}(g_{\min})}.
                                                               \tag{2}
\]
Here \(\operatorname{odd}(b)=|b|/2^{v_2(b)}\) for nonzero \(b\).
Indeed the quotient of the integer plane by a full-rank image
lattice has order \(4^n|\kappa|\), and saturation removes exactly
its odd-primary subgroup.

Cauchy--Binet applied to the weighted coefficient basis proves
\[
 g_{\min}^2\det\operatorname{Gram}(P_1,P_2)
   =\sum_{i<j}(\omega_i\omega_jm_{ij})^2.
\]
Writing \(\Lambda\) for the complete odd-saturated integer image,
its area in the lifted metric is therefore
\[
 \operatorname{area}(\Lambda)=
 \frac{\sqrt{\sum_{i<j}(\omega_i\omega_jm_{ij})^2}}
      {2^{v_2(g_{\min})}\operatorname{odd}(h_n)}.          \tag{3}
\]
This uses the complete specialized gcd, not one formal divisor.

## Root length and value spacing

Fix an integer bank \(Y\), and let
\[
 G=\gcd(Yu_1+v_1,Yu_2+v_2)>0,
 \qquad (u_i,v_i)=\phi(P_i).
\]
The primitive vector of \(L\) with bank value zero is
\[
 P_Y=\frac{(Yu_2+v_2)P_1-(Yu_1+v_1)P_2}{G}.
\]
Its image is \(u_Y(1,-Y)\), with
\[
 |u_Y|G=4^n|\kappa|.                                      \tag{4}
\]
Consequently, with \(t=\operatorname{odd}(u_Y)\) and
\(s=\operatorname{odd}(G)\), one has \(K=ts\).
The root vector in \(\Lambda\) is \(1/t\) times this raw root.
The bank-value ideal of \(\Lambda\) is
\[
 g_{\mathrm{val}}\mathbb Z,\qquad
 g_{\mathrm{val}}=G/s=2^{v_2(G)}.                          \tag{5}
\]
For example, this also follows by localizing the two integer image
lattices: their 2-primary parts agree and the saturated lattice has
no odd-primary quotient. If \(\rho_L,\rho\) denote the raw and
saturated primitive root lengths, then \(\rho=\rho_L/t\).
Thus odd saturation can shorten both the root and the transverse
spacing; the two factors multiply to its full index.

Let \(y_\Pi\) be the Riesz vector of the bank functional on the
coefficient contact plane. Orthogonal projection identifies its
normal spacing with
\[
 h=\frac{g_{\mathrm{val}}}{|y_\Pi|},\qquad
 \operatorname{area}(\Lambda)=\rho h.                     \tag{6}
\]
Choose \(z\in\Lambda\) of bank value \(g_{\mathrm{val}}\), and let
\(r\) generate the root line, with \(\|r\|=\rho\).
The two vectors \(z,r\) generate \(\Lambda\), since the bank-value
map has primitive image. Put
\(\theta=\langle z,r\rangle/\rho^2\bmod1\).
Minimizing over every nonzero value, not only the unit value, gives
\[
 \nu(Y)^2=\min_{k\ge1}
 \{k^2h^2+\rho^2\operatorname{dist}(k\theta,\mathbb Z)^2\}.
                                                               \tag{7}
\]
In particular \(h\le\nu(Y)\le\sqrt{h^2+\rho^2/4}\).
The shear cannot be dropped: bases \((2,0),(0,2)\) and
\((2,0),(1,2)\), with value measured by the second coordinate,
have \(h=\rho=2\) but minima \(2,\sqrt5\).

## Exact failures of stronger conclusions

The executable check reconstructs the actual positive-three source
of seed \(6171\), at \(n=8,Y=6172,E=18\), and obtains
\[
 G=23068672=11\cdot2^{21},\qquad g_{\mathrm{val}}=2^{21},
 \qquad
 \nu_\Lambda^2<G^2/|y_\Pi|^2\le\nu_{\phi(L)}^2.
\]
This is a strict transverse improvement on an actual finite orbit.
At seed \(27\), \(s=7\) at order \(19\) and \(s=3\) at order \(27\).
Neither finite orbit is asserted to satisfy H1.

An odd cyclic quotient need not supply a finite common slope root.
At \(n=2,a=3,f=(0,4,1,4,0)\), an image basis is
\((-15,-36),(-20,-64)\). Its entry gcd is one and determinant
\(240\), hence the odd quotient is cyclic of order \(15\).
Modulo five both slopes vanish, while an intercept is nonzero.
There is no common finite \(Y_*\). A formula using
\(\gcd(K,Y-Y_*)\) requires a unit slope chart; (5) does not.
This is an algebraic source, not an asserted orbit source.

At a realized bank, L3350 gives \(g_{\mathrm{val}}\ge2^E\).
In the sufficient construction that combines a small area with
a long root, the proposed long-root inequality reduces to
\[
 2^{E-v_2(G)}|y_\Pi|>\frac{2}{\sqrt3}|y|,
\]
where \(y\) is the full coefficient-space bank vector.
Projection gives \(|y_\Pi|\le|y|\), so this criterion cannot hold
at a realized bank. This rejects that sufficient criterion as an
available witness at a realized cut. It does not prohibit proving
an H1-conditioned upper estimate that would contradict realizability.
Also, two short independent vectors are stronger than one nonroot:
with metric \(\operatorname{diag}(1,100)\), functional \(2u+v\)
and threshold two, \((1,0)\) is a short nonroot and no two independent
integer vectors meet the threshold.

All algebraic identities transport to the signed-three and five
charts. Actual positive-three source-price and H1 hypotheses do not
follow from this algebra, and are not used to claim a general
arithmetic impossibility.
