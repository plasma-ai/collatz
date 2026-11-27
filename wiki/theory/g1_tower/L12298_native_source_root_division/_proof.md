---
name: theory/g1_tower/L12298_native_source_root_division/_proof
title: "A complete native root-division fiber and a cheaper joint quotient: proof"
desc: Full integer-kernel reconstruction proves the exact image multiplier; the original value bound prices every representative, and complete coefficient witnesses establish the joint comparison.
tags: []
sources: []
created: 2026-10-29T18:45:00Z
updated: 2026-10-29T18:45:00Z
---

# A complete native root-division fiber and a cheaper joint quotient: proof

***

This proves
[[theory/g1_tower/L12298_native_source_root_division/_index|L12298]]
at author standing. Every array used below is in
[the exact input](evidence/assets/source_root.json). Polynomial image
arrays use ordinary increasing powers of \(X\), including the signs
from the substitution \(Y=-X\).

## The full integral image

Replay the shortcut map from \(x_0=27\), retaining at each odd count
the complete preceding even block. If that block follows \(E\) even
letters and has length \(r\), its literal coefficient is
\(2^E(2^r-1)\). The retained 88 coefficients are reconstructed, rather
than accepted as an independently chosen tape.

Set \(n=24,N=46\). The 92 counted coefficients of
\(Q_1,\ldots,Q_4\) determine
\[
Q_0=-\left[\sum_{j=1}^4Q_jF^j\right]_{<24}.
\]
The remaining contact equations are the 22 rows of degrees 24 through
45. Let their integer matrix be \(A\), and compute a row Hermite
form \(UA^T=H\) with \(U\) unimodular. The rows of \(U\)
corresponding to zero rows of \(H\) are a basis of the **whole**
integer kernel. Indeed the nonzero rows of a row Hermite form are
independent over \(\mathbb Q\), so any integral row annihilating
\(A^T\), expressed in the unimodular coordinates, has zero
coefficients on all those nonzero rows.

Apply the full image map to this kernel basis, including each determined
\(Q_0\), and take its row Hermite form. The resulting complete image
lattice has basis
\[
\begin{pmatrix}
4&9&0&0&18042798056799\\
0&12&3&6&25465073968083\\
0&0&12&3&538536307482\\
0&0&0&12&15079016609499\\
0&0&0&0&26388279066624
\end{pmatrix}.                                             \tag{1}
\]
The [checker](evidence/main.py) recomputes this basis and verifies
\(UA^T=H\), \(|\det U|=1\) and the kernel dimension. Thus (1)
is not a rationally saturated selected submodule. The gcd of the five
row evaluations at 28 is \(2^{51}\). All original image values are
therefore multiples of \(2^{51}\), and that gcd is attained by integer
combinations of these rows.

The profile of
[[theory/g1_tower/L12288_native_dyadic_profile_content/_index|L12288]]
is \(\mu_{24}=50\). Its finite computation includes all four powers
of \(F\) through degree 87. Any later integral coefficient contributes
at least 88 to the profile, so the finite minimum certifies the infinite
one. The full value gcd contains one binary factor not detected by this
profile.

## Exact multiplier and the price of every lift

The retained tuple has counted cost 315 and full original image
\[
J=-737511936-7025913216X-6971403360X^2
       +53566968X^3+7300248X^4.
\]
Exact division gives \(J=(X-28)R\), with
\[
R=26339712+251866176X+257973912X^2+7300248X^3,
\qquad R(28)=2^{10}\,360923031.                         \tag{2}
\]
The odd factor in (2) is retained. If \(dR\) belongs to the full
native image, (1) implies \(2^{41}\mid d\). The retained full
tuple `lift_Q` has the original image \(2^{41}R\), the same native
caps, and every contact coefficient below 46 equal to zero. It proves
that this necessary multiplier is sufficient. Its counted cost is
845324957446; this is an upper price, not a closest-vector optimum.

Both \(J\) and \(R\) have content 24. For \(R/24\), the value
at 28 has valuation seven, so membership requires \(2^{44}\mid d\).
Its cubic coefficient is 304177, which is not divisible by three.
Every native cubic image coefficient is divisible by three: its
component has degree at most 22 and is cleared with \(3^{23}\).
Consequently \(3\mid d\) also. The same retained lift attains
\(d=3\cdot2^{44}=24\cdot2^{41}\). Removing image content has not
reduced the first attainable image.

For every native lift of an image \(I\), the complete-head bound is
\[
\|q\|_1\ge\frac{|I(28)|}{3^{23}M_{28}(24)},\qquad
M_{28}(24)=28^4+\max\left(1,\sum_{\ell<24}c_\ell(2/3)^\ell\right)^4.
\]
For \(I=2^{41}R\), its exact right side is
\[
\frac{1324466534608515114640287221861988282729037137174331392}
 {94301598239177968636048492988066379325621532561}
 >14045006.                                               \tag{3}
\]
An integral counted cost is therefore at least 14045007. Every larger
nonzero admissible multiplier has at least this bound in absolute
value. This prices the entire fixed original-image fiber; choosing a
different representative or adding any zero-image contact cannot change
the numerator in (3).

## Joint selection is a different question

The retained tuples `joint_pair.P` and `joint_pair.R` both belong to
the same complete native lattice. Their counted costs are 6244 and
1430. Writing them as \(A,B\), their original images satisfy the
polynomial identity
\[
J_A=(X-28)J_B,\qquad
J_B=-122561810304-470002297584X
    -687862052208X^2-282563455083X^3.                       \tag{4}
\]
The degree-five coefficient equation is included, so (4) is not merely
an equality of evaluations at 28. Every nonzero coefficient of \(J_B\)
is negative; hence it has no positive real root. Its original value is
\(-3\cdot2^{51}\), larger than the full value divisor in absolute
value. The lower cost in (4) concerns a different quotient from (2).
It refutes extrapolating the fixed-quotient floor to all jointly selected
quotients, while providing no small-value contradiction itself.

## Scope and controls

The computation is at one finite order of one unchanged positive integer
source. That orbit is not an assumed divergent H1 orbit. The result
refutes free or nonincreasing-cost source-root division in general,
not subexponential cofinal correction, joint selection, or L527.

The checker reconstructs the full image at \(n=12\) for both
\(F=(1-2z)^{-1},C=3\) and \(F=(1-2z^2)^{-1},C=-9\).
Every image retains its actual source root. Analytically, multiplication
by the fourth power of the rational denominator makes a polynomial
of degree at most \(n-2+4\) or \(n-2+8\), respectively, except
for the constant component whose degree is at most \(n-1+4\) or
\(n-1+8\). At \(n=12\) all are below \(N=22\); contact forces
the polynomial to vanish identically. Evaluation then forces the
stated root. No source-root division argument here separates these
controls without additional arithmetic of the actual positive source.
