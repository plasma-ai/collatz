---
name: theory/g1_tower/L12297_native_nonzero_image_supply/_proof
title: Divide zero images before counting their supply
desc: Exact integral division contracts the counted norm at unchanged contact order; a finite box count then gives the native coefficient exponent.
tags: []
sources: []
created: 2026-10-29T17:24:00Z
updated: 2026-10-29T17:24:00Z
---

# Divide zero images before counting their supply

This proves the [claim](_index.md) at author standing. Set
\(\rho=2/3\), \(N=2n-2\), \(u=4(n-1)\), and
\(\alpha=\log_2 3\), \(\beta=\alpha-1\).

## Strict division at the same order

If the original polynomial image is zero, each \(Q_j(\rho)=0\).
The primitive polynomial \(3z-2\) therefore divides every \(Q_j\)
in \(\mathbb Z[z]\). This is the
[[theory/g1_tower/L12290_native_image_jet_cokernel/_index|same-order kernel identification of L12290]].
Write \(P=(3z-2)R\). Since \(3z-2\) has nonzero constant term,
\(R(z,F)=O(z^N)\). Every degree cap decreases by one. In particular
\(R\) still belongs to the original \(K_n\); neither \(n\) nor
\(N\) needs to be changed. All old contact rows are retained.

For any nonzero integral polynomial \(r=\sum r_i z^i\), let \(t\)
be its first nonzero coefficient index. The triangle inequality, keeping
the first coefficient separately, gives
\[
 \|(3z-2)r\|_1\ge \|r\|_1+4|r_t|>\|r\|_1.       \tag{1}
\]
Indeed, the coefficient at \(t\) contributes \(2|r_t|\). For each
larger index use \(|3r_{i-1}-2r_i|\ge3|r_{i-1}|-2|r_i|\),
including the final coefficient \(3r_{\deg r}\). Summing those
terms gives \(\|r\|_1+2|r_t|\).

At least one \(Q_j\), \(j\ge1\), is nonzero: otherwise contact
would make the polynomial \(Q_0\), of degree less than \(N\), zero.
Summing (1) over the counted components strictly decreases the cost.
Repeated division terminates by degree, producing a nonzero original
image at no greater cost. Consequently a shortest nonzero contact
already has nonzero image, and the two minima in the claim are equal.

This changes the selected image. It does not contract a prescribed
image fiber, preserve a particular nonroot value, or give a section of
the full image lattice.

## An explicit elementary coefficient bound

Eliminate \(Q_0\) using the first \(n\) coefficients. The remaining
\(r=n-2\) integral contact rows are
\[
 M_{\ell,(j,a)}=[z^{\ell-a}]F^j,
 \qquad n\le\ell\le2n-3,
 \quad 1\le j\le4,\quad0\le a\le n-2.
\]
Let \(s_\ell\) be the sum of absolute values in row \(\ell\), put
\(D=\prod_{\ell=n}^{2n-3}(s_\ell+1)\), and take
\[
 H=\left\lceil D^{1/(3n-2)}\right\rceil.             \tag{2}
\]
Map the \((H+1)^u\) integer points of \([0,H]^u\) through \(M\).
Each image coordinate takes at most \(Hs_\ell+1\) values, so the
number of images is at most \(H^rD\). Since
\((H+1)^u>H^u\ge H^rD\), two points have the same image. Their
nonzero difference has coefficient 1-norm at most \(uH\). This
argument does not require independent rows, and also permits zero rows.
The preceding division produces a nonzero-image contact with this bound.

Suppose now \(c_i\ge0\), and put
\(S=\max\{1,\sum_{i<N}c_i\rho^i\}\). For every relevant
\(m=\ell-a\), positivity gives
\[
 [z^m]F^j\le\rho^{-m}S^j\le\rho^{-\ell}S^4.
\]
Thus \(s_\ell+1\le(u+1)\rho^{-\ell}S^4\), and (2) yields
the explicit estimate
\[
 \log_2(uH)\le\log_2u+1+
 \frac{\beta(n-2)(3n-3)/2
 +(n-2)(\log_2(u+1)+4\log_2 S)}{3n-2}.             \tag{3}
\]
If \(S=O_{F,a}(n^a)\), the right side is
\(\beta n/2+O_{F,a}(\log n)\). This bound supplies one image;
it makes no assertion about independent images or an integral basis.

## Actual-source scope and the remaining zero estimate

For one fixed divergent positive shortcut orbit,
[[theory/g1_tower/L11053_distinct_odd_source_price/_index|L11053 bounds the real prefixes]]
by \(O_C(n^{1/6})\). Meanwhile,
[[theory/g1_tower/L12288_native_dyadic_profile_content/_index|L12288's complete-head allowance]]
has logarithm
\[
 A_n(C)=\mu_n-(n-1)\alpha-\log_2 M_C(n)
 \ge(2-\alpha)n-O_C(\log n).
\]
The strict exponent surplus is
\[
 (2-\alpha)-\frac{\alpha-1}{2}
 =\frac{5-3\alpha}{2}>0,
\]
because \(3^3<2^5\). Hence the nonzero images supplied above have
representatives below this allowance for every sufficiently large \(n\).

The same integer consumer forces every such image to vanish at \(C\).
Thus supply of inexpensive nonzero polynomial images is established;
nonvanishing at the source remains open. The image divisor \(X-C\)
does not imply componentwise divisibility by \(3z-2\), so (1)
does not remove the source root. H1 has not been used in the supply
argument and would have to enter a further escape argument.

For example, \(F=(1-2z)^{-1}\), \(C=3\) has the exact contact
\(P=(1-2z)Y-1\), of counted cost three, with nonzero original
image \(3^{n-2}(X-3)\). The negative-source control
\(F=(1-2z^2)^{-1}\), \(C=-9\) has the exact contact
\(P=(1-2z^2)Y-1\), also of cost three, and image
\(-3^{n-3}(X+9)\) for \(n\ge4\). Both retain their source roots.
For multiplier five the base allowance \(2-\log_2 5\) is negative,
so no corresponding positive margin follows. No finite real source mass
or L10463/L6000 premise is used.
